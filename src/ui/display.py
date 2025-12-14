"""Display functions for console output."""


def display_menu() -> None:
    """Display the main menu with numbered options.

    Shows 6 menu choices:
    1. Add Task
    2. View Task List
    3. Mark Task as Complete/Incomplete
    4. Update Task
    5. Delete Task
    6. Exit
    """
    print("\n=== Todo List Menu ===")
    print("1. Add Task")
    print("2. View Task List")
    print("3. Mark Task as Complete/Incomplete")
    print("4. Update Task")
    print("5. Delete Task")
    print("6. Exit")
    print()


def display_success(message: str) -> None:
    """Display a success message with ANSI green color.

    Args:
        message: The success message to display
    """
    # ANSI green color code: \033[92m, reset: \033[0m
    print(f"\033[92m{message}\033[0m")


def display_error(message: str) -> None:
    """Display an error message with ANSI red color.

    Args:
        message: The error message to display
    """
    # ANSI red color code: \033[91m, reset: \033[0m
    print(f"\033[91m{message}\033[0m")


def display_task_list(tasks: list) -> None:
    """Display all tasks in a formatted table.

    Args:
        tasks: List of Task instances to display (sorted by ID)

    Displays:
        - Empty list message if no tasks exist
        - Table with columns: ID, Status, Title, Description
        - Status shown as [X] for completed, [ ] for pending
    """
    from src.models.task import Task

    if not tasks:
        print("\nNo tasks found.")
        return

    print("\n=== Task List ===")
    print(f"{'ID':<5} {'Status':<10} {'Title':<30} {'Description'}")
    print("-" * 80)

    for task in tasks:
        status = "[X]" if task.completed else "[ ]"
        # Truncate long titles/descriptions for display
        title = task.title[:30]
        description = task.description[:40] if task.description else ""
        print(f"{task.id:<5} {status:<10} {title:<30} {description}")

    print()
