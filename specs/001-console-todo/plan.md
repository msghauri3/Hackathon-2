# Implementation Plan: Console Todo Application (Phase I)

**Branch**: `001-console-todo` | **Date**: 2025-12-15 | **Spec**: [spec.md](./spec.md)
**Input**: Feature specification from `/specs/001-console-todo/spec.md`

**Note**: This template is filled in by the `/sp.plan` command. See `.specify/templates/commands/plan.md` for the execution workflow.

## Summary

Build a single-user, in-memory Python console application for managing todo tasks. The application provides five core features (Add, View, Toggle Status, Update, Delete) through a numbered menu interface with robust input validation and error handling. All data exists only in memory during runtime and is discarded on program exit. This implementation validates Spec-Driven Development practices using Spec-Kit Plus workflow with AI-generated code via Claude Code.

## Technical Context

**Language/Version**: Python 3.13+
**Primary Dependencies**: Python standard library only (no external packages)
**Storage**: In-memory collections (dict for fast ID lookup, no persistence)
**Testing**: Manual console testing (automated tests not included in Phase I)
**Target Platform**: Cross-platform console/terminal (Linux, macOS, Windows)
**Project Type**: Single project (console application)
**Performance Goals**: Instant response (<100ms for all operations with <100 tasks)
**Constraints**: No files, databases, networking, or external dependencies; all data volatile
**Scale/Scope**: Single user, <100 tasks expected, 5 core features, ~300-500 LOC estimated

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

### Phase I Scope & Intent ✅ PASS
- ✅ Single-user, in-memory, Python console application
- ✅ No databases, web frameworks, networking, or authentication
- ✅ Data exists only during runtime (discarded on exit)

### Spec-Driven Development Discipline ✅ PASS
- ✅ Following Spec → Plan → Tasks → Implement workflow
- ✅ Code will be AI-generated (no manual editing)
- ✅ Specification is source of truth

### Feature Constraints ✅ PASS
- ✅ Exactly 5 mandatory features: Add Task, View Tasks, Toggle Status, Update Task, Delete Task
- ✅ No prohibited features (filtering, sorting, search, tags, priorities, persistence, web, AI)

### Console UX Principles ✅ PASS
- ✅ Text-based stdin/stdout interaction
- ✅ Numbered menu with clear prompts
- ✅ Success/error messages for all actions
- ✅ Task display includes: ID, Title, Status ([✓] / [ ])
- ✅ Input validation prevents crashes

### Data & Domain Modeling ✅ PASS
- ✅ Task entity with: id (int), title (str), description (str), completed (bool)
- ✅ Using Python dataclass for Task model
- ✅ In-memory storage (dict for O(1) ID lookup)
- ✅ No persistence, serialization, or database

### Code Quality & Architecture ✅ PASS
- ✅ Separation of concerns: Domain (models) / Service (logic) / UI (console)
- ✅ Small, readable functions (single responsibility)
- ✅ Clear naming conventions
- ✅ Organized under `/src`: models/, services/, ui/, main.py
- ✅ No over-engineering (appropriate for Phase I scope)

### Error Handling & Validation ✅ PASS
- ✅ Validate menu selections (invalid → error + re-prompt)
- ✅ Validate task IDs (non-existent → error + return to menu)
- ✅ Validate titles (empty → error + re-prompt)
- ✅ Handle non-numeric input gracefully
- ✅ Edge cases handled (empty list, invalid operations)

### Python & Tooling Standards ✅ PASS
- ✅ Python 3.13+ (modern syntax: dataclasses, type hints, match/case)
- ✅ Standard library only
- ✅ Entry point: `python -m src.main`
- ✅ UV-compatible layout (pyproject.toml optional for Phase I)
- ✅ PEP 8 compliance expected

### Documentation & Deliverables ✅ PASS
- ✅ README with purpose, run instructions, example usage
- ✅ Spec history maintained in specs/ folder
- ✅ CLAUDE.md exists with agent instructions

### Forward Compatibility ✅ PASS
- ✅ No premature abstractions (no DB interfaces, API contracts for Phase I)
- ✅ No placeholder code for future phases
- ✅ Separation of concerns enables future extensibility (e.g., swap UI for API)

