
import sqlite3
from pathlib import Path


# Locate the project root directory
PROJECT_ROOT = Path(__file__).resolve().parents[2]

# Database storage location
DATABASE_PATH = PROJECT_ROOT / "data" / "infinty.db"


def get_connection():
    """Create and return a database connection."""

    connection = sqlite3.connect(DATABASE_PATH)

    # Return database rows that support column-name access
    connection.row_factory = sqlite3.Row

    return connection


def initialize_database():
    """Create the database and tasks table if necessary."""

    # Ensure the data directory exists
    DATABASE_PATH.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    connection = get_connection()

    try:
        connection.execute(
            """
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,

                title TEXT NOT NULL,

                description TEXT NOT NULL DEFAULT '',

                priority TEXT NOT NULL DEFAULT 'Medium'
                    CHECK (
                        priority IN (
                            'Low',
                            'Medium',
                            'High',
                            'Urgent'
                        )
                    ),

                due_date TEXT,

                completed INTEGER NOT NULL DEFAULT 0
                    CHECK (completed IN (0, 1)),

                created_at TEXT NOT NULL
            )
            """
        )

        connection.commit()

    finally:
        connection.close()
