import os
import sqlite3
from datetime import date

DB_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "day.db")


def run(sql, params=(), fetch=False):
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    try:
        cur = conn.execute(sql, params)
        rows = [dict(r) for r in cur.fetchall()] if fetch else None
        conn.commit()
        return rows
    finally:
        conn.close()


def init_db():
    run("""
        CREATE TABLE IF NOT EXISTS Entries (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date TEXT NOT NULL,
            kind TEXT NOT NULL CHECK (kind IN ('goal', 'work')),
            activity TEXT NOT NULL,
            start TEXT NOT NULL,
            end TEXT NOT NULL
        )""")


def today():
    return date.today().isoformat()


def add_entry(day, kind, activity, start, end):
    run("INSERT INTO Entries (date, kind, activity, start, end) VALUES (?, ?, ?, ?, ?)",
        (day, kind, activity, start, end))


def get_entries(day, kind):
    return run("SELECT id, activity, start, end FROM Entries WHERE date = ? AND kind = ? ORDER BY start",
               (day, kind), fetch=True)


def delete_entry(entry_id, day):
    run("DELETE FROM Entries WHERE id = ? AND date = ?", (entry_id, day))


if __name__ == "__main__":
    init_db()
    print("day.db is ready")
