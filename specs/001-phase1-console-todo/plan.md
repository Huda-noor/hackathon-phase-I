# Implementation Plan: Phase I - Console Todo Application (MVC Evolution)

**Branch**: `001-phase1-console-todo` | **Date**: 2025-01-28 | **Spec**: [spec.md](./spec.md)
**Input**: Feature specification from `/specs/001-phase1-console-todo/spec.md`

## Summary

**Primary Requirement**: Build an in-memory Python console application with menu-driven interface for basic todo task management (CRUD + toggle operations).

**Technical Approach**: Single-file Python application implementing clean MVC-inspired architecture with in-memory data storage, sequential ID generation, and comprehensive error handling. The application runs as an interactive loop with menu options for each operation.

## Technical Context

**Language/Version**: Python 3.11+ (per Phase I constitution)
**Primary Dependencies**: None - uses only Python standard library
**Storage**: In-memory Python data structures only (list/dictionary) - no database, file, or external storage per Phase I constraints
**Testing**: pytest for unit testing, pytest-cov for coverage (per Phase I technologies in constitution)
**Target Platform**: Linux/macOS/Windows terminal, Python 3.11+ runtime
**Project Type**: Single console application
**Performance Goals**: <100ms operation time per CRUD operation (well below SC-002 requirement of 1 second)
**Constraints**: Single user session, in-memory only, no external dependencies
**Scale/Scope**: Maximum 10,000 tasks in memory (reasonable upper bound for console usage)

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

✅ **Spec-Driven Development**: Specification defines WHAT (CRUD operations), plan defines HOW (single-file Python with MVC structure)

✅ **Agent Behavior Rules**:
- No feature invention: All features map directly to FR-001 through FR-015
- No future-phase leakage: Design uses only Python standard library (no FastAPI, SQLModel, Neon yet)
- No backward breaking: In-memory approach will be completely replaced in Phase II - fresh start

✅ **Phase Governance**:
- Phase I boundaries respected: No databases, files, authentication, web/API concepts
- No persistence: Tasks exist only in memory, lost on exit (per spec constraint FR-011)
- Single user: No multi-session or authentication concepts

✅ **Technology Constraints**:
- Backend: Python (standard library only) ✅
- Storage: In-memory ✅ (Phase I: no databases per constitution)
- No external services ✅
- No web frameworks ✅

✅ **Quality Principles**:
- Clean Architecture: MVC-inspired separation (Model: Task data, View: Console output, Controller: Input handling, though in single file)
- Testable Business Rules: Task validation, ID generation, error handling are independently testable

**Plan is compliant with Constitution v1.0.0**. No violations detected.

## Project Structure

### Documentation (this feature)

```text
specs/001-phase1-console-todo/
├── spec.md              # Feature specification (WHAT)
├── plan.md              # This file - implementation plan (HOW)
├── research.md          # Phase 0 output (technology decisions)
├── data-model.md        # Phase 1 output (Task entity details)
├── quickstart.md        # Phase 1 output (user guide)
└── tasks.md             # Phase 2 output - dependency-ordered tasks
```

### Source Code (repository root)

```text
# Single console application structure
todo_app.py                 # Main application entry point

tests/                      # Test suite
├── test_todo_app.py        # Unit tests for todo functionality
└── __init__.py

requirements.txt            # Development dependencies (pytest)
README.md                   # Feature documentation
```

**Structure Decision**: Single-file application (Option 1 from template) is chosen because:
- Phase I scope is intentionally minimal (in-memory, single user, console)
- Python standard library is sufficient (no external dependencies needed)
- One file provides clarity and simplicity for this learning/evolution phase
- Future phases will introduce multi-file structure with FastAPI, SQLModel, etc.
- Testing will be in separate test file to maintain separation

## Complexity Tracking

> **Fill ONLY if Constitution Check has violations that must be justified**

*Not applicable - no violations detected.*

## Phase 0: Research & Clarifications

**Research required**: None - all technical decisions are clear from Phase I specification and constitution

**Decisions documented in research.md**:

### Decision: Use Python Standard Library Only
**Rationale**: Phase I constitution mandates Python backend. For in-memory console application with no persistence needs, Python's built-in data structures (list, dict) and input/output functions are sufficient. No external dependencies needed.

