# Todo List Application

A simple command-line todo list application for managing tasks.

## Features

- **Add Task**: Create new tasks with title and optional description
- **View Task List**: Display all tasks with their completion status
- **Toggle Status**: Mark tasks as complete or incomplete
- **Update Task**: Modify task title and description
- **Delete Task**: Remove tasks from the list
- **Exit**: Close the application

## Requirements

- Python 3.13 or higher
- No external dependencies (uses Python standard library only)

## Installation

1. Clone or download this repository
2. Navigate to the project directory

## Usage

Run the application:

```bash
python -m src.main
```

### Menu Options

1. **Add Task** - Enter a title and optional description for a new task
2. **View Task List** - See all tasks with their ID, status, title, and description
3. **Mark Task as Complete/Incomplete** - Toggle the completion status of a task by ID
4. **Update Task** - Modify an existing task's title and description by ID
5. **Delete Task** - Remove a task permanently by ID
6. **Exit** - Close the application

### Task Status

- `[ ]` - Pending task
- `[X]` - Completed task

## Architecture

The application follows a 3-layer architecture:

- **Domain Layer** (`src/models/`): Task data model
- **Service Layer** (`src/services/`): Business logic and task management
- **UI Layer** (`src/ui/`): Console interface components

## Data Storage

All data is stored in-memory during runtime. Tasks are lost when the application exits.

## Error Handling

- Empty task titles are rejected with an error message
- Invalid task IDs display appropriate error messages
- Non-numeric input for IDs is handled gracefully
