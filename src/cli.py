# Task: T-015 - Create CLI class structure
# Task: T-016 - Implement CLI.display_welcome()
# Task: T-017 - Implement CLI.display_menu()
# Task: T-018 - Implement CLI.get_menu_choice()
# Task: T-019 - Implement CLI.display_tasks()
# Task: T-020 - Implement CLI.display_error() and display_success()
# Task: T-021 - Implement CLI.get_input() and get_int_input()
# Task: T-022 - Implement CLI.handle_add_task()
# Task: T-023 - Implement CLI.handle_view_tasks()
# Task: T-024 - Implement CLI.handle_update_task()
# Task: T-025 - Implement CLI.handle_delete_task()
# Task: T-026 - Implement CLI.handle_toggle_task()
# Task: T-027 - Implement CLI.display_goodbye()

from task_manager import TaskManager
from task import Task


class CLI:
    """Console user interface for Todo application."""

    def __init__(self):
        """Initialize CLI with new TaskManager instance."""
        self._manager = TaskManager()

    def display_welcome(self) -> None:
        """Display welcome message."""
        print("================================")
        print("   Welcome to Todo Application")
        print("================================")

    def display_menu(self) -> None:
        """Display main menu."""
        print("\n=== Todo Application ===")
        print("1. Add Task")
        print("2. View All Tasks")
        print("3. Update Task")
        print("4. Delete Task")
        print("5. Toggle Task Completion")
        print("6. Exit")

    def get_menu_choice(self) -> int:
        """
        Get and validate menu choice from user.

        Returns:
            Valid menu choice (1-6)
        """
        while True:
            choice_str = input("Enter choice (1-6): ").strip()
            try:
                choice = int(choice_str)
                if 1 <= choice <= 6:
                    return choice
                else:
                    print("Invalid choice. Please enter a number between 1 and 6.")
            except ValueError:
                print("Invalid choice. Please enter a number between 1 and 6.")

    def display_tasks(self, tasks: list[Task]) -> None:
        """
        Display formatted task list.

        Args:
            tasks: List of tasks to display
        """
        if not tasks:
            print("No tasks found.")
            return

        print("\n=== All Tasks ===")
        for task in tasks:
            status = "✓" if task.completed else "✗"
            print(f"[{task.id}] {status} {task.title}")

    def display_error(self, message: str) -> None:
        """
        Display error message.

        Args:
            message: Error message to display
        """
        print(f"❌ Error: {message}")

    def display_success(self, message: str) -> None:
        """
        Display success message.

        Args:
            message: Success message to display
        """
        print(f"✅ {message}")

    def get_input(self, prompt: str) -> str:
        """
        Get user input with prompt.

        Args:
            prompt: Prompt to display

        Returns:
            Stripped user input
        """
        return input(prompt).strip()

    def get_int_input(self, prompt: str) -> int | None:
        """
        Get integer input from user.

        Args:
            prompt: Prompt to display

        Returns:
            Integer value or None if invalid
        """
        user_input = self.get_input(prompt)
        try:
            return int(user_input)
        except ValueError:
            self.display_error("Invalid input. Please enter a number.")
            return None

    def handle_add_task(self) -> None:
        """Handle add task workflow."""
        print("\n--- Add Task ---")
        title = self.get_input("Enter task title: ")
        description = self.get_input("Enter task description (optional): ")

        success, message, task = self._manager.create_task(title, description)
        if success:
            self.display_success(message)
        else:
            self.display_error(message)

    def handle_view_tasks(self) -> None:
        """Handle view all tasks workflow."""
        tasks = self._manager.list_tasks()
        self.display_tasks(tasks)

    def handle_update_task(self) -> None:
        """Handle update task workflow."""
        print("\n--- Update Task ---")
        task_id = self.get_int_input("Enter task ID: ")
        if task_id is None:
            return

        new_title = self.get_input("Enter new title (press Enter to skip): ")
        new_description = self.get_input("Enter new description (press Enter to skip): ")

        title_to_update = new_title if new_title else None
        desc_to_update = new_description if new_description else None

        if title_to_update is None and desc_to_update is None:
            self.display_error("No changes provided")
            return

        success, message = self._manager.update_task(task_id, title_to_update, desc_to_update)
        if success:
            self.display_success(message)
        else:
            self.display_error(message)

    def handle_delete_task(self) -> None:
        """Handle delete task workflow."""
        print("\n--- Delete Task ---")
        task_id = self.get_int_input("Enter task ID to delete: ")
        if task_id is None:
            return

        success, message = self._manager.remove_task(task_id)
        if success:
            self.display_success(message)
        else:
            self.display_error(message)

    def handle_toggle_task(self) -> None:
        """Handle toggle task completion workflow."""
        print("\n--- Toggle Task Completion ---")
        task_id = self.get_int_input("Enter task ID: ")
        if task_id is None:
            return

        success, message = self._manager.toggle_task(task_id)
        if success:
            self.display_success(message)
        else:
            self.display_error(message)

    def display_goodbye(self) -> None:
        """Display goodbye message."""
        print("\n================================")
        print("Thank you for using Todo App!")
        print("All data will be lost on exit.")
        print("Goodbye!")
        print("================================")
