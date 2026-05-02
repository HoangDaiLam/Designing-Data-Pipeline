"""
database.py
-----------
Handles all SQLite database operations for the Tasklist Application.
Provides functions for:
  - Initializing the database and creating tables
  - User CRUD operations
  - Task CRUD operations
"""

import sqlite3
import os
from datetime import datetime

# Path to the SQLite database file (stored in the project root)
DB_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), "tasklist.db")


def get_connection():

    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row  # Allows column access by name
    conn.execute("PRAGMA foreign_keys = ON")  # Enforce foreign key constraints
    return conn


def initialize_database():

    conn = get_connection()
    cursor = conn.cursor()

    # Create users table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id       INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT    NOT NULL UNIQUE,
            password TEXT    NOT NULL
        )
    """)

    # Create tasks table with a foreign key referencing users
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS tasks (
            id          INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id     INTEGER NOT NULL,
            title       TEXT    NOT NULL,
            description TEXT    DEFAULT '',
            status      TEXT    NOT NULL DEFAULT 'Pending',
            created_at  TEXT    NOT NULL,
            FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
        )
    """)

    conn.commit()
    conn.close()


def create_user(username: str, hashed_password: str) -> bool:


    try:
        conn = get_connection()
        conn.execute(
            "INSERT INTO users (username, password) VALUES (?, ?)",
            (username, hashed_password)
        )
        conn.commit()
        conn.close()
        return True
    except sqlite3.IntegrityError:
        # Username already taken
        return False


def get_user_by_username(username: str):

    conn = get_connection()
    cursor = conn.execute(
        "SELECT * FROM users WHERE username = ?", (username,)
    )
    user = cursor.fetchone()
    conn.close()
    return user


def get_user_by_id(user_id: int):
    """
    Fetches a single user record by primary key.

    Args:
        user_id (int): The user's primary key.

    Returns:
        sqlite3.Row | None: The user row or None.
    """
    conn = get_connection()
    cursor = conn.execute(
        "SELECT * FROM users WHERE id = ?", (user_id,)
    )
    user = cursor.fetchone()
    conn.close()
    return user



def create_task(user_id: int, title: str, description: str, status: str) -> bool:

    try:
        created_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        conn = get_connection()
        conn.execute(
            """INSERT INTO tasks (user_id, title, description, status, created_at)
               VALUES (?, ?, ?, ?, ?)""",
            (user_id, title, description, status, created_at)
        )
        conn.commit()
        conn.close()
        return True
    except Exception as exc:
        print(f"[database] create_task error: {exc}")
        return False


def get_tasks_for_user(user_id: int) -> list:

    conn = get_connection()
    cursor = conn.execute(
        """SELECT * FROM tasks
           WHERE user_id = ?
           ORDER BY created_at DESC""",
        (user_id,)
    )
    tasks = cursor.fetchall()
    conn.close()
    return tasks


def get_task_by_id(task_id: int):

    conn = get_connection()
    cursor = conn.execute("SELECT * FROM tasks WHERE id = ?", (task_id,))
    task = cursor.fetchone()
    conn.close()
    return task


def update_task(task_id: int, title: str, description: str, status: str) -> bool:

    try:
        conn = get_connection()
        conn.execute(
            """UPDATE tasks
               SET title = ?, description = ?, status = ?
               WHERE id = ?""",
            (title, description, status, task_id)
        )
        conn.commit()
        conn.close()
        return True
    except Exception as exc:
        print(f"[database] update_task error: {exc}")
        return False


def delete_task(task_id: int) -> bool:

    try:
        conn = get_connection()
        conn.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
        conn.commit()
        conn.close()
        return True
    except Exception as exc:
        print(f"[database] delete_task error: {exc}")
        return False