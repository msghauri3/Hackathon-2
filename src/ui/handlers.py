"""Handler functions for menu actions."""
from src.services.task_service import TaskService
from src.ui.prompts import get_task_title, get_task_description, get_task_id
from src.ui.display import display_success, display_error, display_task_list


def handle_add_task(service: TaskService) -> None:
    """Handle the Add Task menu option.

    Prompts user for title and description, validates input,
    and creates a new task via the service layer.

    Args:
        service: The TaskService instance to use for task creation
    """
    # Get user input
    title = get_task_title()
    description = get_task_description()

    # Attempt to create task
    try:
        task = service.add_task(title, description)
        display_success(f"Task added successfully! (ID: {task.id})")
    except ValueError as e:
        display_error(f"Error: {e}")


def handle_view_tasks(service: TaskService) -> None:
    """Handle the View Task List menu option.

    Retrieves all tasks from service and displays them in a formatted table.

    Args:
        service: The TaskService instance to use for task retrieval
    """
    tasks = service.get_all_tasks()
    display_task_list(tasks)


def handle_toggle_status(service: TaskService) -> None:
    """Handle the Mark Task as Complete/Incomplete menu option.

    Prompts user for task ID, validates input, and toggles task status.

    Args:
        service: The TaskService instance to use for status toggling
    """
    # Get user input
    task_id_str = get_task_id()

    # Validate input is an integer
    try:
        task_id = int(task_id_str)
    except ValueError:
        display_error("Error: Task ID must be a number")
        return

    # Attempt to toggle status
    success = service.toggle_task_status(task_id)
    if success:
        display_success(f"Task {task_id} status toggled successfully!")
    else:
        display_error(f"Error: Task with ID {task_id} not found")


def handle_update_task(service: TaskService) -> None:
    """Handle the Update Task menu option.

    Prompts user for task ID, new title, and description, then updates the task.

    Args:
        service: The TaskService instance to use for task updating
    """
    # Get task ID
    task_id_str = get_task_id()

    # Validate ID is an integer
    try:
        task_id = int(task_id_str)
    except ValueError:
        display_error("Error: Task ID must be a number")
        return

    # Get new title and description
    title = get_task_title()
    description = get_task_description()

    # Attempt to update task
    try:
        success = service.update_task(task_id, title, description)
        if success:
            display_success(f"Task {task_id} updated successfully!")
        else:
            display_error(f"Error: Task with ID {task_id} not found")
    except ValueError as e:
        display_error(f"Error: {e}")


def handle_delete_task(service: TaskService) -> None:
    """Handle the Delete Task menu option.

    Prompts user for task ID, validates input, and deletes the task.

    Args:
        service: The TaskService instance to use for task deletion
    """
    # Get task ID
    task_id_str = get_task_id()

    # Validate ID is an integer
    try:
        task_id = int(task_id_str)
    except ValueError:
        display_error("Error: Task ID must be a number")
        return

    # Attempt to delete task
    success = service.delete_task(task_id)
    if success:
        display_success(f"Task {task_id} deleted successfully!")
    else:
        display_error(f"Error: Task with ID {task_id} not found")
