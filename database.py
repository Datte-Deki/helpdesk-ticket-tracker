import sqlite3

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent


def get_connection(db_path="helpdesk.db"):
    full_path = BASE_DIR / db_path
    if not full_path.is_file():
        raise FileNotFoundError(f"Database not found: {full_path}")
    connection = sqlite3.connect(full_path)
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA foreign_keys = ON")
    return connection

def get_all_tickets():
    connection = get_connection()
    try:
        cursor = connection.execute("SELECT * FROM tickets;")
        rows = cursor.fetchall()
        return rows
    finally:
        connection.close()
   
    


def insert_ticket(issue, priority):
    connection = get_connection()
    try:
        cursor = connection.execute(
            "INSERT INTO tickets (issue, priority) VALUES (?, ?)",
            (issue, priority)
        )
        ticket_id= cursor.lastrowid
        connection.commit()
        return ticket_id
    finally:
        connection.close()
    
    


def get_ticket_by_id(ticket_id):
    connection = get_connection()
    try:
        cursor = connection.execute(
            "SELECT * FROM tickets WHERE id = ?",
            (ticket_id,)
        )
            
        ticket = cursor.fetchone()
        return ticket
    finally:
        connection.close()
    
    
def update_ticket_status_with_history(ticket_id, new_status, db_path="helpdesk.db"):
    new_status = new_status.strip().lower()
    allowed_statuses=["open","in progress", "closed"]
    if new_status not in allowed_statuses:
            return "invalid_status"
    
    connection = get_connection(db_path)
    
    try:
        connection.execute("BEGIN IMMEDIATE")
        cursor = connection.execute(
            "SELECT status FROM tickets WHERE id = ?",
            (ticket_id,)
        )

        ticket = cursor.fetchone()
        if ticket is None:
            connection.rollback()
            return "not_found"
        old_status = ticket["status"]
        if old_status == new_status:
            connection.rollback()
            return "no_change"
        connection.execute(
            "UPDATE tickets SET status = ? WHERE id = ?",
            (new_status, ticket_id)
        )
        connection.execute(
            "INSERT INTO ticket_history (ticket_id, old_status, new_status) VALUES(?, ?, ?)",
            (ticket_id, old_status, new_status)
        )
        connection.commit()
        return "updated"
    except sqlite3.Error:
        connection.rollback()
        raise
    finally:
        connection.close()
    
def get_ticket_history(ticket_id):
    connection = get_connection()
    try:
        cursor = connection.execute(
            "SELECT * FROM ticket_history WHERE ticket_id = ? ORDER BY id ASC",
            (ticket_id,)
        )
        rows = cursor.fetchall()
        return rows
    finally:
        connection.close()

def get_all_ticket_history(db_path="helpdesk.db"):
    connection = get_connection(db_path)
    try:
        cursor = connection.execute(
            """
            SELECT
                h.ticket_id,
                t.issue,
                h.old_status,
                h.new_status,
                h.changed_at
            FROM ticket_history AS h
            JOIN tickets AS t ON h.ticket_id = t.id
            ORDER BY h.changed_at DESC, h.id DESC;
            """
        )
        rows = cursor.fetchall()
        return rows
    finally:
        connection.close()

    