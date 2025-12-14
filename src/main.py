"""Main entry point for the Todo List application."""
from src.services.task_service import TaskService
from src.ui.display import display_menu
from src.ui.prompts import get_menu_choice
from src.ui.handlers import (
    handle_add_task,
    handle_view_tasks,
    handle_toggle_status,
    handle_update_task,
    handle_delete_task,
)


def main() -> None:
    """Run the Todo List application main loop."""
    # Initialize service layer
    service = TaskService()

    # Main application loop
    while True:
        display_menu()
        choice = get_menu_choice()

        if choice == "1":
            handle_add_task(service)
        elif choice == "2":
            handle_view_tasks(service)
        elif choice == "3":
            handle_toggle_status(service)
        elif choice == "4":
            handle_update_task(service)
        elif choice == "5":
            handle_delete_task(service)
        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please select 1-6.")


if __name__ == "__main__":
    main()
