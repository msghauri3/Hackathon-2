"""User input prompt functions."""


def get_task_title() -> str:
    """Prompt user for task title.

    Returns:
        The task title entered by the user (may be empty string)
    """
    return input("Enter task title: ")


def get_task_description() -> str:
    """Prompt user for optional task description.

    Returns:
        The task description entered by the user (may be empty string)
    """
    return input("Enter task description (optional): ")


def get_menu_choice() -> str:
    """Prompt user for menu choice.

    Returns:
        The menu choice entered by the user as a string
    """
    return input("Enter your choice (1-6): ")


def get_task_id() -> str:
    """Prompt user for task ID.

    Returns:
        The task ID entered by the user as a string
    """
    return input("Enter task ID: ")