### Evaluation Mindset ✅ PASS
- ✅ Focus on spec clarity and workflow correctness
- ✅ Generated code quality measured against spec
- ✅ Clean console UX prioritized

**Constitution Check Result**: ✅ **ALL GATES PASSED** - No violations, no complexity justifications needed.

## Project Structure

### Documentation (this feature)

```text
specs/001-console-todo/
├── spec.md              # Feature specification (completed)
├── plan.md              # This file (/sp.plan command output)
├── data-model.md        # Phase 1 output (see below)
├── quickstart.md        # Phase 1 output (see below)
├── checklists/
│   └── requirements.md  # Quality checklist (completed)
└── tasks.md             # Phase 2 output (/sp.tasks command - NOT created by /sp.plan)
```

### Source Code (repository root)

```text
src/
├── models/
│   ├── __init__.py
│   └── task.py          # Task dataclass (id, title, description, completed)
├── services/
│   ├── __init__.py
│   └── task_service.py  # TaskService class (add, get_all, get_by_id, update, delete, toggle_status)
├── ui/
│   ├── __init__.py
│   ├── menu.py          # Display menu, get menu choice
│   ├── prompts.py       # Get input from user (title, description, task ID)
│   └── display.py       # Display tasks, success/error messages
└── main.py              # Application entry point (main loop)
```

