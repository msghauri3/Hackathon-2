---
description: "Task list for Console Todo Application (Phase I)"
---

# Tasks: Console Todo Application (Phase I)

**Input**: Design documents from `/specs/001-console-todo/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), data-model.md, contracts/task_service_contract.md

**Tests**: Manual testing only (Phase I constitution - no automated tests)

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3, US4, US5)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, repository root
- Paths use absolute structure from repository root

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [X] T001 Create src/ directory in repository root
- [X] T002 [P] Create src/models/ directory
- [X] T003 [P] Create src/services/ directory
- [X] T004 [P] Create src/ui/ directory
- [X] T005 [P] Create src/models/__init__.py (empty file for package initialization)
- [X] T006 [P] Create src/services/__init__.py (empty file for package initialization)
- [X] T007 [P] Create src/ui/__init__.py (empty file for package initialization)

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [X] T008 Implement Task dataclass in src/models/task.py with id, title, description, completed attributes using @dataclass decorator
- [X] T009 Implement TaskService.__init__ method in src/services/task_service.py to initialize _tasks dict and _next_id counter
- [X] T010 [P] Implement display_menu function in src/ui/display.py to show numbered menu (1-6: Add, View, Toggle, Update, Delete, Exit)
- [X] T011 [P] Implement display_success function in src/ui/display.py to print success messages with green color (ANSI codes) or plain text fallback
- [X] T012 [P] Implement display_error function in src/ui/display.py to print error messages with red color (ANSI codes) or plain text fallback

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Add Task (Priority: P1) 🎯 MVP

**Goal**: Enable users to add new tasks with title (required) and description (optional)

**Independent Test**: Launch app, select "Add Task", enter title + optional description, verify task created with confirmation message showing task ID

### Implementation for User Story 1

- [X] T013 [US1] Implement TaskService.add_task method in src/services/task_service.py to create Task with auto-incremented ID, validate non-empty title (strip whitespace), raise ValueError if empty
- [X] T014 [P] [US1] Implement get_task_title function in src/ui/prompts.py to prompt for task title, loop until non-empty input received (strip and validate)
- [X] T015 [P] [US1] Implement get_task_description function in src/ui/prompts.py to prompt for optional task description, allow empty string (strip whitespace)
- [X] T016 [US1] Implement add_task_action function in src/main.py to call get_task_title, get_task_description, call service.add_task, display success message with task ID, handle ValueError
- [X] T017 [US1] Integrate add_task_action into main loop in src/main.py for menu choice 1

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - View Task List (Priority: P2)

**Goal**: Enable users to view all their tasks with ID, title, and completion status

**Independent Test**: Add 2-3 tasks with different completion statuses, select "View Tasks", verify all tasks displayed with status indicators

### Implementation for User Story 2

- [X] T018 [US2] Implement TaskService.get_all_tasks method in src/services/task_service.py to return sorted list of all tasks (by ID ascending)
- [X] T019 [US2] Implement display_tasks function in src/ui/display.py to show tasks with format: "[✓] ID. Title" or "[ ] ID. Title", include description if non-empty, handle empty task list with friendly message
- [X] T020 [US2] Implement view_tasks_action function in src/main.py to call service.get_all_tasks, pass to display_tasks
- [X] T021 [US2] Integrate view_tasks_action into main loop in src/main.py for menu choice 2

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Mark Task Complete/Incomplete (Priority: P3)

**Goal**: Enable users to toggle task completion status

**Independent Test**: Add a task, mark it complete, view list to verify status change, toggle back to incomplete and verify

### Implementation for User Story 3

- [X] T022 [US3] Implement TaskService.get_task_by_id method in src/services/task_service.py to return Task if found, None if not found
- [X] T023 [US3] Implement TaskService.toggle_task_status method in src/services/task_service.py to flip completed boolean, return True if found, False if not found
- [X] T024 [US3] Implement get_task_id function in src/ui/prompts.py to prompt for task ID, validate numeric input, return int or None if invalid with error message
- [X] T025 [US3] Implement toggle_status_action function in src/main.py to call get_task_id, call service.toggle_task_status, display success "Task #X marked as completed/incomplete" or error "Task #X not found"
- [X] T026 [US3] Integrate toggle_status_action into main loop in src/main.py for menu choice 3

**Checkpoint**: At this point, User Stories 1, 2, AND 3 should all work independently

---

## Phase 6: User Story 4 - Update Task (Priority: P4)

**Goal**: Enable users to update task title and/or description

**Independent Test**: Add a task, select "Update Task", enter task ID, modify title and/or description, verify changes saved

### Implementation for User Story 4

- [X] T027 [US4] Implement TaskService.update_task method in src/services/task_service.py to update title and/or description (None = keep existing), validate non-empty title if provided, return True if found, False if not found
- [X] T028 [US4] Implement update_task_action function in src/main.py to call get_task_id, get current task details, prompt for new title (show current, allow Enter to keep), prompt for new description (show current, allow Enter to keep), call service.update_task, display success or error, handle ValueError for empty title
- [X] T029 [US4] Integrate update_task_action into main loop in src/main.py for menu choice 4

**Checkpoint**: At this point, User Stories 1-4 should all work independently

---

## Phase 7: User Story 5 - Delete Task (Priority: P5)

**Goal**: Enable users to delete tasks they no longer need

**Independent Test**: Add several tasks, delete one by ID, view list to verify it's removed and other tasks remain

### Implementation for User Story 5

- [X] T030 [US5] Implement TaskService.delete_task method in src/services/task_service.py to remove task from _tasks dict, return True if found, False if not found (ID not reused)
- [X] T031 [US5] Implement delete_task_action function in src/main.py to call get_task_id, call service.delete_task, display success "Task #X deleted successfully" or error "Task #X not found"
- [X] T032 [US5] Integrate delete_task_action into main loop in src/main.py for menu choice 5

**Checkpoint**: All user stories should now be independently functional

---

## Phase 8: Main Loop & Integration

**Purpose**: Wire all components together into functional application

- [X] T033 Implement get_menu_choice function in src/ui/prompts.py to display menu, get user input, validate 1-6, return choice string or loop on invalid input
- [X] T034 Implement main function in src/main.py to create TaskService instance, run infinite loop: display menu, get choice, route to action (1=add, 2=view, 3=toggle, 4=update, 5=delete, 6=exit), handle invalid choices with error message
- [X] T035 Add if __name__ == "__main__": main() block in src/main.py to enable python -m src.main execution
- [X] T036 Implement exit message in src/main.py to display "Exiting application. Note: All tasks will be lost (in-memory storage only). Goodbye!" when user selects Exit

---

## Phase 9: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [X] T037 Add type hints to all functions in src/models/task.py, src/services/task_service.py, src/ui/display.py, src/ui/prompts.py, src/main.py for PEP 8 compliance
- [X] T038 Add docstrings to all public methods in src/services/task_service.py following contract specifications
- [X] T039 Verify all error messages match spec requirements (specific format: "Task #X not found", "Title cannot be empty", etc.)
- [X] T040 Test menu option 6 (Exit) displays farewell message and terminates cleanly
- [X] T041 Validate project runs successfully with python -m src.main from repository root
- [X] T042 Create README.md in repository root with project purpose (1-2 sentences), how to run (exact command: python -m src.main), example usage demonstrating all 5 features

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3-7)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3 → P4 → P5)
- **Main Loop (Phase 8)**: Depends on all user stories being complete (integrates all actions)
- **Polish (Phase 9)**: Depends on Main Loop completion

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) - Uses get_task_by_id but independent otherwise
- **User Story 4 (P4)**: Can start after Foundational (Phase 2) - Uses get_task_by_id but independent otherwise
- **User Story 5 (P5)**: Can start after Foundational (Phase 2) - No dependencies on other stories

### Within Each User Story

- US1: T014 and T015 can run in parallel, then T013 → T016 → T017 (sequential)
- US2: T018 → T019 → T020 → T021 (sequential, single file dependencies)
- US3: T022 and T023 can run in parallel, T024 independent, then T025 → T026 (sequential)
- US4: T027 → T028 → T029 (sequential, dependencies on service method)
- US5: T030 → T031 → T032 (sequential, dependencies on service method)

### Parallel Opportunities

- All Setup tasks (T002-T007) marked [P] can run in parallel
- All Foundational tasks (T010-T012) marked [P] can run in parallel after T008-T009
- Once Foundational phase completes, all user stories (Phase 3-7) can start in parallel (if team capacity allows)
- Within US1: T014 and T015 can run in parallel
- Within US3: T022, T023, and T024 can run in parallel

---

## Parallel Example: User Story 1

```bash
# After Foundational phase is complete:

# Launch prompts in parallel (different files):
Task: "Implement get_task_title function in src/ui/prompts.py"
Task: "Implement get_task_description function in src/ui/prompts.py"

# Then sequentially:
Task: "Implement TaskService.add_task method in src/services/task_service.py"
Task: "Implement add_task_action function in src/main.py"
Task: "Integrate add_task_action into main loop in src/main.py"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup (T001-T007)
2. Complete Phase 2: Foundational (T008-T012) - CRITICAL
3. Complete Phase 3: User Story 1 (T013-T017)
4. Complete Phase 8 basics: Main loop with menu choice 1 and 6 (T033-T036)
5. **STOP and VALIDATE**: Test User Story 1 independently
6. Add README.md for demo

**MVP Deliverable**: Working console app where users can add tasks and exit. Demonstrates core workflow and UX patterns.

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 + minimal main loop → Test independently → **MVP Demo!**
3. Add User Story 2 → Test independently → Demo add + view workflow
4. Add User Story 3 → Test independently → Demo task completion tracking
5. Add User Story 4 → Test independently → Demo task editing
6. Add User Story 5 → Test independently → Demo full CRUD
7. Add Polish → Final delivery
8. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together (T001-T012)
2. Once Foundational is done:
   - Developer A: User Story 1 (T013-T017)
   - Developer B: User Story 2 (T018-T021)
   - Developer C: User Story 3 (T022-T026)
   - Developer D: User Story 4 (T027-T029)
   - Developer E: User Story 5 (T030-T032)
