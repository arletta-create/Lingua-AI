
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
    """Tworzy tabele, jeśli jeszcze nie istnieją."""

    with get_connection() as connection:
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
                details_json TEXT
            )
        """)

        connection.execute("""
            CREATE TABLE IF NOT EXISTS difficult_words (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                language TEXT NOT NULL,
                word TEXT NOT NULL,
                error_count INTEGER NOT NULL DEFAULT 1,
                last_error_at TEXT NOT NULL,
                UNIQUE(language, word)
            )
        """)


def save_learning_activity(
    activity_type,
    language,
    started_at,
    completed_at,
    level=None,
    topic=None,
    scenario=None,
    correct_count=None,
    total_count=None,
    score_percentage=None,
    details=None,
):
    """Zapisuje ukończoną aktywność."""

    initialize_database()

    details_json = json.dumps(details or {}, ensure_ascii=False)

    with get_connection() as connection:
        cursor = connection.execute("""
            INSERT INTO learning_history (
                activity_type, language, level, topic, scenario,
                started_at, completed_at, correct_count,
                total_count, score_percentage, details_json
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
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
        ))

        return cursor.lastrowid


def get_learning_history(limit=100):
    """Pobiera ostatnie aktywności."""

    initialize_database()

    with get_connection() as connection:
        rows = connection.execute("""
            SELECT *
            FROM learning_history
            ORDER BY completed_at DESC, id DESC
            LIMIT ?
        """, (limit,)).fetchall()

        return [dict(row) for row in rows]


def save_difficult_word(language, word):
    """Dodaje trudne słowo lub zwiększa liczbę błędów."""

    initialize_database()

    timestamp = datetime.now(timezone.utc).isoformat()

    with get_connection() as connection:
        connection.execute("""
            INSERT INTO difficult_words (
                language, word, error_count, last_error_at
            )
            VALUES (?, ?, 1, ?)
            ON CONFLICT(language, word)
            DO UPDATE SET
                error_count = error_count + 1,
                last_error_at = excluded.last_error_at
        """, (language, word, timestamp))


def get_difficult_words(language=None):
    """Pobiera listę trudnych słówek."""

    initialize_database()

    with get_connection() as connection:
        if language:
            rows = connection.execute("""
                SELECT *
                FROM difficult_words
                WHERE language = ?
                ORDER BY error_count DESC, last_error_at DESC
            """, (language,)).fetchall()
        else:
            rows = connection.execute("""
                SELECT *
                FROM difficult_words
                ORDER BY error_count DESC, last_error_at DESC
            """).fetchall()

        return [dict(row) for row in rows]


def get_learning_statistics(language=None):
    """Pobiera ogólne statystyki nauki."""

    initialize_database()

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
                WHERE language = ?
            """, (language,)).fetchone()
        else:
            row = connection.execute("""
                SELECT
                    COUNT(*) AS total_activities,
                    COUNT(score_percentage) AS scored_activities,
                    COALESCE(SUM(correct_count), 0) AS correct_answers,
                    COALESCE(SUM(total_count), 0) AS total_answers,
                    AVG(score_percentage) AS average_score
                FROM learning_history
            """).fetchone()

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


def get_learning_statistics_by_type(language=None):
    """Pobiera statystyki z podziałem na rodzaje treningów."""

    initialize_database()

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
                WHERE language = ?
                GROUP BY activity_type
                ORDER BY total_activities DESC
            """, (language,)).fetchall()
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
                GROUP BY activity_type
                ORDER BY total_activities DESC
            """).fetchall()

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

def get_learning_progress(language=None, activity_type=None):
    """Pobiera wyniki treningów w kolejności chronologicznej."""

    initialize_database()

    conditions = ["score_percentage IS NOT NULL"]
    parameters = []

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
