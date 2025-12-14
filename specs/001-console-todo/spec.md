# Feature Specification: Console Todo Application (Phase I)

**Feature Branch**: `001-console-todo`
**Created**: 2025-12-15
**Status**: Draft
**Input**: User description: "Build Phase I of the 'Evolution of Todo' hackathon project: a single-user, in-memory, Python-based console Todo application."

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Add Task (Priority: P1)

As a user, I want to add a new task so that I can track things I need to do.

**Why this priority**: Adding tasks is the foundational operation—without it, the application has no data to work with. This is the entry point for all task management workflows.

**Independent Test**: Can be fully tested by launching the app, selecting "Add Task" from the menu, entering a title (and optionally a description), and verifying the task is created with a confirmation message showing the task ID.

**Acceptance Scenarios**:

1. **Given** the application is running and displaying the main menu, **When** I select "Add Task", enter a title "Buy groceries", and leave description empty, **Then** the system creates a task with a unique ID, displays "Task #1 created successfully: Buy groceries", and returns to the main menu.

2. **Given** the application is running, **When** I select "Add Task", enter a title "Write report", and enter description "Q4 financial summary", **Then** the system creates a task with both title and description, displays confirmation with the task ID, and returns to the main menu.

3. **Given** the application prompts for a task title, **When** I enter an empty title (just press Enter), **Then** the system displays an error "Title cannot be empty" and re-prompts for a valid title without crashing.

---

### User Story 2 - View Task List (Priority: P2)

As a user, I want to view all my tasks so that I can see what I need to do.

**Why this priority**: Viewing tasks is the second most critical operation. Users need to see their tasks immediately after adding them to verify the system is working and to understand their task list state.

**Independent Test**: Can be fully tested by adding 2-3 tasks with different completion statuses, then selecting "View Tasks" to verify all tasks are displayed with ID, title, and completion status indicators.

**Acceptance Scenarios**:

1. **Given** three tasks exist (ID 1: "Buy groceries" pending, ID 2: "Write report" completed, ID 3: "Call dentist" pending), **When** I select "View Tasks", **Then** the system displays all three tasks with their IDs, titles, and completion status (e.g., "[ ] 1. Buy groceries", "[✓] 2. Write report", "[ ] 3. Call dentist").

2. **Given** no tasks exist in the system, **When** I select "View Tasks", **Then** the system displays a clear message "No tasks found. Add your first task to get started!" and returns to the main menu.

3. **Given** five tasks exist, **When** I view the task list, **Then** all tasks are displayed in the order they were created (by ID), each on a separate line with clear formatting.

---

### User Story 3 - Mark Task Complete/Incomplete (Priority: P3)

As a user, I want to mark a task as completed or pending so that I can track my progress.

**Why this priority**: Task completion tracking is essential for productivity, but requires tasks to exist first. This provides the primary value of a todo system—tracking what's done.

**Independent Test**: Can be fully tested by adding a task, marking it complete, viewing the list to verify the status change, then toggling it back to incomplete and verifying again.

**Acceptance Scenarios**:

1. **Given** a task with ID 1 exists and is pending, **When** I select "Toggle Task Status", enter task ID "1", **Then** the system marks the task as completed, displays "Task #1 marked as completed", and the next "View Tasks" shows "[✓]" for that task.

2. **Given** a task with ID 2 exists and is already completed, **When** I select "Toggle Task Status", enter task ID "2", **Then** the system marks the task as incomplete, displays "Task #2 marked as incomplete", and the status indicator changes to "[ ]".

3. **Given** I select "Toggle Task Status", **When** I enter a non-existent task ID "99", **Then** the system displays "Error: Task #99 not found" and returns to the main menu without crashing.

---

### User Story 4 - Update Task (Priority: P4)

As a user, I want to update an existing task so that I can correct or change its details.

**Why this priority**: Task updates are important for flexibility but not critical for basic functionality. Users can work around missing updates by deleting and re-adding tasks if necessary.

**Independent Test**: Can be fully tested by adding a task, then selecting "Update Task", entering the task ID, and modifying the title and/or description to verify changes are saved.

**Acceptance Scenarios**:

1. **Given** a task with ID 1 exists with title "Buy groceries" and description "Milk and bread", **When** I select "Update Task", enter task ID "1", change the title to "Buy groceries and supplies", and keep the same description, **Then** the system updates the task and displays "Task #1 updated successfully".

2. **Given** a task with ID 2 exists, **When** I select "Update Task", enter task ID "2", and update only the description, **Then** the system updates only the description while preserving the title and completion status.

3. **Given** I select "Update Task", **When** I enter a non-existent task ID "50", **Then** the system displays "Error: Task #50 not found. Cannot update." and returns to the main menu.

4. **Given** I am updating task ID 1, **When** I attempt to set the title to empty, **Then** the system displays "Title cannot be empty" and re-prompts for a valid title without saving changes.

---

### User Story 5 - Delete Task (Priority: P5)

As a user, I want to delete a task so that I can remove tasks I no longer need.

**Why this priority**: Deletion is the lowest priority core feature. While useful for cleanup, users can simply ignore completed or irrelevant tasks. It's a "nice to have" rather than essential for basic task tracking.

**Independent Test**: Can be fully tested by adding several tasks, deleting one by ID, then viewing the list to verify it's removed and other tasks remain.

**Acceptance Scenarios**:

1. **Given** three tasks exist (IDs 1, 2, 3), **When** I select "Delete Task" and enter task ID "2", **Then** the system deletes task #2, displays "Task #2 deleted successfully", and the next "View Tasks" shows only tasks #1 and #3.

