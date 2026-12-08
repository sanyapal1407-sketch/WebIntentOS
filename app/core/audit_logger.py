
import sqlite3
import json
import uuid

from pathlib import Path
from datetime import datetime


# Store the database in the project's data folder
PROJECT_ROOT = Path(__file__).resolve().parents[2]
DATA_DIR = PROJECT_ROOT / "data"
DATABASE_PATH = DATA_DIR / "audit_logs.db"


def get_connection():
    DATA_DIR.mkdir(exist_ok=True)

    connection = sqlite3.connect(DATABASE_PATH)
    connection.row_factory = sqlite3.Row

    return connection


def initialize_audit_db():

    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS audit_logs (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                workflow_id TEXT NOT NULL,
                timestamp TEXT NOT NULL,
                user_role TEXT NOT NULL,
                action TEXT NOT NULL,
                event TEXT NOT NULL,
                status TEXT NOT NULL,
                details TEXT
            )
        """)

        connection.commit()

    finally:
        connection.close()


def log_event(
    workflow_id,
    user_role,
    action,
    event,
    status,
    details=None
):

    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            INSERT INTO audit_logs (
                workflow_id,
                timestamp,
                user_role,
                action,
                event,
                status,
                details
            )
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (
            workflow_id,
            datetime.now().isoformat(),
            user_role,
            action,
            event,
            status,
            json.dumps(details or {})
        ))

        connection.commit()

        return cursor.lastrowid

    finally:
        connection.close()


def get_audit_logs(workflow_id=None):

    connection = get_connection()

    try:
        cursor = connection.cursor()

        if workflow_id:
            cursor.execute("""
                SELECT * FROM audit_logs
                WHERE workflow_id = ?
                ORDER BY id DESC
            """, (workflow_id,))
        else:
            cursor.execute("""
                SELECT * FROM audit_logs
                ORDER BY id DESC
            """)

        rows = cursor.fetchall()

        logs = []

        for row in rows:
            log = dict(row)
            log["details"] = json.loads(log["details"] or "{}")
            logs.append(log)

        return logs

    finally:
        connection.close()
