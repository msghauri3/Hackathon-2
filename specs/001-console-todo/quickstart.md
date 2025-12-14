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