**Alternatives considered**:
- Nothing! External libraries (click, rich) would violate Phase I "no external services" constraint
- JSON file storage (rejected: violates "no file storage" constraint FR-011)
- SQLite (rejected: violates "no databases" strict constraint)

### Decision: List-Based In-Memory Storage
**Rationale**: Python list provides O(1) append, O(n) search (acceptable for console app with <10k tasks). Simple to implement, clear semantics, easy iteration for display.

**Alternatives considered**:
- Dictionary mapping ID→Task (faster O(1) lookup, but sequential ID generation requires maintaining separate counter anyway. List is simpler for Phase I learning purpose.)
- Set (unsuitable: need order preservation for sequential IDs)

### Decision: Sequential Integer ID Generation
**Rationale**: Meets FR-010 requirement precisely. Simple counter starting at 1, incrementing for each new task. No need for UUIDs (no multi-instance concerns in single-user console app).

**Alternatives considered**:
- UUID4 (overkill for single session, harder for users to type)
- Random integers (not guaranteed unique, violates uniqueness requirement)

### Decision: Single-File Application Structure
**Rationale**: Phase I is learning/evolution phase. Single file provides maximum clarity for understanding the complete system. Future phases will naturally decompose into multiple files as complexity grows.

**Alternatives considered**:
- Multi-file MVC structure (premature for Phase I scope, adds organizational overhead without benefit)

### Decision: While-True Menu Loop with Try-Except Error Handling
**Rationale**: Standard pattern for interactive console applications. Try-except blocks around input parsing and task operations provide clean error handling per FR-014 and FR-015.

**Alternatives considered**:
- Recursive function calls (risk of recursion depth limits, less clear control flow)
- State machine pattern (overly complex for simple 7-option menu)

## Phase 1: Design & Contracts

### Data Model

From spec.md section "Key Entities":

**Task Entity**:
- ID: Integer, auto-incrementing from 1, unique, immutable, required
- Description: String, non-empty, user-editable, required
- Status: Enum with values "Incomplete" or "Complete", defaults to "Incomplete", required

**Implementation in Python** (captured in data-model.md):

```python
class Task:
    def __init__(self, id: int, description: str, status: str = "Incomplete"):
        self.id = id
        self.description = description
        self.status = status
```

**Storage Structure**:
```python
tasks: list[Task] = []  # In-memory list of Task objects
next_id: int = 1       # Counter for sequential ID generation
```

### User Interaction Flow

Based on spec.md FR-001: "System MUST provide an interactive command-line interface with numbered menu options"

**Main Menu Display** (continuous loop until exit):
```
=== Todo Application ===
1. Add Task
2. View Tasks
3. Update Task
4. Delete Task
5. Toggle Task Status
6. Exit

Enter your choice (1-6):
```

**Operation Flows** (per FR-002 through FR-006):

1. **Add Task (Option 1)**:
   - Prompt: "Enter task description: "
   - Validate: Not empty (per FR-007)
   - Create: Task(next_id, description, "Incomplete")
   - Append: tasks.append(new_task)
   - Increment: next_id += 1
   - Confirm: "Task added successfully with ID: {id}"

2. **View Tasks (Option 2)**:
   - Check: if not tasks (per FR-014)
   - If empty: Display "No tasks found"
   - If not empty: Loop through tasks and display formatted output
   - Format: "ID: {id} | Description: {desc} | Status: {status}"

3. **Update Task (Option 3)**:
   - Prompt: "Enter task ID: "
   - Validate: ID is integer and exists (per FR-008)
   - If invalid: Display error (per FR-009)
   - Prompt: "Enter new description: "
   - Validate: Not empty (per FR-007)
   - Update: task.description = new_description
   - Confirm: "Task updated successfully"

4. **Delete Task (Option 4)**:
   - Prompt: "Enter task ID: "
   - Validate: ID is integer and exists
   - Find: task in tasks list
   - Remove: tasks.remove(task)
   - Confirm: "Task deleted successfully"

5. **Toggle Task Status (Option 5)**:
   - Prompt: "Enter task ID: "
   - Validate: ID is integer and exists
   - Toggle: task.status = "Complete" if "Incomplete" else "Incomplete"
   - Confirm: "Task status changed to: {new_status}"

