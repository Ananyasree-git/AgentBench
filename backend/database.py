import sqlite3
from pathlib import Path


# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
DB_PATH = DATA_DIR / "agentbench.db"


# Establish database connection
def get_connection():
    DATA_DIR.mkdir(parents=True, exist_ok=True)

    return sqlite3.connect(DB_PATH)


# Create database and tasks table
def initialize_database():
    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                description TEXT NOT NULL,
                priority TEXT NOT NULL DEFAULT 'Medium'
                    CHECK(priority IN ('Critical', 'High', 'Medium', 'Low')),
                status TEXT NOT NULL DEFAULT 'Pending'
                    CHECK(status IN ('Pending', 'Completed')),
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

        connection.commit()

        print("Database initialized successfully.")

    finally:
        connection.close()


# Add a new task
def add_task(description, priority="Medium"):

    if not description.strip():
        raise ValueError("Task description cannot be empty.")

    allowed_priorities = ["Critical", "High", "Medium", "Low"]

    if priority not in allowed_priorities:
        raise ValueError("Invalid priority.")

    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute(
            """
            INSERT INTO tasks (description, priority)
            VALUES (?, ?)
            """,
            (description, priority)
        )

        connection.commit()

        return cursor.lastrowid

    finally:
        connection.close()


# Retrieve all tasks
def get_all_tasks():

    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT id, description, priority, status, created_at
            FROM tasks
            ORDER BY id
        """)

        return cursor.fetchall()

    finally:
        connection.close()


# Update task status
def update_task_status(task_id, status):

    allowed_statuses = ["Pending", "Completed"]

    if status not in allowed_statuses:
        raise ValueError("Invalid task status.")

    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute(
            """
            UPDATE tasks
            SET status = ?
            WHERE id = ?
            """,
            (status, task_id)
        )

        connection.commit()

        return cursor.rowcount > 0

    finally:
        connection.close()


# Delete a task
def delete_task(task_id):

    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute(
            """
            DELETE FROM tasks
            WHERE id = ?
            """,
            (task_id,)
        )

        connection.commit()

        return cursor.rowcount > 0

    finally:
        connection.close()


# Run this file independently to initialize the database
if __name__ == "__main__":
    initialize_database()