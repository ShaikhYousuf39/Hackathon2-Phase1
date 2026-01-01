# Task: T-009 - Create TaskManager class structure
# Task: T-010 - Implement TaskManager.create_task()
# Task: T-011 - Implement TaskManager.list_tasks()
# Task: T-012 - Implement TaskManager.update_task()
# Task: T-013 - Implement TaskManager.remove_task()
# Task: T-014 - Implement TaskManager.toggle_task()

from task_store import TaskStore
from task import Task

MAX_TITLE_LENGTH = 200
MAX_DESCRIPTION_LENGTH = 1000


class TaskManager:
    """Orchestrates business logic and validation for task operations."""

    def __init__(self):
        """Initialize TaskManager with new TaskStore instance."""
        self._store = TaskStore()

    def create_task(self, title: str, description: str = "") -> tuple[bool, str, Task | None]:
        """
        Create a new task with validation.

        Args:
            title: Task title
            description: Task description (optional)

        Returns:
            Tuple of (success, message, task)
        """
        title = title.strip()
        description = description.strip()

        if not title:
            return (False, "Title cannot be empty", None)

        if len(title) > MAX_TITLE_LENGTH:
            return (False, "Title too long (max 200 characters)", None)

        if len(description) > MAX_DESCRIPTION_LENGTH:
            return (False, "Description too long (max 1000 characters)", None)

        try:
            task = self._store.add_task(title, description)
            return (True, f"Task #{task.id} created: {task.title}", task)
        except ValueError as e:
            return (False, str(e), None)

    def list_tasks(self) -> list[Task]:
        """
        Retrieve all tasks.

        Returns:
            List of all tasks
        """
        return self._store.get_all_tasks()

    def update_task(self, task_id: int, title: str | None = None,
                    description: str | None = None) -> tuple[bool, str]:
        """
        Update a task with validation.

        Args:
            task_id: ID of task to update
            title: New title (None to skip)
            description: New description (None to skip)

        Returns:
            Tuple of (success, message)
        """
        task = self._store.get_task(task_id)
        if task is None:
            return (False, f"Task not found with ID: {task_id}")

        if title is not None:
            title = title.strip()
            if not title:
                return (False, "Title cannot be empty")
            if len(title) > MAX_TITLE_LENGTH:
                return (False, "Title too long (max 200 characters)")

        if description is not None:
            description = description.strip()
            if len(description) > MAX_DESCRIPTION_LENGTH:
                return (False, "Description too long (max 1000 characters)")

        try:
            self._store.update_task(task_id, title, description)
            return (True, f"Task #{task_id} updated successfully")
        except ValueError as e:
            return (False, str(e))

    def remove_task(self, task_id: int) -> tuple[bool, str]:
        """
        Delete a task.

        Args:
            task_id: ID of task to delete

        Returns:
            Tuple of (success, message)
        """
        task = self._store.get_task(task_id)
        if task is None:
            return (False, f"Task not found with ID: {task_id}")

        success = self._store.delete_task(task_id)
        if success:
            return (True, f"Task #{task_id} deleted successfully")
        return (False, f"Task not found with ID: {task_id}")

    def toggle_task(self, task_id: int) -> tuple[bool, str]:
        """
        Toggle task completion status.

        Args:
            task_id: ID of task to toggle

        Returns:
            Tuple of (success, message)
        """
        task = self._store.toggle_completion(task_id)
        if task is None:
            return (False, f"Task not found with ID: {task_id}")

        status = "complete" if task.completed else "incomplete"
        return (True, f"Task #{task_id} marked as {status}")