6. **Exit (Option 6)**:
   - Display: "Goodbye!"
   - Break: from main loop (per FR-013)

**Invalid Input Handling** (per FR-014, FR-015):

- Menu selection not 1-6:
  - Display: "Invalid choice. Please select 1-6."

- Task ID not integer:
  - Try-except ValueError
  - Display: "Invalid task ID. Please enter a number."

- Task ID not found:
  - Display: "Task not found. Please check the ID and try again."

- Empty description on add/update:
  - After strip(): if not description:
  - Display: "Description cannot be empty. Please enter a valid description."

### Function/Module Structure

**Single file: todo_app.py**

```python
def display_menu() -> None:
    """Display main menu options per FR-001"""
    pass

def add_task(tasks: list, next_id: int) -> tuple[int, bool]:
    """
    Add new task to list.
    Returns: (next_id, success) per FR-002, FR-007
    """
    pass

def view_tasks(tasks: list) -> None:
    """Display all tasks per FR-003, FR-014"""
    pass

def update_task(tasks: list) -> bool:
    """
    Update task description.
    Returns: success per FR-004, FR-008
    """
    pass

def delete_task(tasks: list) -> bool:
    """
    Delete task from list.
    Returns: success per FR-005, FR-008
    """
    pass

def toggle_task_status(tasks: list) -> bool:
    """
    Toggle task completion status.
    Returns: success per FR-006, FR-008
    """
    pass

def validate_task_id(tasks: list, task_id: str) -> int | None:
    """
    Validate task ID exists.
    Returns: task_id as int or None per FR-008, FR-009
    """
    pass

def main() -> None:
    """Main application loop per FR-001, FR-013"""
    pass

if __name__ == "__main__":
    main()
```

### Input/Output Contract (CLI Interface)

**Input Contract** - Menu Selection:
- Input: Single digit (1-6) followed by Enter
- Valid: 1, 2, 3, 4, 5, 6
- Invalid: Any other character, multiple characters, non-digits
- Behavior: Invalid input displays error, returns to menu

**Input Contract** - Task Description:
- Input: String terminated by Enter
- Valid: Any non-empty string after strip()
- Invalid: Empty string or whitespace-only
- Behavior: Error message, prompt again

**Input Contract** - Task ID:
- Input: String representation of integer
- Valid: Integer that exists in tasks list
- Invalid: Non-integer, integer not in list
- Behavior: Error message with specific reason

**Output Contract** - Task Display Format:
```
=== Todo Application ===
1. Add Task
2. View Tasks
3. Update Task
4. Delete Task
5. Toggle Task Status
6. Exit

ID: 1 | Description: Buy groceries | Status: Incomplete
ID: 2 | Description: Finish report | Status: Complete
ID: 3 | Description: Call mom | Status: Incomplete
```

**Output Contract** - Success Messages:
- "Task added successfully with ID: {id}"
- "Task updated successfully"
- "Task deleted successfully"
- "Task status changed to: {status}"

**Output Contract** - Error Messages:
- "Invalid choice. Please select 1-6."
- "Description cannot be empty. Please enter a valid description."
- "Invalid task ID. Please enter a number."
- "Task not found. Please check the ID and try again."
- "No tasks found"

### Error Handling Strategy

**Input Validation** (Preventive):
1. **Menu Selection**: while choice not in ['1','2','3','4','5','6']: show error
2. **Task ID Input**: Try-except ValueError around int() conversion
3. **Task ID Existence**: Check if task_id <= len(tasks) (for sequential IDs)
4. **Description Input**: while not description.strip(): show error

**Runtime Error Handling** (Per FR-009, FR-014, FR-015):
- ZeroDivisionError: Not applicable (no division in todo operations)
- IndexError: Cannot occur with task ID validation logic
- KeyError: Not applicable (using list index access, not dict keys)
- ValueError: Caught and handled for invalid integers
- General Exception: Top-level try-except in main() to catch unexpected errors with message "An unexpected error occurred: {error}"

**User Recovery**:
- All errors return to main menu (no crashes)
- Clear error messages explain the problem
- User can retry immediately without losing data
- Invalid operations (e.g., delete on empty list) provide informative feedback

