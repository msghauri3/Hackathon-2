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

| Attribute   | Type  | Required | Default | Validation               | Description                                           |
|-------------|-------|----------|---------|--------------------------|-------------------------------------------------------|
| id          | int   | Yes      | Auto    | Unique, > 0              | Auto-incremented identifier, immutable after creation |
| title       | str   | Yes      | N/A     | Non-empty (after strip)  | Task description, max 200 chars for display           |
| description | str   | No       | ""      | Any string (after strip) | Optional details, max 500 chars for display           |
| completed   | bool  | Yes      | False   | True or False            | Completion status, toggleable                         |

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
