import sqlite3
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

def initialize_database(db_path):
    connection = sqlite3.connect(db_path)

    connection.execute("""
        CREATE TABLE IF NOT EXISTS tickets (
        id INTEGER PRIMARY KEY,
        issue TEXT NOT NULL,
        priority TEXT NOT NULL,
        status TEXT NOT NULL DEFAULT 'open'
        );
    """)

    connection.execute("""
        CREATE TABLE IF NOT EXISTS ticket_history (
            id INTEGER PRIMARY KEY,
            ticket_id INTEGER NOT NULL,
            old_status TEXT NOT NULL,
            new_status TEXT NOT NULL,
            changed_at TEXT DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (ticket_id) REFERENCES tickets(id)
        );
    """)

    connection.commit()
    connection.close()

if __name__ == "__main__":
    db_name = sys.argv[1] if len(sys.argv) > 1 else "helpdesk.db"

    initialize_database(BASE_DIR / db_name)