### State Management

**Application State**:
```python
tasks: list[Task]     # Current task collection
next_id: int          # Next available sequential ID
running: bool = True  # Main loop control
```

**State Transitions**:
- Initial: tasks = [], next_id = 1
- Add: tasks.append(new_task), next_id += 1
- Update: tasks[index].description = new_value (in-place modification)
- Delete: tasks.remove(task) (list mutation)
- Toggle: tasks[index].status = new_status (in-place modification)
- Termination: running = False (loop exits)

**No persistence**: All state lost when application terminates (per FR-011 constraint)

### Testing Strategy

**Unit Tests** (test_todo_app.py):

1. **Task Creation Tests**:
   - test_add_task_success: Valid description adds task, returns incremented next_id
   - test_add_task_empty_description: Empty input rejected, shows error, task not added
   - test_add_task_whitespace_only: Whitespace-only description rejected

2. **Task Retrieval Tests**:
   - test_view_tasks_with_tasks: Multiple tasks displayed in correct format
   - test_view_tasks_empty: Empty list shows "No tasks found"
   - test_view_tasks_format: Output format matches specification

3. **Task Update Tests**:
   - test_update_task_success: Valid ID and description updates task
   - test_update_task_invalid_id: Non-existent ID shows error, task unchanged
   - test_update_task_invalid_id_format: Non-integer ID shows error
   - test_update_task_empty_description: Empty update rejected

4. **Task Deletion Tests**:
   - test_delete_task_success: Task removed from list
   - test_delete_task_invalid_id: Non-existent ID shows error
   - test_delete_task_from_empty_list: Empty list deletion shows error
   - test_delete_task_invalid_id_format: Non-integer ID rejected

5. **Status Toggle Tests**:
   - test_toggle_incomplete_to_complete: Status changes correctly
   - test_toggle_complete_to_incomplete: Status reverses correctly
   - test_toggle_invalid_id: Non-existent ID shows error
   - test_toggle_multiple_times: Multiple toggles cycle correctly

6. **ID Generation Tests**:
   - test_id_sequential: IDs increase by 1 for each add
   - test_id_starts_at_one: First task has ID = 1
   - test_id_unique: All assigned IDs are unique

7. **Menu Tests**:
   - test_display_menu_format: Menu displays correctly
   - test_menu_loop_exits: Exit choice breaks loop

8. **Error Handling Tests**:
   - test_invalid_menu_choice: Invalid choice shows error, returns to menu
   - test_unexpected_exception: Unexpected errors caught gracefully

**Test Independence**: Each test sets up fresh state (new task list) to ensure isolation

**Coverage Target**: 95%+ (per Phase I quality principles)

### Performance Considerations

**Complexity Analysis**:
- Add Task: O(1) - append to list
- View Tasks: O(n) - iterate all tasks (necessary for display)
- Update Task: O(n) - find by ID (could optimize to O(1) with dict, but list is simpler for 10k tasks)
- Delete Task: O(n) - find and remove
- Toggle Status: O(n) - find by ID

**Memory Constraints** (per Scale/Scope = 10,000 tasks):
- Each Task object: ~100-200 bytes (ID int + description str + status str)
- 10,000 tasks: ~1-2 MB memory
- Well within modern system limits (no concerns)

**Response Time** (per SC-002 requirement: <1 second):
- All operations complete in microseconds even with 10k tasks
- Well below 1 second requirement

### Limitations & Known Issues

**By Design** (Phase I Scope):
- No persistence: Data lost on exit (per spec constraint FR-011)
- Single user: No concurrent access handling
- No search/filter: All tasks displayed always
- Sequential ID reuse: IDs only reset on restart (tasks list grows indefinitely until exit)
- Command-line only: No GUI or web interface

**Potential User Experience Issues**:
- With hundreds of tasks, display becomes verbose
- Task IDs become difficult to remember with many tasks
- No undo for accidental deletions
- No confirmation prompts before deletion (could add per FR-003, but not required)

**Out of Scope for Phase I**:
- Task prioritization
- Due dates
- Categories/categorization
- Search/Filtering
- Sorting by criteria
- Bulk operations
- Undo/redo
- Task history
- Export/Import
