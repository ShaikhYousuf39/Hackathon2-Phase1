# Task: T-002 - Create TaskStore class with storage structure
# Task: T-003 - Implement TaskStore.add_task()
# Task: T-004 - Implement TaskStore.get_task()
# Task: T-005 - Implement TaskStore.get_all_tasks()
# Task: T-006 - Implement TaskStore.update_task()
# Task: T-007 - Implement TaskStore.delete_task()
# Task: T-008 - Implement TaskStore.toggle_completion()

from task import Task


class TaskStore:
    """Manages in-memory storage of tasks."""

    def __init__(self):
        """Initialize task storage with empty dictionary and ID counter."""
        self._tasks: dict[int, Task] = {}
        self._next_id: int = 1

    def add_task(self, title: str, description: str = "") -> Task:
        """
        Add a new task to storage.

        Args:
            title: Task title (required)
            description: Task description (optional)

        Returns:
            The created Task object

        Raises:
            ValueError: If task validation fails
        """
        task = Task(self._next_id, title, description, completed=False)
        self._tasks[self._next_id] = task
        self._next_id += 1
        return task

    def get_task(self, task_id: int) -> Task | None:
        """
        Retrieve a task by ID.

        Args:
            task_id: The ID of the task to retrieve

        Returns:
            Task object if found, None otherwise
        """
        return self._tasks.get(task_id)

    def get_all_tasks(self) -> list[Task]:
        """
        Retrieve all tasks.

        Returns:
            List of all Task objects (empty list if no tasks)
        """
        return list(self._tasks.values())

    def update_task(self, task_id: int, title: str | None = None,
                    description: str | None = None) -> Task | None:
        """
        Update task fields.

        Args:
            task_id: The ID of the task to update
            title: New title (None to skip updating)
            description: New description (None to skip updating)

        Returns:
            Updated Task object if found, None otherwise

        Raises:
            ValueError: If validation fails for provided fields
        """
        task = self.get_task(task_id)
        if task is None:
            return None

        if title is not None:
            title_stripped = title.strip()
            if not title_stripped:
                raise ValueError("Title cannot be empty")
            if len(title_stripped) > 200:
                raise ValueError("Title too long (max 200 characters)")
            task.title = title_stripped

        if description is not None:
            if len(description) > 1000:
                raise ValueError("Description too long (max 1000 characters)")
            task.description = description

        return task

    def delete_task(self, task_id: int) -> bool:
        """
        Delete a task by ID.

        Args:
            task_id: The ID of the task to delete

        Returns:
            True if deleted, False if task not found
        """
        if task_id in self._tasks:
            del self._tasks[task_id]
            return True
        return False

    def toggle_completion(self, task_id: int) -> Task | None:
        """
        Toggle task completion status.

        Args:
            task_id: The ID of the task to toggle

        Returns:
            Updated Task object if found, None otherwise
        """
        task = self.get_task(task_id)
        if task is None:
            return None
        task.completed = not task.completed
        return task