2. **Given** I select "Delete Task", **When** I enter a non-existent task ID "100", **Then** the system displays "Error: Task #100 not found. Cannot delete." and returns to the main menu without crashing.

3. **Given** only one task exists with ID 1, **When** I delete that task, **Then** the system removes it, and the next "View Tasks" displays "No tasks found. Add your first task to get started!".

---

### Edge Cases

- **Empty task list operations**: What happens when user attempts to view, update, delete, or toggle status when no tasks exist? System must display clear, user-friendly messages (e.g., "No tasks found" for view, "No tasks to update" for update operations).

- **Invalid menu selections**: How does the system handle invalid menu choices (e.g., entering "99", "abc", or special characters)? System must display "Invalid choice. Please select a valid option (1-6)." and re-display the menu without crashing.

- **Non-numeric task IDs**: What happens when user enters non-numeric input when prompted for a task ID (e.g., "abc" instead of "1")? System must display "Invalid input. Please enter a numeric task ID." and re-prompt.

- **Extremely long input**: How does the system handle very long titles or descriptions (e.g., 10,000 characters)? System accepts the input (in-memory storage has no practical limits for Phase I) but may truncate display formatting for readability.

- **Rapid ID increment**: If user adds 100 tasks, are IDs managed correctly and uniquely? System must maintain a counter that increments reliably, ensuring no ID collisions.

- **Program exit with unsaved data**: When user exits the program, how is data loss communicated? Display a message like "Exiting application. Note: All tasks will be lost (in-memory storage only)." on exit.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: System MUST provide a numbered menu interface with options for: Add Task, View Tasks, Toggle Task Status, Update Task, Delete Task, and Exit.

- **FR-002**: System MUST accept task titles as required input and task descriptions as optional input when adding or updating tasks.

- **FR-003**: System MUST assign each task a unique, auto-incrementing integer ID starting from 1.

- **FR-004**: System MUST store tasks in memory during the application session with four attributes: id (int), title (string), description (string), completed (boolean).

- **FR-005**: System MUST display all tasks in a formatted list showing task ID, completion status indicator, and title when user selects "View Tasks".

- **FR-006**: System MUST allow users to toggle task completion status by entering the task ID, changing the boolean flag from true to false or vice versa.

- **FR-007**: System MUST allow users to update task title and/or description by specifying the task ID.

- **FR-008**: System MUST allow users to delete tasks by specifying the task ID, removing the task from the in-memory collection.

- **FR-009**: System MUST validate that task titles are non-empty when adding or updating tasks, rejecting empty input with a clear error message.

- **FR-010**: System MUST validate task IDs for all operations (view, update, delete, toggle), displaying "Task #[ID] not found" error for non-existent IDs.

- **FR-011**: System MUST handle invalid menu selections gracefully, displaying an error message and re-displaying the menu without terminating the program.

- **FR-012**: System MUST handle non-numeric input when task IDs are expected, displaying a clear error and re-prompting for valid input.

- **FR-013**: System MUST run in a continuous loop, returning to the main menu after each operation, until the user selects "Exit".

- **FR-014**: System MUST terminate gracefully when user selects "Exit", with an optional message indicating data will be lost.

- **FR-015**: System MUST display clear success or error messages after every user action (add, update, delete, toggle status).

### Key Entities

- **Task**: Represents a todo item that the user wants to track. Attributes:
  - `id`: Unique integer identifier, auto-incremented, immutable after creation
  - `title`: Non-empty string describing the task (required)
  - `description`: Optional string providing additional details (optional, can be empty)
  - `completed`: Boolean flag indicating whether the task is done (default: false/pending)

### Assumptions

- **Menu numbering convention**: Menu options will be numbered sequentially (1: Add Task, 2: View Tasks, 3: Toggle Status, 4: Update Task, 5: Delete Task, 6: Exit). This is a standard console UI pattern.

- **Completion status display**: Completed tasks will be shown with "[✓]" and pending tasks with "[ ]" prefixes. This provides clear visual distinction.

- **Task ID visibility**: Task IDs will be displayed alongside tasks in all views to enable users to reference them for update/delete/toggle operations.

- **Input prompting**: The system will prompt users step-by-step for required inputs (e.g., "Enter task title:", "Enter task description (optional):") using clear, friendly language.

- **Description optionality**: When adding or updating tasks, if the user presses Enter without typing a description, it will be stored as an empty string (not null).

- **Case sensitivity**: Task titles and descriptions will preserve user input exactly as entered (case-sensitive storage and display).

- **Exit confirmation**: No confirmation prompt will be shown when exiting; selecting "Exit" will terminate immediately. This keeps the interface simple for Phase I.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Users can add a task and see confirmation in under 10 seconds from menu selection to return to main menu.

- **SC-002**: Users can view their complete task list in a single screen display without pagination (reasonable for Phase I scope with expected <100 tasks).

- **SC-003**: Task completion status changes are reflected immediately in the next "View Tasks" operation (within 1 second of toggling).

- **SC-004**: 100% of invalid inputs (empty titles, non-existent IDs, invalid menu choices) result in clear error messages and menu return—zero application crashes during testing.

- **SC-005**: Users can successfully complete all five core workflows (add, view, update, delete, toggle status) in a single session without encountering errors or confusing behavior.

- **SC-006**: New users can understand how to use all features within 2 minutes by reading the menu options alone (no external documentation required for basic usage).

- **SC-007**: The application handles edge cases (empty list operations, invalid IDs, non-numeric input) gracefully in 100% of test scenarios.
