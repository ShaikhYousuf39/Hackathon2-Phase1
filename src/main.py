# Task: T-028 - Create main.py with main loop
# Task: T-029 - Add application startup and shutdown

from cli import CLI


def main() -> None:
    """Main application entry point."""
    cli = CLI()
    cli.display_welcome()

    while True:
        cli.display_menu()
        choice = cli.get_menu_choice()

        if choice == 1:
            cli.handle_add_task()
        elif choice == 2:
            cli.handle_view_tasks()
        elif choice == 3:
            cli.handle_update_task()
        elif choice == 4:
            cli.handle_delete_task()
        elif choice == 5:
            cli.handle_toggle_task()
        elif choice == 6:
            cli.display_goodbye()
            break

    exit(0)


if __name__ == "__main__":
    main()
