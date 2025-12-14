"""TaskService for managing todo tasks."""
from src.models.task import Task


class TaskService:
    """Service layer for task business logic.

    Manages task storage, ID generation, and business rule validation.
    Uses in-memory dict[int, Task] for O(1) ID lookup.
    """

    def __init__(self) -> None:
        """Initialize the task service.

        Sets up:
        - _tasks: Empty dict for task storage (ID -> Task mapping)
        - _next_id: Auto-increment counter starting at 1
        """
        self._tasks: dict[int, Task] = {}
        self._next_id: int = 1

    def add_task(self, title: str, description: str = "") -> Task:
        """Create a new task with auto-generated ID.

        Args:
            title: Task title (must be non-empty after stripping whitespace)
            description: Optional task description (default: empty string)

        Returns:
            The newly created Task instance

        Raises:
            ValueError: If title is empty or only whitespace
        """
        # Validate title is non-empty after stripping whitespace
        stripped_title = title.strip()
        if not stripped_title:
            raise ValueError("Task title cannot be empty")

        # Create task with auto-incremented ID
        task = Task(
            id=self._next_id,
            title=stripped_title,
            description=description.strip(),
            completed=False
        )

        # Store task and increment counter
        self._tasks[self._next_id] = task
        self._next_id += 1

        return task

    def get_all_tasks(self) -> list[Task]:
        """Retrieve all tasks sorted by ID in ascending order.

        Returns:
            List of all Task instances, sorted by ID (oldest first)
            Returns empty list if no tasks exist
        """
        return sorted(self._tasks.values(), key=lambda t: t.id)

    def toggle_task_status(self, task_id: int) -> bool:
        """Toggle completion status of a task.

        Args:
            task_id: The ID of the task to toggle

        Returns:
            True if task was found and toggled, False if task not found
        """
        if task_id not in self._tasks:
            return False

        task = self._tasks[task_id]
        task.completed = not task.completed
        return True

    def update_task(self, task_id: int, title: str, description: str) -> bool:
        """Update a task's title and description.

        Args:
            task_id: The ID of the task to update
            title: New task title (must be non-empty after stripping)
            description: New task description

        Returns:
            True if task was found and updated, False if task not found

        Raises:
            ValueError: If title is empty or only whitespace
        """
        if task_id not in self._tasks:
            return False

        # Validate title is non-empty
        stripped_title = title.strip()
        if not stripped_title:
            raise ValueError("Task title cannot be empty")

        # Update task fields
        task = self._tasks[task_id]
        task.title = stripped_title
        task.description = description.strip()
        return True

    def delete_task(self, task_id: int) -> bool:
        """Delete a task by ID.

        Args:
            task_id: The ID of the task to delete

        Returns:
            True if task was found and deleted, False if task not found
        """
        if task_id not in self._tasks:
            return False

        del self._tasks[task_id]
        return True
