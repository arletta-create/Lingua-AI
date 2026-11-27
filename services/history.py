
import json
import sqlite3
from contextlib import contextmanager
from datetime import datetime, timezone
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_ROOT / "data"
DATABASE_PATH = DATA_DIR / "lingua_ai.db"


@contextmanager
def get_connection():
    """Otwiera i bezpiecznie zamyka połączenie z bazą."""

    DATA_DIR.mkdir(parents=True, exist_ok=True)
    connection = sqlite3.connect(DATABASE_PATH)
    connection.row_factory = sqlite3.Row

    try:
        yield connection
        connection.commit()
    except Exception:
        connection.rollback()
        raise
    finally:
        connection.close()



def initialize_database():
    """Tworzy i aktualizuje tabele bazy danych dla obsługi profili."""

    with get_connection() as connection:
        # Tabela profili.
        connection.execute("""
            CREATE TABLE IF NOT EXISTS user_profiles (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                display_name TEXT NOT NULL COLLATE NOCASE UNIQUE,
                encrypted_api_key TEXT,
                created_at TEXT NOT NULL,
                updated_at TEXT NOT NULL
            )
        """)

        # Profil domyślny.
        timestamp = datetime.now(timezone.utc).isoformat()

        connection.execute("""
            INSERT OR IGNORE INTO user_profiles (
                id, display_name, encrypted_api_key,
                created_at, updated_at
            )
            VALUES (1, 'Użytkownik domyślny', NULL, ?, ?)
        """, (timestamp, timestamp))

        # Historia treningów.
        connection.execute("""
            CREATE TABLE IF NOT EXISTS learning_history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                activity_type TEXT NOT NULL,
                language TEXT,
                level TEXT,
                topic TEXT,
                scenario TEXT,
                started_at TEXT NOT NULL,
                completed_at TEXT NOT NULL,
                correct_count INTEGER,
                total_count INTEGER,
                score_percentage REAL,
                details_json TEXT,
                profile_id INTEGER
            )
        """)

        history_columns = {
            row["name"]
            for row in connection.execute(
                "PRAGMA table_info(learning_history)"
            ).fetchall()
        }

        if "profile_id" not in history_columns:
            connection.execute("""
                ALTER TABLE learning_history
                ADD COLUMN profile_id INTEGER
            """)

        connection.execute("""
            UPDATE learning_history
            SET profile_id = 1
            WHERE profile_id IS NULL
        """)

        # Nowa tabela trudnych słówek.
        
        difficult_columns = {
            row["name"]
            for row in connection.execute(
                "PRAGMA table_info(difficult_words)"
            ).fetchall()
        }

        if not difficult_columns:
            connection.execute("""
                CREATE TABLE difficult_words (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    profile_id INTEGER NOT NULL,
                    language TEXT NOT NULL,
                    word TEXT NOT NULL,
                    error_count INTEGER NOT NULL DEFAULT 1,
                    last_error_at TEXT NOT NULL,
                    UNIQUE(profile_id, language, word)
                )
            """)

        elif "profile_id" not in difficult_columns:
            connection.execute("""
                CREATE TABLE difficult_words_new (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    profile_id INTEGER NOT NULL,
                    language TEXT NOT NULL,
                    word TEXT NOT NULL,
                    error_count INTEGER NOT NULL DEFAULT 1,
                    last_error_at TEXT NOT NULL,
                    UNIQUE(profile_id, language, word)
                )
            """)

            connection.execute("""
                INSERT INTO difficult_words_new (
                    id, profile_id, language, word,
                    error_count, last_error_at
                )
                SELECT
                    id, 1, language, word,
                    error_count, last_error_at
                FROM difficult_words
            """)

            connection.execute("DROP TABLE difficult_words")

            connection.execute("""
                ALTER TABLE difficult_words_new
                RENAME TO difficult_words
            """)
        # Cele nauki dla poszczególnych profili.
        connection.execute("""
            CREATE TABLE IF NOT EXISTS learning_goals (
                profile_id INTEGER PRIMARY KEY,
                daily_minutes INTEGER NOT NULL DEFAULT 20,
                daily_trainings INTEGER NOT NULL DEFAULT 1,
                updated_at TEXT NOT NULL
            )
        """)

        # Codzienne wyzwania dla poszczególnych profili.
        connection.execute("""
            CREATE TABLE IF NOT EXISTS daily_challenges (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                profile_id INTEGER NOT NULL,
                challenge_date TEXT NOT NULL,
                language TEXT NOT NULL,
                challenge_text TEXT NOT NULL,
                completed INTEGER NOT NULL DEFAULT 0,
                completed_at TEXT,
                UNIQUE(profile_id, challenge_date)
            )
        """)

