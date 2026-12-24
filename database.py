import sqlite3
from pathlib import Path

DATABASE_PATH = Path(__file__).parent / "database" / "maintenance.db"
def create_table():
    """Create the maintenance complaints table if it does not exist."""

    DATABASE_PATH.parent.mkdir(parents=True, exist_ok=True)

    connection = sqlite3.connect(DATABASE_PATH)

    try:
        cursor = connection.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS maintenance_complaints (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                complaint TEXT NOT NULL,
                category TEXT NOT NULL,
                priority TEXT NOT NULL,
                created_at DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        """)

        connection.commit()
    finally:
        connection.close()


def insert_complaint(classification):
    """Save a validated complaint classification."""

    connection = sqlite3.connect(DATABASE_PATH)

    try:
        cursor = connection.cursor()

        cursor.execute("""
            INSERT INTO maintenance_complaints
            (complaint, category, priority)
            VALUES (?, ?, ?)
        """, (
            classification["complaint"],
            classification["category"],
            classification["priority"]
        ))

        connection.commit()
        return cursor.lastrowid
    finally:
        connection.close()


def get_complaint(complaint_id):
    """Retrieve a complaint using its database ID."""

    connection = sqlite3.connect(DATABASE_PATH)

    try:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT id, complaint, category, priority, created_at
            FROM maintenance_complaints
            WHERE id = ?
        """, (complaint_id,))

        return cursor.fetchone()
    finally:
        connection.close()
