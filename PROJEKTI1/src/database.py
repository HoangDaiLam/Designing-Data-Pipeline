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
    """
    Opens and returns a connection to the SQLite database.
    Uses row_factory so rows behave like dictionaries.
    """
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row  # Allows column access by name
    conn.execute("PRAGMA foreign_keys = ON")  # Enforce foreign key constraints
    return conn


def initialize_database():
    """
    Creates the database file and required tables if they do not already exist.
    Called once at application startup.

    Tables created:
      - users  (id, username, password)
      - tasks  (id, user_id, title, description, status, created_at)
    """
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


# ──────────────────────────────────────────────
#  USER OPERATIONS
# ──────────────────────────────────────────────

def create_user(username: str, hashed_password: str) -> bool:
    """
    Inserts a new user record into the users table.

    Args:
        username        (str): The unique username chosen by the user.
        hashed_password (str): The bcrypt/hashlib hashed password string.

    Returns:
        bool: True if the user was created successfully, False if the
              username already exists or another error occurred.
    """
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
    """
    Fetches a single user record matching the given username.

    Args:
        username (str): The username to look up.

    Returns:
        sqlite3.Row | None: The user row (with id, username, password),
                            or None if no match is found.
    """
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


# ──────────────────────────────────────────────
#  TASK OPERATIONS  (full CRUD)
# ──────────────────────────────────────────────

def create_task(user_id: int, title: str, description: str, status: str) -> bool:
    """
    Inserts a new task record linked to the given user.

    Args:
        user_id     (int): The owning user's primary key.
        title       (str): Short task title.
        description (str): Longer task description.
        status      (str): One of 'Pending', 'In Progress', 'Completed'.

    Returns:
        bool: True on success, False on failure.
    """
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
    """
    Retrieves all tasks belonging to the specified user, ordered by creation date.

    Args:
        user_id (int): The owning user's primary key.

    Returns:
        list[sqlite3.Row]: A list of task rows (may be empty).
    """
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
    """
    Retrieves a single task by its primary key.

    Args:
        task_id (int): The task's primary key.

    Returns:
        sqlite3.Row | None: The task row or None.
    """
    conn = get_connection()
    cursor = conn.execute("SELECT * FROM tasks WHERE id = ?", (task_id,))
    task = cursor.fetchone()
    conn.close()
    return task


def update_task(task_id: int, title: str, description: str, status: str) -> bool:
    """
    Updates the title, description, and status of an existing task.

    Args:
        task_id     (int): Primary key of the task to update.
        title       (str): New title.
        description (str): New description.
        status      (str): New status value.

    Returns:
        bool: True on success, False on failure.
    """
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
    """
    Permanently deletes a task record from the database.

    Args:
        task_id (int): Primary key of the task to delete.

    Returns:
        bool: True on success, False on failure.
    """
    try:
        conn = get_connection()
        conn.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
        conn.commit()
        conn.close()
        return True
    except Exception as exc:
        print(f"[database] delete_task error: {exc}")
        return False