def save_learning_activity(
    activity_type,
    language,
    started_at,
    completed_at,
    profile_id,
    level=None,
    topic=None,
    scenario=None,
    correct_count=None,
    total_count=None,
    score_percentage=None,
    details=None,
):
    """Zapisuje ukończoną aktywność przypisaną do profilu."""

    initialize_database()

    if not isinstance(profile_id, int) or profile_id <= 0:
        raise ValueError("Nieprawidłowy identyfikator profilu.")

    details_json = json.dumps(details or {}, ensure_ascii=False)

    with get_connection() as connection:
        profile = connection.execute("""
            SELECT id
            FROM user_profiles
            WHERE id = ?
        """, (profile_id,)).fetchone()

        if profile is None:
            raise ValueError("Nie znaleziono wskazanego profilu.")

        cursor = connection.execute("""
            INSERT INTO learning_history (
                activity_type, language, level, topic, scenario,
                started_at, completed_at, correct_count,
                total_count, score_percentage, details_json,
                profile_id
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            activity_type,
            language,
            level,
            topic,
            scenario,
            started_at,
            completed_at,
            correct_count,
            total_count,
            score_percentage,
            details_json,
            profile_id,
        ))

        return cursor.lastrowid



def get_learning_history(profile_id, limit=100):
    """Pobiera ostatnie aktywności konkretnego profilu."""

    initialize_database()

    if not isinstance(profile_id, int) or profile_id <= 0:
        raise ValueError("Nieprawidłowy identyfikator profilu.")

    if not isinstance(limit, int) or limit <= 0:
        raise ValueError("Limit musi być dodatnią liczbą całkowitą.")

    with get_connection() as connection:
        rows = connection.execute("""
            SELECT *
            FROM learning_history
            WHERE profile_id = ?
            ORDER BY completed_at DESC, id DESC
            LIMIT ?
        """, (profile_id, limit)).fetchall()

        return [dict(row) for row in rows]

def save_difficult_word(profile_id, language, word):
    """Dodaje trudne słowo lub zwiększa liczbę błędów dla profilu."""

    initialize_database()

    if not isinstance(profile_id, int) or profile_id <= 0:
        raise ValueError("Nieprawidłowy identyfikator profilu.")

    timestamp = datetime.now(timezone.utc).isoformat()

    with get_connection() as connection:
        profile = connection.execute("""
            SELECT id
            FROM user_profiles
            WHERE id = ?
        """, (profile_id,)).fetchone()

        if profile is None:
            raise ValueError("Nie znaleziono wskazanego profilu.")

        connection.execute("""
            INSERT INTO difficult_words (
                profile_id, language, word,
                error_count, last_error_at
            )
            VALUES (?, ?, ?, 1, ?)
            ON CONFLICT(profile_id, language, word)
            DO UPDATE SET
                error_count = error_count + 1,
                last_error_at = excluded.last_error_at
        """, (profile_id, language, word, timestamp))


def get_difficult_words(profile_id, language=None):
    """Pobiera trudne słówka przypisane do konkretnego profilu."""

    initialize_database()

    if not isinstance(profile_id, int) or profile_id <= 0:
        raise ValueError("Nieprawidłowy identyfikator profilu.")

    with get_connection() as connection:
        if language:
            rows = connection.execute("""
                SELECT *
                FROM difficult_words
                WHERE profile_id = ?
                  AND language = ?
                ORDER BY error_count DESC, last_error_at DESC
            """, (profile_id, language)).fetchall()
        else:
            rows = connection.execute("""
                SELECT *
                FROM difficult_words
                WHERE profile_id = ?
                ORDER BY error_count DESC, last_error_at DESC
            """, (profile_id,)).fetchall()

        return [dict(row) for row in rows]
    
def get_learning_statistics(profile_id, language=None):
    """Pobiera ogólne statystyki nauki dla konkretnego profilu."""

    initialize_database()

    if not isinstance(profile_id, int) or profile_id <= 0:
        raise ValueError("Nieprawidłowy identyfikator profilu.")

    with get_connection() as connection:
        if language:
            row = connection.execute("""
                SELECT
                    COUNT(*) AS total_activities,
                    COUNT(score_percentage) AS scored_activities,
                    COALESCE(SUM(correct_count), 0) AS correct_answers,
                    COALESCE(SUM(total_count), 0) AS total_answers,
                    AVG(score_percentage) AS average_score
                FROM learning_history
                WHERE profile_id = ?
                  AND language = ?
            """, (profile_id, language)).fetchone()
        else:
            row = connection.execute("""
                SELECT
                    COUNT(*) AS total_activities,
                    COUNT(score_percentage) AS scored_activities,
                    COALESCE(SUM(correct_count), 0) AS correct_answers,
                    COALESCE(SUM(total_count), 0) AS total_answers,
                    AVG(score_percentage) AS average_score
                FROM learning_history
                WHERE profile_id = ?
            """, (profile_id,)).fetchone()

        statistics = dict(row)

        statistics["average_score"] = (
            round(statistics["average_score"], 1)
            if statistics["average_score"] is not None
            else 0
        )

        statistics["accuracy"] = (
            round(
                statistics["correct_answers"]
                / statistics["total_answers"] * 100,
                1,
            )
            if statistics["total_answers"] > 0
            else 0
        )

        return statistics

def get_learning_statistics_by_type(profile_id, language=None):
    """Pobiera statystyki według rodzajów treningów dla profilu."""

    initialize_database()

    if not isinstance(profile_id, int) or profile_id <= 0:
        raise ValueError("Nieprawidłowy identyfikator profilu.")

    with get_connection() as connection:
        if language:
            rows = connection.execute("""
                SELECT
                    activity_type,
                    COUNT(*) AS total_activities,
                    COUNT(score_percentage) AS scored_activities,
                    COALESCE(SUM(correct_count), 0) AS correct_answers,
                    COALESCE(SUM(total_count), 0) AS total_answers,
                    AVG(score_percentage) AS average_score
                FROM learning_history
                WHERE profile_id = ?
                  AND language = ?
                GROUP BY activity_type
                ORDER BY total_activities DESC
            """, (profile_id, language)).fetchall()
        else:
            rows = connection.execute("""
                SELECT
                    activity_type,
                    COUNT(*) AS total_activities,
                    COUNT(score_percentage) AS scored_activities,
                    COALESCE(SUM(correct_count), 0) AS correct_answers,
                    COALESCE(SUM(total_count), 0) AS total_answers,
                    AVG(score_percentage) AS average_score
                FROM learning_history
                WHERE profile_id = ?
                GROUP BY activity_type
                ORDER BY total_activities DESC
            """, (profile_id,)).fetchall()

        results = []

        for row in rows:
            statistics = dict(row)

            statistics["average_score"] = (
                round(statistics["average_score"], 1)
                if statistics["average_score"] is not None
                else 0
            )

            statistics["accuracy"] = (
                round(
                    statistics["correct_answers"]
                    / statistics["total_answers"] * 100,
                    1,
                )
                if statistics["total_answers"] > 0
                else 0
            )

            results.append(statistics)

        return results

def get_learning_progress(
    profile_id,
    language=None,
    activity_type=None,
):
    """Pobiera postępy treningowe konkretnego profilu."""

    initialize_database()

    if not isinstance(profile_id, int) or profile_id <= 0:
        raise ValueError("Nieprawidłowy identyfikator profilu.")

    conditions = [
        "profile_id = ?",
        "score_percentage IS NOT NULL",
    ]
    parameters = [profile_id]

    if language:
        conditions.append("language = ?")
        parameters.append(language)

    if activity_type:
        conditions.append("activity_type = ?")
        parameters.append(activity_type)

    where_clause = " AND ".join(conditions)

    with get_connection() as connection:
        rows = connection.execute(f"""
            SELECT
                id,
                activity_type,
                language,
                level,
                topic,
                correct_count,
                total_count,
                score_percentage,
                completed_at
            FROM learning_history
            WHERE {where_clause}
            ORDER BY completed_at ASC, id ASC
        """, parameters).fetchall()

        return [dict(row) for row in rows]

def get_learning_goals(profile_id):
    """Pobiera cele nauki profilu lub zwraca wartości domyślne."""

    initialize_database()

    if not isinstance(profile_id, int) or profile_id <= 0:
        raise ValueError("Nieprawidłowy identyfikator profilu.")

    with get_connection() as connection:
        row = connection.execute("""
            SELECT daily_minutes, daily_trainings
            FROM learning_goals
            WHERE profile_id = ?
        """, (profile_id,)).fetchone()

        if row:
            return dict(row)

        return {
            "daily_minutes": 20,
            "daily_trainings": 1,
        }


def save_learning_goals(
    profile_id,
    daily_minutes,
    daily_trainings,
):
    """Zapisuje lub aktualizuje cele nauki profilu."""

    initialize_database()

    if not isinstance(profile_id, int) or profile_id <= 0:
        raise ValueError("Nieprawidłowy identyfikator profilu.")

    if not isinstance(daily_minutes, int) or not 1 <= daily_minutes <= 600:
        raise ValueError("Cel minut musi wynosić od 1 do 600.")

    if not isinstance(daily_trainings, int) or not 1 <= daily_trainings <= 20:
        raise ValueError("Cel treningów musi wynosić od 1 do 20.")

    timestamp = datetime.now(timezone.utc).isoformat()

    with get_connection() as connection:
        profile = connection.execute("""
            SELECT id
            FROM user_profiles
            WHERE id = ?
        """, (profile_id,)).fetchone()

        if profile is None:
            raise ValueError("Nie znaleziono wskazanego profilu.")

        connection.execute("""
            INSERT INTO learning_goals (
                profile_id,
                daily_minutes,
                daily_trainings,
                updated_at
            )
            VALUES (?, ?, ?, ?)
            ON CONFLICT(profile_id)
            DO UPDATE SET
                daily_minutes = excluded.daily_minutes,
                daily_trainings = excluded.daily_trainings,
                updated_at = excluded.updated_at
        """, (
            profile_id,
            daily_minutes,
            daily_trainings,
            timestamp,
        ))

def get_daily_learning_progress(profile_id):
    """Oblicza dzienny postęp i aktualną serię dni nauki."""

    initialize_database()

    if not isinstance(profile_id, int) or profile_id <= 0:
        raise ValueError("Nieprawidłowy identyfikator profilu.")

    from datetime import timedelta

    now = datetime.now().astimezone()
    today = now.date()

    local_midnight = datetime.combine(
        today,
        datetime.min.time(),
        tzinfo=now.tzinfo,
    )

    tomorrow_midnight = local_midnight + timedelta(days=1)

    start_utc = local_midnight.astimezone(
        timezone.utc
    ).isoformat()

    end_utc = tomorrow_midnight.astimezone(
        timezone.utc
    ).isoformat()

    with get_connection() as connection:

        rows = connection.execute("""
            SELECT started_at, completed_at
            FROM learning_history
            WHERE profile_id = ?
              AND completed_at >= ?
              AND completed_at < ?
        """, (
            profile_id,
            start_utc,
            end_utc,
        )).fetchall()

        total_trainings = len(rows)
        total_minutes = 0

        for row in rows:
            try:
                started = datetime.fromisoformat(
                    row["started_at"]
                )
                completed = datetime.fromisoformat(
                    row["completed_at"]
                )

                duration = (
                    completed - started
                ).total_seconds() / 60

                if duration > 0:
                    total_minutes += duration

            except (ValueError, TypeError):
                continue

        activity_days = connection.execute("""
            SELECT DISTINCT date(completed_at)
            FROM learning_history
            WHERE profile_id = ?
            ORDER BY date(completed_at) DESC
        """, (profile_id,)).fetchall()

    activity_dates = set()

    for row in activity_days:
        try:
            activity_date = datetime.fromisoformat(
                row[0]
            ).date()

            activity_dates.add(activity_date)

        except (ValueError, TypeError):
            continue

    streak = 0
    check_date = today

    if check_date not in activity_dates:
        check_date -= timedelta(days=1)

    while check_date in activity_dates:
        streak += 1
        check_date -= timedelta(days=1)

    goals = get_learning_goals(profile_id)

    minutes_goal = goals["daily_minutes"]
    trainings_goal = goals["daily_trainings"]

    minutes_progress = min(
        total_minutes / minutes_goal * 100,
        100,
    )

    trainings_progress = min(
        total_trainings / trainings_goal * 100,
        100,
    )

    overall_progress = (
        minutes_progress + trainings_progress
    ) / 2

    return {
        "total_minutes": round(total_minutes, 1),
        "total_trainings": total_trainings,
        "streak": streak,
        "minutes_goal": minutes_goal,
        "trainings_goal": trainings_goal,
        "minutes_progress": round(minutes_progress, 1),
        "trainings_progress": round(trainings_progress, 1),
        "overall_progress": round(overall_progress, 1),
    }

def get_daily_challenge(profile_id, challenge_date):
    """Pobiera wyzwanie profilu na wskazany dzień."""

    initialize_database()

    if not isinstance(profile_id, int) or profile_id <= 0:
        raise ValueError("Nieprawidłowy identyfikator profilu.")

    with get_connection() as connection:
        row = connection.execute("""
            SELECT *
            FROM daily_challenges
            WHERE profile_id = ?
              AND challenge_date = ?
        """, (profile_id, challenge_date)).fetchone()

        return dict(row) if row else None


def save_daily_challenge(
    profile_id,
    challenge_date,
    language,
    challenge_text,
):
    """Zapisuje wyzwanie dzienne dla profilu."""

    initialize_database()

    if not isinstance(profile_id, int) or profile_id <= 0:
        raise ValueError("Nieprawidłowy identyfikator profilu.")

    if not language or not isinstance(language, str):
        raise ValueError("Podaj język wyzwania.")

    if not challenge_text or not isinstance(challenge_text, str):
        raise ValueError("Treść wyzwania nie może być pusta.")

    with get_connection() as connection:
        profile = connection.execute("""
            SELECT id
            FROM user_profiles
            WHERE id = ?
        """, (profile_id,)).fetchone()

        if profile is None:
            raise ValueError("Nie znaleziono wskazanego profilu.")

        connection.execute("""
            INSERT INTO daily_challenges (
                profile_id,
                challenge_date,
                language,
                challenge_text,
                completed,
                completed_at
            )
            VALUES (?, ?, ?, ?, 0, NULL)
            ON CONFLICT(profile_id, challenge_date)
            DO NOTHING
        """, (
            profile_id,
            challenge_date,
            language,
            challenge_text,
        ))

    return get_daily_challenge(profile_id, challenge_date)


def complete_daily_challenge(profile_id, challenge_date):
    """Oznacza dzienne wyzwanie jako ukończone."""

    initialize_database()

    if not isinstance(profile_id, int) or profile_id <= 0:
        raise ValueError("Nieprawidłowy identyfikator profilu.")

    timestamp = datetime.now(timezone.utc).isoformat()

    with get_connection() as connection:
        connection.execute("""
            UPDATE daily_challenges
            SET completed = 1,
                completed_at = ?
            WHERE profile_id = ?
              AND challenge_date = ?
        """, (
            timestamp,
            profile_id,
            challenge_date,
        ))