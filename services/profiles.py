
import sqlite3
from datetime import datetime, timezone

from services.history import DATABASE_PATH


def initialize_profiles_database():
    """Tworzy tabelę profili, jeśli jeszcze nie istnieje."""

    with sqlite3.connect(DATABASE_PATH) as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS user_profiles (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                display_name TEXT NOT NULL COLLATE NOCASE UNIQUE,
                encrypted_api_key TEXT,
                created_at TEXT NOT NULL,
                updated_at TEXT NOT NULL
            )
        """)


def create_profile(display_name):
    """Tworzy nowy profil użytkownika."""

    if not isinstance(display_name, str):
        raise ValueError("Nazwa profilu jest nieprawidłowa.")

    display_name = display_name.strip()

    if not display_name:
        raise ValueError("Podaj nazwę profilu.")

    if len(display_name) > 50:
        raise ValueError(
            "Nazwa profilu może mieć maksymalnie 50 znaków."
        )

    initialize_profiles_database()

    timestamp = datetime.now(timezone.utc).isoformat()

    try:
        with sqlite3.connect(DATABASE_PATH) as connection:
            cursor = connection.execute("""
                INSERT INTO user_profiles (
                    display_name,
                    encrypted_api_key,
                    created_at,
                    updated_at
                )
                VALUES (?, NULL, ?, ?)
            """, (display_name, timestamp, timestamp))

            return cursor.lastrowid

    except sqlite3.IntegrityError as error:
        raise ValueError(
            "Profil o takiej nazwie już istnieje."
        ) from error


def get_profiles():
    """Pobiera listę profili."""

    initialize_profiles_database()

    with sqlite3.connect(DATABASE_PATH) as connection:
        connection.row_factory = sqlite3.Row

        rows = connection.execute("""
            SELECT id, display_name, created_at, updated_at
            FROM user_profiles
            ORDER BY display_name COLLATE NOCASE
        """).fetchall()

        return [dict(row) for row in rows]


def get_profile(profile_id):
    """Pobiera pojedynczy profil."""

    initialize_profiles_database()

    with sqlite3.connect(DATABASE_PATH) as connection:
        connection.row_factory = sqlite3.Row

        row = connection.execute("""
            SELECT id, display_name, created_at, updated_at
            FROM user_profiles
            WHERE id = ?
        """, (profile_id,)).fetchone()

        return dict(row) if row else None
