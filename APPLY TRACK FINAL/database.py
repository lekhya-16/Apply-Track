import sqlite3
from contextlib import closing
from pathlib import Path

import pandas as pd

DB_FILE = Path(__file__).with_name("applications.db")

APPLICATION_COLUMNS = (
    "company", "role", "status", "date_applied", "deadline",
    "salary", "notes", "job_description", "location", "job_type", "job_url",
)

COLUMNS = ", ".join(APPLICATION_COLUMNS)
PLACEHOLDERS = ", ".join("?" for _ in APPLICATION_COLUMNS)
INSERT_SQL = f"INSERT INTO applications ({COLUMNS}) VALUES ({PLACEHOLDERS})"


def init_db():
    with closing(sqlite3.connect(DB_FILE)) as conn, conn:
        conn.execute("BEGIN IMMEDIATE")
        conn.execute("""
            CREATE TABLE IF NOT EXISTS applications (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                company TEXT NOT NULL,
                role TEXT NOT NULL,
                status TEXT NOT NULL,
                date_applied TEXT NOT NULL,
                deadline TEXT,
                salary TEXT,
                notes TEXT,
                job_description TEXT,
                location TEXT NOT NULL DEFAULT '',
                job_type TEXT NOT NULL DEFAULT '',
                job_url TEXT NOT NULL DEFAULT ''
            )
        """)
        existing = {row[1] for row in conn.execute("PRAGMA table_info(applications)")}
        for column in ("location", "job_type", "job_url"):
            if column not in existing:
                conn.execute(f"ALTER TABLE applications ADD COLUMN {column} TEXT NOT NULL DEFAULT ''")


def add_application(company, role, status, date_applied, deadline, salary, notes, job_description,
                    location="", job_type="", job_url=""):
    with closing(sqlite3.connect(DB_FILE)) as conn, conn:
        conn.execute(INSERT_SQL, (
            company, role, status, date_applied, deadline, salary, notes, job_description,
            location, job_type, job_url,
        ))


def get_applications():
    with closing(sqlite3.connect(DB_FILE)) as conn:
        return pd.read_sql_query(f"SELECT id, {COLUMNS} FROM applications ORDER BY id", conn)


def update_application(app_id, values):
    assignments = ", ".join(f"{column} = ?" for column in APPLICATION_COLUMNS)
    with closing(sqlite3.connect(DB_FILE)) as conn, conn:
        result = conn.execute(f"UPDATE applications SET {assignments} WHERE id = ?", (*values, app_id))
        return result.rowcount > 0


def delete_application(app_id):
    with closing(sqlite3.connect(DB_FILE)) as conn, conn:
        result = conn.execute("DELETE FROM applications WHERE id = ?", (app_id,))
        return result.rowcount > 0


def import_applications(records):
    with closing(sqlite3.connect(DB_FILE)) as conn, conn:
        conn.execute("BEGIN IMMEDIATE")
        known = {tuple(value if value is not None else "" for value in row)
                 for row in conn.execute(f"SELECT {COLUMNS} FROM applications")}
        fresh = []
        for record in records:
            signature = tuple(value if value is not None else "" for value in record)
            if signature not in known:
                known.add(signature)
                fresh.append(record)
        conn.executemany(INSERT_SQL, fresh)
        return len(fresh)
