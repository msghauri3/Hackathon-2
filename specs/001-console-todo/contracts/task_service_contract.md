# Service Contract: TaskService

**Feature**: 001-console-todo
**Created**: 2025-12-15
**Status**: Approved

## Overview

Defines the interface between the UI layer and business logic layer. TaskService manages the in-memory task collection and enforces business rules.

## TaskService Class

### Responsibility
- Manage in-memory task collection
- Generate unique task IDs
- Enforce validation rules (non-empty titles)
- Provide CRUD operations (Create, Read, Update, Delete)
- Provide status toggle operation

### State
```python
_tasks: dict[int, Task]  # Private: task_id → Task object
_next_id: int            # Private: next available ID (starts at 1)
```

### Methods

#### add_task

```python
def add_task(self, title: str, description: str = "") -> Task:
    """
    Create a new task with auto-generated ID.

    Args:
        title: Task title (required, will be stripped)
        description: Task description (optional, will be stripped, default: "")

    Returns:
        Task: The newly created task with assigned ID

    Raises:
        ValueError: If title is empty after stripping whitespace

    Side Effects:
        - Increments _next_id
        - Adds task to _tasks collection

    Example:
        >>> service = TaskService()
        >>> task = service.add_task("Buy milk", "From the store")
        >>> task.id
        1
        >>> task.title
        "Buy milk"
    """
```

#### get_all_tasks

```python
def get_all_tasks(self) -> list[Task]:
    """
    Retrieve all tasks sorted by ID (ascending order).

    Returns:
        list[Task]: All tasks in ID order, empty list if no tasks exist

    Example:
        >>> service.add_task("Task 1")
        >>> service.add_task("Task 2")
        >>> tasks = service.get_all_tasks()
        >>> len(tasks)
        2
        >>> tasks[0].id < tasks[1].id
        True
    """
```

#### get_task_by_id

```python
def get_task_by_id(self, task_id: int) -> Task | None:
    """
    Retrieve a specific task by its ID.

    Args:
        task_id: The ID of the task to retrieve

    Returns:
        Task | None: The task if found, None if ID does not exist

    Example:
        >>> task = service.add_task("Test")
        >>> found = service.get_task_by_id(task.id)
        >>> found == task
        True
        >>> service.get_task_by_id(999)
        None
    """
```

#### update_task

```python
def update_task(
    self,
    task_id: int,
    title: str | None = None,
    description: str | None = None
) -> bool:
    """
    Update task title and/or description. Preserves unchanged fields.

    Args:
        task_id: ID of the task to update
        title: New title (None = keep existing), will be stripped
        description: New description (None = keep existing), will be stripped

    Returns:
        bool: True if task was found and updated, False if task_id not found

    Raises:
        ValueError: If provided title is empty after stripping

    Side Effects:
        - Modifies task in _tasks collection if found
        - Preserves completed status

    Example:
        >>> task = service.add_task("Old title", "Old desc")
        >>> service.update_task(task.id, title="New title")
        True
        >>> service.get_task_by_id(task.id).title
        "New title"
        >>> service.get_task_by_id(task.id).description
        "Old desc"  # Unchanged
    """
```

#### delete_task

```python
def delete_task(self, task_id: int) -> bool:
    """
    Delete a task by ID. ID is not reused.

    Args:
        task_id: ID of the task to delete

    Returns:
        bool: True if task was found and deleted, False if task_id not found

    Side Effects:
        - Removes task from _tasks collection if found
        - ID remains unavailable (never reused)

    Example:
        >>> task = service.add_task("To delete")
        >>> service.delete_task(task.id)
        True
        >>> service.get_task_by_id(task.id)
        None
        >>> service.delete_task(999)
        False
    """
```

#### toggle_task_status

```python
def toggle_task_status(self, task_id: int) -> bool:
    """
    Toggle task completion status (True ↔ False).

    Args:
        task_id: ID of the task to toggle

    Returns:
        bool: True if task was found and toggled, False if task_id not found

    Side Effects:
        - Flips completed field: False → True or True → False

    Example:
        >>> task = service.add_task("Test")
        >>> task.completed
        False
        >>> service.toggle_task_status(task.id)
        True
        >>> service.get_task_by_id(task.id).completed
        True
        >>> service.toggle_task_status(task.id)
        True
        >>> service.get_task_by_id(task.id).completed
        False
    """
```

### Error Handling

**ValueError** raised when:
- `add_task()` called with empty title (after strip)
- `update_task()` called with empty new title (after strip)

**Returns False** when:
- `get_task_by_id()` with non-existent ID → returns None
- `update_task()` with non-existent ID → returns False
- `delete_task()` with non-existent ID → returns False
- `toggle_task_status()` with non-existent ID → returns False

UI layer MUST handle False returns by displaying "Task #[ID] not found" errors.

### Thread Safety

**Not Required**: Phase I is single-threaded console application. No concurrent access.

**Future Phases**: If multi-threading added, consider adding locks around _tasks and _next_id.