3. Developer F: Main Loop integration (T033-T036) starts after US1 complete
4. All developers: Polish phase (T037-T042)
5. Stories complete and integrate independently

---

## Manual Testing Checklist

**After completing all tasks, verify the following 20 scenarios manually**:

### User Story 1 - Add Task
1. ✓ Add task with title only
2. ✓ Add task with title + description
3. ✓ Add task with empty title (should error and re-prompt)

### User Story 2 - View Tasks
4. ✓ View tasks when list is empty (should show friendly message)
5. ✓ View tasks when list has multiple tasks (verify order by ID)

### User Story 3 - Toggle Status
6. ✓ Toggle task status (pending → complete)
7. ✓ Toggle task status (complete → pending)
8. ✓ Toggle non-existent task (should error)

### User Story 4 - Update Task
9. ✓ Update task title only
10. ✓ Update task description only
11. ✓ Update both title and description
12. ✓ Update with empty title (should error and re-prompt)
13. ✓ Update non-existent task (should error)

### User Story 5 - Delete Task
14. ✓ Delete task from middle of list
15. ✓ Delete non-existent task (should error)
16. ✓ Delete last remaining task (list should show empty message)

### Edge Cases & Error Handling
17. ✓ Invalid menu choice (99, abc, etc.) - should error and re-display menu
18. ✓ Non-numeric task ID input (abc, etc.) - should error and re-prompt
19. ✓ Add 10+ tasks - verify ID increment works correctly
20. ✓ Exit application - verify farewell message displays

**Acceptance Criteria**: All 20 scenarios pass without crashes, all error messages match spec requirements.

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label (US1-US5) maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- No automated tests in Phase I per constitution (manual testing only)
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence
