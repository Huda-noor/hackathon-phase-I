# Tasks: Phase I - Console Todo Application

**Input**: Design documents from `/specs/001-phase1-console-todo/`
**Prerequisites**: plan.md, spec.md, data-model.md, research.md

**Tests**: Tests ARE included - per plan.md testing strategy and Phase I quality principles

**Organization**: Tasks are grouped by user story (P1 priorities first, then P2) to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

-  **[P]**  : Can run in parallel (different files, no dependencies)
-  **[Story]**  : Which user story this task belongs to (US1, US2, US3... mapping to spec.md stories)

---

## Phase 1: Setup (Project Infrastructure)

**Purpose**: Initialize project structure and development environment

- [ ] T001 Create project directory structure in repository root
  - Create tests/ directory for unit tests
  - Create requirements.txt for dependencies
  - Create README.md with feature overview

- [ ] T002 Create requirements.txt with pytest dependencies
  - Add: pytest>=7.0.0
  - Add: pytest-cov>=4.0.0
  - Reference: plan.md Technical Context (Testing: pytest, pytest-cov)

- [ ] T003 Create pytest configuration pytest.ini
  - Configure test discovery pattern (test_*.py)
  - Set minimum coverage threshold (95% per Phase I quality principles)
  - Reference: plan.md Testing Strategy section

**Checkpoint**: Project infrastructure ready for implementation

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core task data model and storage infrastructure - MUST complete before user stories

**⚠️ CRITICAL**: No user story implementation can begin until this phase is complete

- [ ] T004 Create Task data model class based on data-model.md specification
  - Create todo_app.py file in repository root
  - Implement Task.__init__(self, id: int, description: str, status: str = "Incomplete")
  - Add validation per spec.md FR-007: "Description cannot be empty"
  - Add validation: status must be "Incomplete" or "Complete"
  - Add validation: id must be positive integer
  - Reference: data-model.md Task Entity section
  - Reference: spec.md FR-010 (unique sequential IDs)

- [ ] T005 Add Task.update_description(self, new_description: str) method to todo_app.py
  - Implement per data-model.md specification
  - Add validation: new_description cannot be empty
  - Return: None
  - Reference: spec.md FR-004 (Update Task functionality)

- [ ] T006 Add Task.toggle_status(self) -> str method to todo_app.py
  - Implement per data-model.md specification
  - Toggle: "Incomplete" ↔ "Complete"
  - Return: New status string after toggle
  - Reference: spec.md FR-006 (Toggle Task Status)
  - Reference: data-model.md Task Status Transitions

- [ ] T007 Add Task.__str__(self) -> str display method to todo_app.py
  - Format: "ID: {id} | Description: {description} | Status: {status}"
  - Reference: plan.md Output Contract - Task Display Format
  - Reference: spec.md acceptance scenario display format

- [ ] T008 Implement find_task_by_id(tasks: list[Task], task_id: int) -> Task | None
  - Add to todo_app.py as module-level function
  - Iterate through tasks list and return matching Task object
  - Return: Task object if found, None if not found
  - Performance: O(n) (per plan.md design decision)
  - Reference: plan.md find_task_by_id specification
  - Reference: spec.md FR-008 (validate task IDs refer to existing tasks)

- [ ] T009 Implement validate_task_id_string(input_str: str, tasks: list[Task]) -> int | None
  - Add to todo_app.py
  - Steps: Convert to int, validate positive, check existence via find_task_by_id
  - Return: Validated task_id (int) or None for invalid/non-existent
  - Reference: plan.md Input Contract - Task ID validation
  - Reference: spec.md FR-009 (appropriate error messages)

**Checkpoint**: Data model and validation layer complete - ready for user story features

---

## Phase 3: User Story 1 - Add New Task (Priority: P1) 🎯 MVP

**Goal**: Enable users to create new tasks with descriptions

**Independent Test**: Add a task and verify it appears in the system with correct ID and status

- [ ] T010 Create tests/test_todo_app.py file
  - Import pytest and Task class from todo_app
  - Initialize basic test structure
  - Reference: plan.md Testing Strategy section

- [ ] T011 [P] Create test for Task.__init__ validation (empty description)
  - Test: Task(1, "   ") should raise ValueError
  - Test: Task(1, "") should raise ValueError
  - Test: Task(1, "Valid description") should succeed
  - Reference: spec.md FR-007 (description cannot be empty)
  - Reference: User Story 1, scenario #2

- [ ] T012 [P] Create test for Task.__init__ validation (status)
  - Test: Task(1, "Valid", "InvalidStatus") should raise ValueError
  - Test: Task(1, "Valid", "Incomplete") should succeed
  - Test: Task(1, "Valid", "Complete") should succeed
  - Reference: data-model.md status domain

- [ ] T013 [P] Create test for Task.__init__ validation (ID)
  - Test: Task(0, "Valid") should raise ValueError
  - Test: Task(-1, "Valid") should raise ValueError
  - Test: Task(1, "Valid") should succeed
  - Reference: data-model.md ID must be positive

- [ ] T014 Implement add_task(tasks: list[Task], description: str, next_id: int) -> tuple[int, Task]
  - Add to todo_app.py
  - Validate: description not empty per spec.md FR-007
  - Create new Task: Task(next_id, description, "Incomplete")
  - Append to tasks list
  - Return: (next_id + 1, new_task)
  - Reference: plan.md Add Task (Option 1) implementation sketch
  - Reference: spec.md FR-002 (System MUST allow users to add new tasks)
  - **Important**: ID generation happens outside this function (next_id passed in)

- [ ] T015 [P] Create unit test for add_task with valid description
  - Create empty tasks list
  - Call add_task(tasks, "Buy groceries", 1)
  - Verify: returns (2, Task object)
  - Verify: tasks list has 1 item
  - Verify: task.description == "Buy groceries"
  - Reference: User Story 1, scenario #1

- [ ] T016 [P] Create unit test for add_task with empty description
  - Create empty tasks list
  - Call add_task(tasks, "   ", 1) or add_task(tasks, "", 1)
  - Verify: Should raise ValueError
  - Verify: tasks list still empty
  - Reference: User Story 1, scenario #2
  - Reference: spec.md FR-007 (validate description not empty)

- [ ] T017 Sequential ID generation test
  - Create empty tasks list
  - Call add_task three times with next_id = 1, 2, 3
  - Verify: Returned IDs are 2, 3, 4 sequentially
  - Verify: All three tasks in list with IDs 1, 2, 3
  - Reference: spec.md FR-010 (sequential IDs starting from 1)

**Checkpoint**: User Story 1 complete - adding tasks works independently

---

## Phase 4: User Story 2 - View Task List (Priority: P1)

**Goal**: Display all tasks in a formatted list view

**Independent Test**: Add multiple tasks, view them, verify correct display format

**Preconditions**: Phase 2 (find_task_by_id) and Phase 3 (add_task) must be complete

- [ ] T018 Implement view_tasks(tasks: list[Task]) -> None
  - Add to todo_app.py
  - If tasks list is empty: print("No tasks found") and return
  - If tasks exist: iterate and print formatted task list
  - Use Task.__str__() for formatting
  - Reference: plan.md View Tasks (Option 2) implementation
  - Reference: spec.md FR-003 (display all tasks in readable list format)
  - Reference: spec.md FR-014 (display "No tasks found" when empty)

- [ ] T019 [P] Create unit test for view_tasks with multiple tasks
  - Initialize tasks list with 3 Task objects (IDs 1, 2, 3)
  - Capture stdout using pytest capsys
  - Call view_tasks(tasks)
  - Verify: All three tasks appear in output in ID order
  - Verify: Output format matches "ID: {id} | Description: {text} | Status: {status}"
  - Reference: User Story 2, scenario #1

- [ ] T020 [P] Create unit test for view_tasks empty list
  - Initialize empty tasks list
  - Capture stdout using pytest capsys
  - Call view_tasks([])
  - Verify: Output contains "No tasks found"
  - Reference: User Story 2, scenario #2

- [ ] T021 [P] Create integration test: Add multiple tasks → View → Verify all display correctly
  - Start with empty list
  - Add 5 tasks with different descriptions
  - Call view_tasks
  - Verify: Exactly 5 lines displayed (one per task)
  - Verify: Each line contains "ID: {n}", "Description:", "Status:"
  - Reference: End-to-end test of add + view

**Checkpoint**: User Story 2 complete - viewing tasks works with correct formatting

---

## Phase 5: User Story 3 - Update Task Description (Priority: P2)

**Goal**: Enable users to modify existing task descriptions

**Independent Test**: Create a task, update its description, verify the change

**Preconditions**: Phase 2 (find_task_by_id, validate_task_id_string) and Phase 3 (Task.update_description) must be complete

- [ ] T022 Implement update_task(tasks: list[Task], task_id: int, new_description: str) -> bool
  - Add to todo_app.py
  - Find task by ID: find_task_by_id(task_id)
  - If not found: return False
  - Validate: new_description not empty per spec.md FR-007
  - Call: task.update_description(new_description)
  - Return: True on success, False on failure
  - Reference: plan.md Update Task (Option 3) implementation
  - Reference: spec.md FR-004 (System MUST allow users to update descriptions)

- [ ] T023 [P] Create unit test for update_task with valid ID and description
  - Initialize tasks list with one task (ID=1, desc="Original")
  - Call update_task(tasks, 1, "Updated description")
  - Verify: Returns True
  - Verify: Task in list now has description == "Updated description"
  - Reference: User Story 3, scenario #1

- [ ] T024 [P] Create unit test for update_task with non-existent ID
  - Initialize tasks list with one task (ID=1)
  - Call update_task(tasks, 999, "New text")
  - Verify: Returns False
  - Verify: Original task unchanged
  - Reference: User Story 3, scenario #2
  - Reference: spec.md FR-008 (validate task ID refers to existing task)

- [ ] T025 [P] Create unit test for update_task with empty new description
  - Initialize tasks list with one task (ID=1, desc="Original")
  - Call update_task(tasks, 1, "   ")
  - Verify: Returns False
  - Verify: Original task description unchanged
  - Reference: spec.md FR-007 (description cannot be empty)

- [ ] T026 Integration test: Add task → Update → View → Verify change
  - Add task (ID=1)
  - Update task 1 with new description
  - View tasks
  - Verify: Displayed task shows new description
  - Reference: Complete update flow

**Checkpoint**: User Story 3 complete - updating task descriptions works correctly

---

## Phase 6: User Story 4 - Delete Task (Priority: P1)

**Goal**: Enable users to permanently remove tasks

**Independent Test**: Create multiple tasks, delete one, verify it's gone and others remain

**Preconditions**: Phase 2 (find_task_by_id) must be complete

- [ ] T027 Implement delete_task(tasks: list[Task], task_id: int) -> bool
  - Add to todo_app.py
  - Find task by ID: find_task_by_id(tasks, task_id)
  - If not found: return False
  - Remove from list: tasks.remove(task)
  - Return: True on success
  - Reference: plan.md Delete Task (Option 4) implementation
  - Reference: spec.md FR-005 (System MUST allow users to delete tasks)

- [ ] T028 [P] Create unit test for delete_task with valid ID
  - Initialize tasks list with 3 tasks (IDs 1, 2, 3)
  - Call delete_task(tasks, 2)
  - Verify: Returns True
  - Verify: Len(tasks) == 2
  - Verify: IDs present are 1 and 3 (ID 2 removed)
  - Reference: User Story 4, scenario #1

- [ ] T029 [P] Create unit test for delete_task from empty list
  - Initialize empty tasks list
  - Call delete_task([], 999)
  - Verify: Returns False
  - Verify: List still empty
  - Reference: User Story 4, scenario #2

- [ ] T030 [P] Create unit test for delete_task with non-existent ID
  - Initialize tasks list with one task (ID=1)
  - Call delete_task(tasks, 999)
  - Verify: Returns False
  - Verify: Original task still in list (length unchanged)
  - Reference: User Story 4, scenario #2
  - Reference: spec.md FR-008 + FR-009 (validation + error message)

- [ ] T031 Integration test: Add 3 tasks → Delete middle → View → Verify correct removal
  - Add tasks "A", "B", "C" (IDs 1, 2, 3)
  - Delete task 2
  - View tasks
  - Verify: "A" and "C" present, "B" missing
  - Verify: IDs are 1 and 3
  - Reference: Complete delete flow

**Checkpoint**: User Story 4 complete - task deletion works correctly

---

## Phase 7: User Story 5 - Mark Task Complete/Incomplete (Priority: P1)

**Goal**: Enable users to toggle task completion status

**Independent Test**: Create task, toggle status multiple times, verify correct state each time

**Preconditions**: Phase 2 (find_task_by_id, validate_task_id_string) and Phase 3 (Task.toggle_status) must be complete

- [ ] T032 Implement toggle_task_status(tasks: list[Task], task_id: int) -> bool
  - Add to todo_app.py
  - Use validate_task_id_string() to get valid ID or None
  - If None: return False
  - Find task by ID
  - Call: task.toggle_status()
  - Return: True on success
  - Reference: plan.md Toggle Task Status (Option 5) implementation
  - Reference: spec.md FR-006 (System MUST allow toggle of completion status)

- [ ] T033 [P] Create unit test for toggle_task_status (Incomplete → Complete)
  - Initialize task with status="Incomplete"
  - Call toggle_task_status(tasks, task.id)
  - Verify: Returns True
  - Verify: task.status == "Complete"
  - Reference: User Story 5, scenario #1

- [ ] T034 [P] Create unit test for toggle_task_status (Complete → Incomplete)
  - Initialize task with status="Complete"
  - Call toggle_task_status(tasks, task.id) twice (toggle twice)
  - Verify: After second toggle, task.status == "Incomplete"
  - Reference: User Story 5, scenario #2
  - Reference: spec.md (status toggling in both directions)

- [ ] T035 [P] Create unit test for toggle_task_status with non-existent ID
  - Initialize empty task list
  - Call toggle_task_status([], 999)
  - Verify: Returns False
  - Reference: User Story 5, scenario #3

- [ ] T036 Integration test: Add task → Toggle → View → Verify status display
  - Add task with default status "Incomplete"
  - Toggle status (now "Complete")
  - View tasks
  - Verify: Display shows "Status: Complete"
  - Reference: Complete toggle flow

**Checkpoint**: User Story 5 complete - status toggling works correctly

---

## Phase 8: CLI Menu and Application Loop (Top-Level Integration)

**Purpose**: Integrate all user story features into unified menu interface

**Preconditions**: ALL previous phases must be complete

- [ ] T037 Implement display_menu() -> None
  - Add to todo_app.py
  - Print: "=== Todo Application ==="
  - Print: "1. Add Task"
  - Print: "2. View Tasks"
  - Print: "3. Update Task"
  - Print: "4. Delete Task"
  - Print: "5. Toggle Task Status"
  - Print: "6. Exit"
  - Print: ""
  - Print: "Enter your choice (1-6): "
  - Reference: plan.md Main Menu Display specification
  - Reference: spec.md FR-001 (interactive CLI with numbered menu options)

- [ ] T038 Implement get_menu_choice() -> str
  - Add to todo_app.py
  - Prompt user: input("Enter your choice (1-6): ")
  - Return: stripped input string (no validation yet)
  - Reference: plan.md Input Contract - Menu Selection

- [ ] T039 Implement main() -> None (application entry point)
  - Add main() function to todo_app.py
  - Initialize: tasks = [] (empty list)
  - Initialize: next_id = 1
  - Initialize: running = True
  - Enter while running: loop per spec.md FR-013
  - Inside loop:
    * Call display_menu()
    * Call choice = get_menu_choice()
    * Try-except block covering entire operation
    * If choice == '1': next_id = add_task(tasks, get_description(), next_id)
    * If choice == '2': view_tasks(tasks)
    * If choice == '3': update_task_interactive()
    * If choice == '4': delete_task_interactive()
    * If choice == '5': toggle_task_status_interactive()
    * If choice == '6': running = False; print("Goodbye!")
    * Else: print("Invalid choice. Please select 1-6.")
  - Reference: plan.md Main Control Flow (while-true loop)
  - Reference: spec.md FR-013 (continuous menu display until exit)
  - Reference: spec.md FR-015 (handle invalid selections gracefully)

- [ ] T040 Add todo_app.py top-level stub functions for interactive wrappers
  - Add function signatures (to be completed):
    * get_description() -> str
    * update_task_interactive() -> None
    * delete_task_interactive() -> None
    * toggle_task_status_interactive() -> None
  - Each function: "TODO: Implement in next tasks" with pass

- [ ] T041 [P] Create test for main menu loop exit functionality
  - Test: Simulate input "6" → verify loop exits cleanly
  - Test: Verify "Goodbye!" is printed
  - Reference: spec.md FR-013 (exit terminates application)

- [ ] T042 [P] Create test for main menu loop with invalid choice
  - Test: Simulate input "9" → verify displays error message
  - Test: Verify "Invalid choice. Please select 1-6." is printed
  - Reference: spec.md FR-015 (invalid menu selections)

**Checkpoint**: Application loop skeleton complete - integrates all features

---

## Phase 9: Input Validation and Error Handling Integration

**Purpose**: Complete interactive functions and integrate error handling

- [ ] T043 Implement get_description() -> str
  - Add to todo_app.py
  - Prompt: "Enter task description: "
  - Loop: While description is empty after strip(), show error and prompt again
  - Return: Valid description string
  - Reference: plan.md Input Contract - Description validation
  - Reference: spec.md FR-007 (description validation)

- [ ] T044 Implement update_task_interactive() -> None
  - Add to todo_app.py
  - Prompt: "Enter task ID: " → validate via validate_task_id_string()
  - If invalid: return (show error from validate function)
  - Prompt: "Enter new description: " → validate not empty
  - Call: update_task(tasks, task_id, new_description)
  - If True: print("Task updated successfully")
  - If False: print("Failed to update task")
  - Reference: plan.md Update Task (Option 3) flow

- [ ] T045 Implement delete_task_interactive() -> None
  - Add to todo_app.py
  - Prompt: "Enter task ID: " → validate via validate_task_id_string()
  - If invalid: return (show error)
  - Confirm: "Are you sure? (y/n): " → check for 'y' or 'Y'
  - If confirmed: delete_task(tasks, task_id)
  - If True: print("Task deleted successfully")
  - Reference: plan.md Delete Task (Option 4) flow

- [ ] T046 Implement toggle_task_status_interactive() -> None
  - Add to todo_app.py
  - Prompt: "Enter task ID: " → validate via validate_task_id_string()
  - If invalid: return (show error)
  - Call: toggle_task_status(tasks, task_id)
  - Store returned Task object
  - Print: f"Task status changed to: {task.status}"
  - Reference: plan.md Toggle Task Status (Option 5) flow

- [ ] T047 [P] Create integration test: Empty application → Add 5 tasks → View → Verify all displayed
  - Run main() programmatically with simulated inputs: "1", "Task 1", "1", "Task 2", ..., "2", "6"
  - Capture all output
  - Verify: All 5 "Task added successfully" messages appear
  - Verify: View shows all 5 tasks with correct IDs 1-5
  - Reference: End-to-end test per plan.md Integration Testing

- [ ] T048 [P] Create integration test: Add → Update → Delete → View → Verify final state
  - Simulate: Add task 1, Add task 2, Update task 1, Delete task 2, View, Exit
  - Capture output
  - Verify: Task 1 has updated description
  - Verify: Task 2 is not in view output
  - Verify: Only 1 task displayed

- [ ] T049 [P] Create test for error handling - invalid ID format
  - Test: Call validate_task_id_string("abc", tasks)
  - Verify: Returns None
  - Verify: No exception raised
  - Reference: plan.md Error Handling Strategy
  - Reference: spec.md FR-009 ("Invalid task ID. Please enter a number.")

- [ ] T050 [P] Create test for error handling - ID out of range
  - Create tasks list with 2 tasks
  - Test: validate_task_id_string("5", tasks)
  - Verify: Returns None (task 5 doesn't exist)
  - Reference: plan.md validate_task_id_string specification

**Checkpoint**: Full integration and error handling complete

---

## Phase 10: Final Polish & Quality Assurance

- [ ] T051 Add shebang line to todo_app.py for Linux/macOS (#!/usr/bin/env python3)
  - Reference: quickstart.md Option 2: Make Executable

- [ ] T052 Run pytest with coverage report
  - Execute: pytest tests/test_todo_app.py -v --cov=todo_app --cov-report=term-missing
  - Verify: Coverage >= 95% (per Phase I quality principles)
  - Verify: All tests pass

- [ ] T053 Manual test all user stories per spec.md scenarios
  - **Story 1 (Add)**: Test valid description (scenario 1) ✓, test empty description (scenario 2) ✓
  - **Story 2 (View)**: Test multiple tasks (scenario 1) ✓, test empty list (scenario 2) ✓
  - **Story 3 (Update)**: Test update with valid ID (scenario 1) ✓, test with non-existent ID (scenario 2) ✓
  - **Story 4 (Delete)**: Test delete one of three (scenario 1) ✓, test delete from empty (scenario 2) ✓, test delete with invalid ID format (scenario 3) ✓
  - **Story 5 (Toggle)**: Test toggle incomplete→complete (scenario 1) ✓, test toggle complete→incomplete (scenario 2) ✓, test toggle non-existent (scenario 3) ✓

- [ ] T054 Test edge cases from spec.md
  - Boundary: Add description with 1000 characters
  - Boundary: Add 10000 tasks (performance check) per plan.md Scale/Scope
  - Error: Try invalid menu: "7", "0", "abc"
  - Error: Try negative task ID: "-5"
  - State: Toggle same task multiple times
  - Reference: spec.md Edge Cases section

- [ ] T055 Verify compliance with Phase I specification
  - Check: FR-001 → display_menu() exists ✓
  - Check: FR-002 → add_task() exists, no external req, validates ✓
  - Check: FR-003 → view_tasks() displays formatted list ✓
  - Check: FR-004 → update_task() exists, validates ✓
  - Check: FR-005 → delete_task() exists ✓
  - Check: FR-006 → toggle_task_status() exists ✓
  - Check: FR-007 → description validation on add/update ✓
  - Check: FR-008 → ID validation in all operations ✓
  - Check: FR-009 → error messages appropriate ✓
  - Check: FR-010 → sequential IDs from 1, unique ✓
  - Check: FR-011 → in-memory storage only ✓
  - Check: FR-012 → single user ✓
  - Check: FR-013 → continuous menu loop until exit ✓
  - Check: FR-014 → "No tasks found" message ✓
  - Check: FR-015 → invalid menu selection handled ✓

- [ ] T056 Verify no future-phase features leaked
  - Check: No database imports ✓
  - Check: No file I/O operations ✓
  - Check: No authentication logic ✓
  - Check: No network/API calls ✓
  - Check: No external service imports ✓
  - Check: No references to Phase II, III, IV, V ✓

- [ ] T057 Update README.md with usage instructions and test validation
  - Document: How to run application
  - Document: How to run tests
  - Document: Expected output and behavior
  - Document: Phase I constraints and limitations
  - Reference: quickstart.md content
  - Include: Final test result summary (e.g., "95% coverage, 50 tests passing")

**Checkpoint**: Phase I implementation complete and validated

---

## Dependencies & Implementation Order

**Story Sequence (by priority)**:
1. US1: Add Task (P1) - Foundation, enables all other features
2. US2: View Tasks (P1) - Read capability, test what you create
3. US3: Update Task (P2) - Edit capability
4. US4: Delete Task (P1) - List management
5. US5: Toggle Status (P1) - Completion tracking

**Critical Path**: T004 → T005 → T006 → T007 → T008 → T009 → T010-017 (US1) → T018-021 (US2) → T022-026 (US3) → T027-031 (US4) → T032-036 (US5) → T037-050 (CLI integration) → T051-057 (Polish)

**Parallel Opportunities**:
- T010-T017: Tests for User Story 1 can run in parallel (no shared state)
- T018-T021: Tests for User Story 2 can run in parallel
- T022-T026: Tests for User Story 3 can run in parallel
- T027-T031: Tests for User Story 4 can run in parallel
- T032-T036: Tests for User Story 5 can run in parallel
- T041-T050: Integration tests can run in parallel (if using test fixtures)
- T052, T053, T054: Final QA checks can be parallel

**Dependencies**:
- Phase 2 (T004-T009) blocks ALL user stories
- US1 (T010-T017) MUST complete before US2 (US2 needs add functionality to test view)
- US1 (T010-T017) MUST complete before US3 (needs existing task to update)
- US1 (T010-T017) MUST complete before US4 (needs existing task to delete)
- US1 (T010-T017) MUST complete before US5 (needs existing task to toggle)

**MVP Scope (if needed for iteration)**:
- T001-T009 (Setup + Foundation)
- T010-T017 (User Story 1: Add - Basic CRUD)
- Deliverable: Can add tasks (stored in memory, no view yet)

**Full Phase I Scope**: All tasks T001-T057

---

## Total Task Count

- Setup Phase (Phase 1): 3 tasks
- Foundational Phase (Phase 2): 6 tasks
- User Story 1 - Add (Phase 3): 8 tasks (7 tests + 1 impl)
- User Story 2 - View (Phase 4): 4 tasks (3 tests + 1 impl)
- User Story 3 - Update (Phase 5): 5 tasks (4 tests + 1 impl)
- User Story 4 - Delete (Phase 6): 5 tasks (4 tests + 1 impl)
- User Story 5 - Toggle (Phase 7): 4 tasks (3 tests + 1 impl)
- CLI Integration (Phase 8): 6 tasks
- Validation & Error Handling (Phase 9): 5 tests + 4 impl = 9 tasks
- Final Polish (Phase 10): 7 tasks

**Total**: 57 tasks

**By Category**:
- Tests: 25 tasks
- Implementation: 19 tasks
- Setup/Setup: 6 tasks
- Polish/QA: 7 tasks

**By Phase**:
- Phase 1 (Setup): 3
- Phase 2 (Foundation): 6 (CRITICAL)
- Phase 3 (US1 - Add): 8
- Phase 4 (US2 - View): 4
- Phase 5 (US3 - Update): 5
- Phase 6 (US4 - Delete): 5
- Phase 7 (US5 - Toggle): 4
- Phase 8 (CLI Integration): 6
- Phase 9 (Validation): 9
- Phase 10 (Polish): 7