**Structure Decision**: Single project structure (Option 1) selected. Console application does not require web or mobile-specific layouts. All source code organized under `/src` with clear separation:
- **models/**: Domain entities (Task)
- **services/**: Business logic (TaskService manages in-memory task collection)
- **ui/**: Console interaction (menu display, input prompts, output formatting)
- **main.py**: Entry point orchestrating the application loop

No tests/ directory in Phase I (manual testing only per constitution).

## Complexity Tracking

> **Fill ONLY if Constitution Check has violations that must be justified**

**Status**: N/A - No constitutional violations, no complexity justifications needed.

---

## Phase 0: Research (SKIPPED)

**Status**: ✅ **SKIPPED** - No research needed

**Rationale**: All technical decisions are clear from constitution and user input:
- Language/version: Python 3.13+ (specified)
- Dependencies: Standard library only (specified)
- Storage: In-memory dict (straightforward for Phase I)
- Architecture: Layered console app (standard pattern)
- No external integrations, frameworks, or unfamiliar technologies

All NEEDS CLARIFICATION items from Technical Context have been resolved directly in the context section above.

---

## Phase 1: Design & Contracts

### Data Model

**File**: `data-model.md` (to be created below)

**Task Entity**:
```
Task
├── id: int (unique, auto-incremented, immutable)
├── title: str (required, non-empty, max 200 chars for display)
├── description: str (optional, empty string allowed, max 500 chars for display)
└── completed: bool (default False)
```

**Storage**:
- Primary collection: `dict[int, Task]` (task_id → Task object)
- ID generator: `int` counter starting at 1, incremented on each add

**Validation Rules**:
- Title: MUST be non-empty string (strip whitespace before check)
- Description: MAY be empty string (strip whitespace for consistency)
- ID: MUST be unique (auto-generated, never reused even after deletion)
- Completed: MUST be boolean (default False on creation)

**State Transitions**:
- Task created → `completed = False`
- Task toggled → `completed = not completed`
- Task updated → `completed` preserved unless explicitly toggled
- Task deleted → removed from collection (ID not reused)

**Invariants**:
- Every task in collection MUST have unique ID
- ID sequence MUST be monotonically increasing
- Title MUST NEVER be empty string after validation
- Description MAY be empty string (represents "no description")

### API Contracts

**Note**: Phase I is a console application with no external API. "Contracts" here refer to the internal interface between UI layer and Service layer.

**File**: `contracts/task_service_contract.md` (to be created below)

**TaskService Interface**:

```python
class TaskService:
    def add_task(title: str, description: str = "") -> Task:
        """
        Create a new task with auto-generated ID.

        Args:
            title: Non-empty task title (required)
            description: Optional task description (default: "")

        Returns:
            Task: The newly created task

        Raises:
            ValueError: If title is empty after stripping whitespace
        """

    def get_all_tasks() -> list[Task]:
        """
        Retrieve all tasks sorted by ID (ascending).

        Returns:
            list[Task]: All tasks, empty list if none exist
        """

    def get_task_by_id(task_id: int) -> Task | None:
        """
        Retrieve a specific task by ID.

        Args:
            task_id: The task ID to look up

        Returns:
            Task | None: The task if found, None otherwise
        """

    def update_task(task_id: int, title: str | None = None, description: str | None = None) -> bool:
        """
        Update task title and/or description.

        Args:
            task_id: ID of task to update
            title: New title (None = keep existing)
            description: New description (None = keep existing)

        Returns:
            bool: True if updated, False if task not found

        Raises:
            ValueError: If new title is empty after stripping
        """

    def delete_task(task_id: int) -> bool:
        """
        Delete a task by ID.

        Args:
            task_id: ID of task to delete

        Returns:
            bool: True if deleted, False if task not found
        """

    def toggle_task_status(task_id: int) -> bool:
        """
        Toggle task completion status (True <-> False).

        Args:
            task_id: ID of task to toggle

        Returns:
            bool: True if toggled, False if task not found
        """
```

**UI Layer Contracts** (prompts.py):

```python
def get_menu_choice() -> str:
    """Display menu and get user choice (1-6)."""

def get_task_title(prompt: str = "Enter task title: ") -> str:
    """Get non-empty task title from user (loops until valid)."""

def get_task_description(prompt: str = "Enter task description (optional): ") -> str:
    """Get task description from user (empty allowed)."""

def get_task_id(prompt: str = "Enter task ID: ") -> int | None:
    """Get numeric task ID from user (returns None if invalid input)."""
```

**UI Layer Contracts** (display.py):

```python
def display_tasks(tasks: list[Task]) -> None:
    """Display all tasks with ID, status, and title."""

def display_success(message: str) -> None:
    """Display success message in green."""

def display_error(message: str) -> None:
    """Display error message in red (if terminal supports color, else plain)."""

def display_menu() -> None:
    """Display numbered menu options."""
```

### Quickstart Guide

**File**: `quickstart.md` (to be created below)

**Purpose**: Step-by-step guide for developers to understand and run the console todo app.

**Contents**:
1. Prerequisites (Python 3.13+)
2. Installation (no dependencies needed)
3. Running the application (`python -m src.main`)
4. Example usage walkthrough (all 5 features)
5. Code organization overview (models, services, ui, main)
6. Adding new features (extension points for future phases)

---

## Phase 1 Artifacts

Let me create the detailed artifacts now:

### 1. Data Model Document

Creating `data-model.md`:

```markdown
# Data Model: Console Todo Application

**Feature**: 001-console-todo
**Created**: 2025-12-15
**Status**: Approved

## Overview

This document defines the domain model for the Phase I console todo application. The model is intentionally minimal, focusing on core task management without persistence complexity.

## Entities

### Task

Represents a single todo item that a user wants to track.

**Attributes**:

| Attribute   | Type  | Required | Default | Validation | Description |
|-------------|-------|----------|---------|------------|-------------|
| id          | int   | Yes      | Auto    | Unique, > 0 | Auto-incremented identifier, immutable after creation |
| title       | str   | Yes      | N/A     | Non-empty (after strip) | Task description, max 200 chars for display |
| description | str   | No       | ""      | Any string (after strip) | Optional details, max 500 chars for display |
| completed   | bool  | Yes      | False   | True or False | Completion status, toggleable |

**Implementation**:
```python
from dataclasses import dataclass

@dataclass
class Task:
    id: int
    title: str
    description: str = ""
    completed: bool = False
```

**Business Rules**:
1. **ID Uniqueness**: Each task MUST have a unique ID. IDs are never reused, even after deletion.
2. **ID Immutability**: Task ID cannot change after creation (immutable).
3. **Title Required**: Title MUST be non-empty after stripping whitespace.
4. **Description Optional**: Description MAY be empty string (represents "no description provided").
5. **Completion Default**: New tasks default to `completed = False` (pending state).

**State Transitions**:
```
[Created] → completed = False
[Toggle] → completed = !completed
[Update title/description] → completed unchanged
[Delete] → removed from system
```

**Validation**:
- Before creating or updating task:
  - Strip whitespace from title and description
  - Verify title is not empty after strip
  - If title empty → raise ValueError with message "Title cannot be empty"

## Storage Strategy

**Primary Collection**: `dict[int, Task]`
- Key: task_id (int)
- Value: Task object
- Rationale: O(1) lookup by ID, efficient for small-medium collections (<1000 tasks)

**ID Management**:
- Counter: `_next_id: int` starting at 1
- Increment after each task creation
- Never decrement (deleted IDs not reused)

**Memory Footprint** (estimated):
- Task object: ~200 bytes (4 fields + Python object overhead)
- 100 tasks: ~20 KB
- 1000 tasks: ~200 KB (well within memory constraints)

**Lifetime**: All data discarded on program exit (no persistence in Phase I).

## Relationships

**Phase I**: No relationships (single entity model)

**Future Phases** (not implemented in Phase I):
- Task → Category (many-to-one)
- Task → Tags (many-to-many)
- Task → User (many-to-one for multi-user support)

## Invariants

System-wide guarantees that MUST always hold:

1. **Unique IDs**: No two tasks in the collection have the same ID
2. **Positive IDs**: All task IDs are >= 1
3. **Monotonic IDs**: New task IDs are always greater than previous max ID
4. **Non-empty Titles**: All tasks in collection have non-empty titles
5. **Type Safety**: All attributes match declared types (enforced by dataclass)

## Examples

**Valid Task**:
```python
Task(id=1, title="Buy groceries", description="Milk and bread", completed=False)
```

**Valid Task (minimal)**:
```python
Task(id=2, title="Call dentist", description="", completed=False)
```

**Invalid Task** (would raise ValueError):
```python
# Title is empty after strip
Task(id=3, title="   ", description="test", completed=False)  # ❌ ValueError
```
```

### 2. Service Contract Document

Creating `contracts/task_service_contract.md`:

```markdown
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
```

### 3. Quickstart Document

Creating `quickstart.md`:

```markdown
# Quickstart Guide: Console Todo Application (Phase I)

**Feature**: 001-console-todo
**Last Updated**: 2025-12-15

## Prerequisites

- **Python**: Version 3.13 or higher
- **Terminal**: Any terminal/console (bash, zsh, PowerShell, cmd)
- **Operating System**: Linux, macOS, or Windows

**Check Python version**:
```bash
python --version  # Should show 3.13 or higher
```

If Python 3.13 not available, use `python3`:
```bash
python3 --version
```

## Installation

**No installation needed!** This application uses only Python's standard library.

1. Clone or navigate to the repository:
   ```bash
   cd /path/to/Hackathon-2
   ```

2. Verify project structure:
   ```bash
   ls -la src/
   # Should see: models/, services/, ui/, main.py
   ```

## Running the Application

From the repository root:

```bash
python -m src.main
```

Or using python3:
```bash
python3 -m src.main
```

**Expected output**:
```
=== Todo Application ===

1. Add Task
2. View Tasks
3. Toggle Task Status
4. Update Task
5. Delete Task
6. Exit

Enter your choice (1-6):
```

## Example Usage Walkthrough

### 1. Add a Task

```
Enter your choice (1-6): 1

Enter task title: Buy groceries
Enter task description (optional): Milk, bread, and eggs

✓ Task #1 created successfully: Buy groceries

[Returns to main menu]
```

### 2. View Tasks

```
Enter your choice (1-6): 2

=== Your Tasks ===
[ ] 1. Buy groceries
    Description: Milk, bread, and eggs

No more tasks.

[Returns to main menu]
```

### 3. Add Another Task

```
Enter your choice (1-6): 1

Enter task title: Call dentist
Enter task description (optional):

✓ Task #2 created successfully: Call dentist

[Returns to main menu]
```

### 4. Toggle Task Status (Mark Complete)

```
Enter your choice (1-6): 3

Enter task ID: 1

✓ Task #1 marked as completed

[Returns to main menu]
```

### 5. View Tasks Again

```
Enter your choice (1-6): 2

=== Your Tasks ===
[✓] 1. Buy groceries
    Description: Milk, bread, and eggs
[ ] 2. Call dentist

[Returns to main menu]
```

### 6. Update a Task

```
Enter your choice (1-6): 4

Enter task ID: 2

Current title: Call dentist
New title (press Enter to keep current): Call dentist about appointment

Current description:
New description (press Enter to keep current): Schedule cleaning for next month

✓ Task #2 updated successfully

[Returns to main menu]
```

### 7. Delete a Task

```
Enter your choice (1-6): 5

Enter task ID: 1

✓ Task #1 deleted successfully

[Returns to main menu]
```

### 8. Exit

```
Enter your choice (1-6): 6

Exiting application. Note: All tasks will be lost (in-memory storage only).
Goodbye!
```

## Code Organization

```
src/
├── models/
│   └── task.py          # Task dataclass (domain model)
├── services/
│   └── task_service.py  # TaskService (business logic)
├── ui/
│   ├── menu.py          # Menu display and choice handling
│   ├── prompts.py       # User input functions
│   └── display.py       # Output formatting (tasks, messages)
└── main.py              # Application entry point (main loop)
```

**Key Modules**:

- **models/task.py**: Defines the `Task` dataclass with id, title, description, completed
- **services/task_service.py**: Manages in-memory task collection, provides CRUD + toggle operations
- **ui/menu.py**: Displays numbered menu, gets user choice (1-6)
- **ui/prompts.py**: Gets input from user (title, description, task ID)
- **ui/display.py**: Displays tasks with formatting, shows success/error messages
- **main.py**: Orchestrates the application loop (menu → action → menu)

## Error Handling Examples

### Invalid Menu Choice

```
Enter your choice (1-6): 99

✗ Invalid choice. Please select a valid option (1-6).

[Re-displays menu]
```

### Empty Task Title

```
Enter task title:

✗ Title cannot be empty. Please try again.

Enter task title: Valid title

[Continues normally]
```

### Non-Existent Task ID

```
Enter task ID: 999

✗ Error: Task #999 not found

[Returns to main menu]
```

### Non-Numeric Task ID

```
Enter task ID: abc

✗ Invalid input. Please enter a numeric task ID.

Enter task ID: 1

[Continues normally]
```

## Troubleshooting

**Problem**: `ModuleNotFoundError: No module named 'src'`

**Solution**: Run from repository root, not from within src/:
```bash
cd /path/to/Hackathon-2  # Repository root
python -m src.main
```

**Problem**: `python: command not found`

**Solution**: Try `python3` instead:
```bash
python3 -m src.main
```

**Problem**: Application doesn't display colors (✓, ✗)

**Solution**: This is normal on some terminals. Functionality is unaffected. Symbols will still appear, just without color.

## Next Steps

**For Users**:
- All tasks are lost when you exit (in-memory storage only)
- To preserve tasks, wait for Phase II (file persistence)

**For Developers**:
- See `data-model.md` for domain model details
- See `contracts/task_service_contract.md` for service interface
- See `plan.md` for architecture decisions
- Run `/sp.tasks` to generate implementation task list
- Run `/sp.implement` to generate code via Claude Code

## Phase I Limitations (By Design)

- No task persistence (data lost on exit)
- No task filtering, sorting, or search
- No priorities, tags, or categories
- No due dates or reminders
- No multi-user support
- No web interface or API
- Single-threaded console only

These features may be added in future phases (Phase II, III, etc.).
```

---

## Implementation Approach

### Architecture Overview

**Layered Architecture** (3 layers):

1. **Domain Layer** (`src/models/`)
   - Pure data structures (Task dataclass)
   - No business logic, no I/O
   - Validates own invariants (e.g., id > 0)

2. **Service Layer** (`src/services/`)
   - Business logic (TaskService)
   - Manages in-memory collection
   - Enforces validation rules (non-empty titles)
   - Provides CRUD + toggle operations

3. **UI Layer** (`src/ui/`)
   - Console interaction only
   - Displays menu and prompts
   - Gets user input with validation
   - Formats output (tasks, messages)

**Main Module** (`src/main.py`):
- Orchestrates application loop
- Routes menu choices to service methods
- Handles errors from service layer
- Entry point: `if __name__ == "__main__": main()`

### Key Design Decisions

**1. In-Memory Storage: Dict vs List**

**Decision**: Use `dict[int, Task]`

**Rationale**:
- O(1) lookup by ID (required for update, delete, toggle)
- Easy to check existence (`task_id in tasks`)
- Fast deletion (`del tasks[task_id]`)
- Convert to sorted list for display (`sorted(tasks.values(), key=lambda t: t.id)`)

**Alternative Rejected**: List
- O(n) lookup by ID (linear search)
- Would require filtering `[t for t in tasks if t.id == task_id]`
- Slower for update/delete operations

**2. ID Management: Separate Counter vs Max ID**

**Decision**: Maintain separate `_next_id` counter

**Rationale**:
- IDs never reused (even after deletion)
- Incrementing counter is simplest logic
- No need to scan collection for max ID

**Alternative Rejected**: Calculate max ID each time
- `max([t.id for t in tasks], default=0) + 1`
- Inefficient (O(n) scan on every add)
- More complex logic

**3. Input Validation: Service Layer vs UI Layer**

**Decision**: Service layer validates business rules (non-empty title), UI layer validates input types (numeric ID)

**Rationale**:
- Service layer enforces domain invariants (always applicable)
- UI layer handles user input quirks (console-specific)
- Clean separation enables future UI swap (e.g., web interface)

**4. Error Communication: Exceptions vs Return Values**

**Decision**: Mixed approach
- ValueError for validation failures (empty title)
- Boolean return (True/False) for not-found scenarios

**Rationale**:
- Empty title is a programming error (should be prevented by UI)
- Not-found ID is expected user behavior (no need for exception handling)
- UI can check `if service.delete_task(id):` cleanly

**5. Python Features: Dataclass vs Regular Class**

**Decision**: Use `@dataclass` for Task

**Rationale**:
- Auto-generates `__init__`, `__repr__`, `__eq__`
- Less boilerplate code
- Modern Python 3.13 best practice
- Type hints built-in

**6. Console Formatting: ANSI Colors vs Plain Text**

**Decision**: Use ANSI color codes with fallback to plain text

**Rationale**:
- Improves UX on color-capable terminals
- Graceful degradation on terminals without color support
- Simple to implement (`\033[92m` for green, `\033[91m` for red)

### Implementation Order (for /sp.tasks)

**Phase 1: Setup**
1. Create project structure (src/, src/models/, src/services/, src/ui/)
2. Create `__init__.py` files

**Phase 2: Domain Layer**
3. Implement `src/models/task.py` (Task dataclass)

**Phase 3: Service Layer**
4. Implement `src/services/task_service.py` (TaskService class)
5. Implement all CRUD methods (add, get_all, get_by_id, update, delete, toggle)

**Phase 4: UI Layer**
6. Implement `src/ui/display.py` (display_menu, display_tasks, display_success, display_error)
7. Implement `src/ui/prompts.py` (get_menu_choice, get_task_title, get_task_description, get_task_id)

**Phase 5: Main Loop**
8. Implement `src/main.py` (main loop, menu routing)

**Phase 6: Integration**
9. Wire all components together
10. Manual testing of all 5 features + edge cases

### Testing Strategy (Manual for Phase I)

**Test Scenarios** (from spec.md):
1. Add task with title only
2. Add task with title + description
3. Add task with empty title (should error)
4. View tasks when list is empty
5. View tasks when list has multiple tasks
6. Toggle task status (pending → complete)
7. Toggle task status (complete → pending)
8. Toggle non-existent task (should error)
9. Update task title only
10. Update task description only
11. Update both title and description
12. Update with empty title (should error)
13. Update non-existent task (should error)
14. Delete task from middle of list
15. Delete non-existent task (should error)
16. Delete last remaining task
17. Invalid menu choice (99, abc, etc.)
18. Non-numeric task ID input (abc, etc.)
19. Add 10+ tasks (verify ID increment)
20. Exit application

**Acceptance Criteria**: All 20 scenarios pass without crashes.

### Performance Considerations

**Expected Load**:
- Single user
- <100 tasks in typical usage
- <10 operations per minute

**Operations Performance** (with 100 tasks):
- Add task: O(1) - instant
- Get all tasks: O(n log n) - sort 100 items = ~microseconds
- Get by ID: O(1) - instant
- Update task: O(1) - instant
- Delete task: O(1) - instant
- Toggle status: O(1) - instant

**Memory Usage**:
- 100 tasks × 200 bytes = ~20 KB
- Negligible overhead for Python interpreter
- Total memory: <10 MB

**Conclusion**: Performance is non-issue for Phase I scope.

---

## Post-Design Constitution Re-Check

Re-evaluating all 11 constitutional principles after completing design:

### I. Phase Scope & Intent ✅ PASS
- ✅ Console-only design (no web, no API in plan)
- ✅ In-memory storage (dict, no persistence)
- ✅ No databases, frameworks, networking

### II. Spec-Driven Development Discipline ✅ PASS
- ✅ Plan follows spec precisely
- ✅ No implementation yet (plan only)
- ✅ Ready for /sp.tasks → /sp.implement workflow

### III. Feature Constraints ✅ PASS
- ✅ Exactly 5 features in implementation order
- ✅ No prohibited features (filtering, sorting, tags, etc.)

### IV. Console UX Principles ✅ PASS
- ✅ Numbered menu design (display.py)
- ✅ Success/error messages (display_success, display_error)
- ✅ Status indicators ([✓] / [ ])

### V. Data & Domain Modeling ✅ PASS
- ✅ Task dataclass with id, title, description, completed
- ✅ Dict storage (in-memory)
- ✅ No persistence

### VI. Code Quality & Architecture ✅ PASS
- ✅ 3-layer separation (models, services, ui)
- ✅ Small modules (each <150 LOC estimated)
- ✅ Clear naming (TaskService, display_tasks, get_task_id)
- ✅ No over-engineering (no abstractions for future phases)

### VII. Error Handling & Validation ✅ PASS
- ✅ Menu validation (invalid choice → error + re-prompt)
- ✅ ID validation (non-existent → error, non-numeric → re-prompt)
- ✅ Title validation (empty → error + re-prompt)
- ✅ Edge cases handled (empty list, all operations on missing IDs)

### VIII. Python & Tooling Standards ✅ PASS
- ✅ Python 3.13 features (dataclass, type hints, match/case for menu routing)
- ✅ Standard library only (no external deps)
- ✅ Entry point: `python -m src.main`
- ✅ PEP 8 structure (src/ organization)

### IX. Documentation & Deliverables ✅ PASS
- ✅ quickstart.md created (run instructions, examples)
- ✅ data-model.md created (domain model)
- ✅ contracts/task_service_contract.md created
- ✅ Spec history maintained

### X. Forward Compatibility ✅ PASS
- ✅ No premature abstractions (no Repository pattern, no DB interfaces)
- ✅ No placeholder code
- ✅ Clean separation enables future extension (can swap UI for API)

### XI. Evaluation Mindset ✅ PASS
- ✅ Plan focuses on clarity and correctness
- ✅ Testable design (20 test scenarios defined)
- ✅ Clean UX emphasized (formatting, error messages)

**Final Constitution Check**: ✅ **ALL GATES PASSED** (post-design)

---

## Deliverables Summary

**Planning Phase Complete**:
- ✅ plan.md (this file)
- ✅ data-model.md (entity definitions, validation rules, storage strategy)
- ✅ contracts/task_service_contract.md (service interface specification)
- ✅ quickstart.md (usage guide, examples, troubleshooting)

**Next Steps**:
1. Run `/sp.tasks` to generate implementation task list (tasks.md)
2. Review and approve tasks
3. Run `/sp.implement` to generate code via Claude Code
4. Manually test all 20 test scenarios
5. Create README.md with project overview

**Branch**: 001-console-todo
**Ready for**: Task generation (`/sp.tasks`)
