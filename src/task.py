# Task: T-001 - Create Task model class


class Task:
    """Represents a single task with id, title, description, and completion status."""

    def __init__(self, id: int, title: str, description: str = "", completed: bool = False):
        """
        Initialize a Task instance.

        Args:
            id: Unique task identifier (positive integer)
            title: Task title (required, 1-200 characters)
            description: Task description (optional, max 1000 characters)
            completed: Completion status (default: False)

        Raises:
            ValueError: If validation fails for any field
        """
        # Validate title
        title_stripped = title.strip()
        if not title_stripped:
            raise ValueError("Title cannot be empty")
        if len(title_stripped) > 200:
            raise ValueError("Title too long (max 200 characters)")

        # Validate description
        if len(description) > 1000:
            raise ValueError("Description too long (max 1000 characters)")

        # Validate id
        if id <= 0:
            raise ValueError("ID must be a positive integer")

        # Validate completed
        if not isinstance(completed, bool):
            raise ValueError("Completed must be a boolean")

        self.id = id
        self.title = title_stripped
        self.description = description
        self.completed = completed

    def to_dict(self) -> dict:
        """
        Convert task to dictionary representation.

        Returns:
            Dictionary with id, title, description, and completed fields
        """
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "completed": self.completed
        }

    def __str__(self) -> str:
        """
        Return string representation of task.

        Returns:
            Human-readable string describing the task
        """
        status = "Complete" if self.completed else "Incomplete"
        return f"Task #{self.id}: {self.title} [{status}]"
