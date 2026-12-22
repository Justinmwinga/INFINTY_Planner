
from contextlib import closing

from app.database.database import get_connection
from app.models.task import Task


class TaskService:
    """Handles task operations and database communication."""

    @staticmethod
    def create_task(task: Task) -> int:
        """Save a new task and return its database ID."""

        if not task.title.strip():
            raise ValueError("Task title cannot be empty.")

        valid_priorities = {
            "Low",
            "Medium",
            "High",
            "Urgent",
        }

        if task.priority not in valid_priorities:
            raise ValueError("Invalid task priority.")

        with closing(get_connection()) as connection:
            cursor = connection.execute(
                """
                INSERT INTO tasks (
                    title,
                    description,
                    priority,
                    due_date,
                    completed,
                    created_at
                )
                VALUES (?, ?, ?, ?, ?, ?)
                """,
                (
                    task.title.strip(),
                    task.description,
                    task.priority,
                    task.due_date,
                    int(task.completed),
                    task.created_at,
                ),
            )

            connection.commit()

            return cursor.lastrowid

    @staticmethod
    def get_all_tasks() -> list[Task]:
        """Retrieve all tasks from the database."""

        with closing(get_connection()) as connection:
            rows = connection.execute(
                """
                SELECT *
                FROM tasks
                ORDER BY
                    completed ASC,
                    due_date IS NULL ASC,
                    due_date ASC,
                    id DESC
                """
            ).fetchall()

        return [
            TaskService._row_to_task(row)
            for row in rows
        ]

    @staticmethod
    def get_task(task_id: int) -> Task | None:
        """Retrieve one task using its database ID."""

        with closing(get_connection()) as connection:
            row = connection.execute(
                "SELECT * FROM tasks WHERE id = ?",
                (task_id,),
            ).fetchone()

        if row is None:
            return None

        return TaskService._row_to_task(row)

    @staticmethod
    def update_task(task: Task) -> bool:
        """Update an existing task."""

        if task.task_id is None:
            raise ValueError("Task ID is required.")

        if not task.title.strip():
            raise ValueError("Task title cannot be empty.")

        with closing(get_connection()) as connection:
            cursor = connection.execute(
                """
                UPDATE tasks
                SET
                    title = ?,
                    description = ?,
                    priority = ?,
                    due_date = ?,
                    completed = ?
                WHERE id = ?
                """,
                (
                    task.title.strip(),
                    task.description,
                    task.priority,
                    task.due_date,
                    int(task.completed),
                    task.task_id,
                ),
            )

            connection.commit()

            return cursor.rowcount > 0

    @staticmethod
    def set_completed(task_id: int, completed: bool) -> bool:
        """Change a task's completion status."""

        with closing(get_connection()) as connection:
            cursor = connection.execute(
                """
                UPDATE tasks
                SET completed = ?
                WHERE id = ?
                """,
                (int(completed), task_id),
            )

            connection.commit()

            return cursor.rowcount > 0

    @staticmethod
    def delete_task(task_id: int) -> bool:
        """Delete a task from the database."""

        with closing(get_connection()) as connection:
            cursor = connection.execute(
                "DELETE FROM tasks WHERE id = ?",
                (task_id,),
            )

            connection.commit()

            return cursor.rowcount > 0

    @staticmethod
    def _row_to_task(row) -> Task:
        """Convert a database row into a Task object."""

        return Task(
            task_id=row["id"],
            title=row["title"],
            description=row["description"],
            priority=row["priority"],
            due_date=row["due_date"],
            completed=bool(row["completed"]),
            created_at=row["created_at"],
        )
