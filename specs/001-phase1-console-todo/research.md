# Phase I Research & Technical Decisions

**Feature**: Phase I - Console Todo Application
**Date**: 2025-01-28
**Purpose**: Document all technical decisions with rationale

## Decision: Use Python Standard Library Only

**What**: Implement entire application using only Python 3.11+ built-in features. No external dependencies.

**Rationale**:
- Phase I constitution restricts to Python backend with no external services
- All requirements (CRUD operations, in-memory storage, CLI) can be met with built-ins
- Simplified deployment: no package installation needed
- Reduced complexity: fewer dependencies to manage

**Implementation**:
- Use built-in data structures: `list` for task collection, custom `Task` class for entities
- Use built-in I/O: `input()` and `print()` for CLI interaction
- Use built-in exceptions: `ValueError` for validation errors
- No imports beyond standard library

**Alternatives considered**:
- `rich` library for better CLI formatting - rejected: external dependency violates Phase I constraints
- `click` for CLI framework - rejected: external dependency
- `pydantic` for validation - rejected: external dependency (will be used in Phase II)

---

## Decision: List-Based In-Memory Storage

**What**: Store tasks in a Python list (`tasks: list[Task]`) with sequential ID counter.

**Rationale**:
- Simplicity: List is most straightforward Python data structure
- Natural ordering: Maintains creation order for display
- Direct mapping to display: `for task in tasks` iterates in display order
- Sufficient performance: O(n) operations acceptable for console app with <10k tasks
- Meets specification FR-011 (in-memory only, no persistence)

**Implementation**:
```python
tasks: list[Task] = []  # All task objects
next_id: int = 1        # Counter for sequential ID generation
```

**Operations**:
- Add: `tasks.append(new_task)` - O(1) amortized
- View: `for task in tasks:` - O(n) iteration
- Update: Find by ID, modify in place - O(n)
- Delete: `tasks.remove(task)` - O(n)
- Toggle: Find by ID, modify status - O(n)

**Alternatives considered**:
- Dictionary mapping ID→Task (e.g., `tasks: dict[int, Task]`) - rejected: While O(1) lookup is better, we need sequential ID generation anyway, and list is simpler conceptually for Phase I learning. Plus dictionary doesn't maintain creation order naturally (though Python 3.7+ does).

**Trade-offs**:
- O(n) find operations acceptable for interactive console usage
- List maintains insertion order automatically
- Sequential scanning of list is simple to implement and understand
- For Phase I scale (<10k tasks), performance is not a concern

---

## Decision: Sequential Integer ID Generation

**What**: Assign task IDs as sequential integers starting at 1, incrementing for each new task.

**Rationale**:
- Matches specification FR-010 exactly: "sequential IDs starting from 1"
- User-friendly: Easy to remember and type small integers
- Simple implementation: Maintain `next_id` counter, increment after each add
- Guaranteed unique within session
- No external ID generation service needed (no network calls)

**Implementation**:
```python
next_id: int = 1  # Initialize before main loop

# When adding task:
new_task = Task(id=next_id, description=description, status="Incomplete")
tasks.append(new_task)
next_id += 1  # Increment for next task
```

**Characteristics**:
- IDs are unique within a session
- IDs are not reused (even after deletion) - simpler, per spec FR-010
- ID space starts fresh on each application restart
- Maximum ID equals number of tasks created in session

**Alternatives considered**:
- UUID4: Unique across restarts, but 36-character string is hard for users to type in console
- Random integers: Not guaranteed unique, requires collision checking
- Hash of description: Not unique if descriptions repeat

**Trade-offs**:
- IDs grow indefinitely within session (not reused) - simple, predictable
- With many deletions, ID numbers may appear "sparse" - acceptable for Phase I
- No persistence means ID counter resets anyway - fine for single session

---

## Decision: While-True Menu Loop Architecture

**What**: Implement main application flow as `while True` loop that displays menu, accepts input, performs action, and repeats until exit is chosen.

**Rationale**:
- Standard pattern for interactive console applications
- Clear control flow: easy to understand and maintain
- Natural fit for menu-driven interface specified in FR-001
- Try-except blocks integrate cleanly within loop
- Simple termination: `break` statement on exit choice

**Implementation sketch**:
```python
def main():
    tasks: list[Task] = []
    next_id: int = 1
    running: bool = True

    while running:
        display_menu()
        try:
            choice = input("Enter your choice (1-6): ").strip()

            if choice == '1':
                next_id = add_task(tasks, next_id)
            elif choice == '2':
                view_tasks(tasks)
            elif choice == '3':
                update_task(tasks)
            elif choice == '4':
                delete_task(tasks)
            elif choice == '5':
                toggle_task_status(tasks)
            elif choice == '6':
                running = False
                print("Goodbye!")
            else:
                print("Invalid choice. Please select 1-6.")
        except Exception as e:
            print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    main()
```

**Control Flow**:
1. Initialize data structures
2. Enter infinite loop
3. Display menu
4. Get user input
5. Validate input
6. Perform operation (or show error)
7. Loop back to step 3
8. On exit choice: break loop, terminate

**Error handling**:
- All validation happens inside loop with try-except
- On error: display message, continue to next iteration
- User can retry immediately
- No crashes or unhandled exceptions

**Per specification FR-013**: "System MUST display the main menu continuously until user explicitly chooses to exit"

**Per specification FR-015**: "System MUST handle invalid menu selections gracefully with error messages"

**Alternatives considered**:
- Recursive function calls: `main()` calls itself for each iteration - rejected: depth limits, less clear, harder to exit cleanly
- State machine pattern: Define states (MENU, ADDING, VIEWING, etc.) and transitions - rejected: Overly complex for simple 7-option menu, adds unnecessary indirection
- Event-driven with callbacks: Map menu choices to functions - rejected: Actually similar structure but adds callback registry complexity

---

## Decision: Try-Except Error Handling Pattern

**What**: Wrap potentially error-prone operations (input parsing, ID validation, task operations) in try-except blocks to catch and handle exceptions gracefully.

**Rationale**:
- Prevents application crashes from unexpected input
- Provides opportunity to display user-friendly error messages (per FR-009)
- Allows user to retry rather than restart application
- Pythonic pattern for error handling
- Works naturally with the while-true loop structure

**Implementation locations**:

1. **Main loop outer wrapper**:
   ```python
   try:
       choice = input("Enter choice: ")
       # process choice
   except Exception as e:
       print(f"An unexpected error occurred: {e}")
       continue  # Return to menu
   ```

2. **ID parsing wrapper**:
   ```python
   try:
       task_id = int(user_input)
   except ValueError:
       print("Invalid task ID. Please enter a number.")
       return False
   ```

3. **Task operation validation**:
   ```python
   if task_id < 1 or task_id > len(tasks):
       print("Task not found.")
       return False
   ```

**Error categories handled**:
- **ValueError**: Raised by int() when parsing invalid input
- **IndexError**: Would occur if accessing invalid list index (prevented by validation)
- **General exceptions**: Catch-all for unexpected errors

**User experience**:
- Clear error messages: "Description cannot be empty" (not "ValidationError: FR-007 violated")
- Immediate retry: After error, user returns to same menu prompt
- No data loss: In-memory state preserved through errors

**Per specification FR-009**: "System MUST display appropriate error messages for invalid user input"

**Per specification FR-014**: "System MUST display a 'No tasks found' message when viewing an empty task list"

**Per specification FR-015**: "System MUST handle invalid menu selections gracefully with error messages"

**Alternatives considered**:
- EAFP (Easier to Ask for Forgiveness than Permission): More Pythonic, but for input validation, explicit checks are clearer
- LBYL (Look Before You Leap): Explicit validation before operations - we do this too (e.g., checking if ID exists)
- Assertions: Not for production error handling (debugging only)
- Custom exception classes: Overkill for Phase I, ValueError is sufficient

**Trade-offs**:
- Try-except has minimal performance overhead (irrelevant for interactive app)
- Clear separation of happy path (try block) from error handling (except blocks)
- Allows centralized error handling in main loop

---

## Decision: Single-File Application Structure

**What**: Implement entire Phase I application in single file (todo_app.py) with function-level separation of concerns.

**Rationale**:
- Matches Phase I scope: minimal features, simple structure
- Maximum clarity: Single file shows complete system at a glance
- Evolution narrative: Future phases will naturally decompose into multiple files
- Simpler file management: No imports, no package structure needed
- Development velocity: Begin coding immediately without project structure setup

**Structure within single file**:
```python
def get_menu_choice() -> str:  # View-like: Display and input
    pass

def add_task(tasks: list, next_id: int) -> int:  # Controller + Model
    pass

def view_tasks(tasks: list) -> None:  # View: Output only
    pass

def update_task(tasks: list) -> bool:  # Controller + Model
    pass

def delete_task(tasks: list) -> bool:  # Controller + Model
    pass

def toggle_task_status(tasks: list) -> bool:  # Controller + Model
    pass

def validate_task_id(tasks: list, input_str: str) -> int | None:
    pass

def main() -> None:  # Main orchestration
    pass

if __name__ == "__main__":
    main()
```

**Separation of concerns within single file**:
- View functions: Display output to console (`display_menu`, `view_tasks`)
- Controller functions: Process user input and orchestrate operations (`main`, `get_menu_choice`)
- Model functions/structures: `Task` class represents entity, data stored in list
- Validation functions: `validate_task_id` checks input

**Per Phase I specification**: "In-memory Python console application, single user, no persistence"
**Per Phase I requirements**: All CRUD operations are function-based for clean separation

**Alternatives considered**:
- Multi-file MVC: `models/task.py`, `controllers/todo_controller.py`, `views/cli_view.py` - rejected: Premature for Phase I scope, adds import overhead and file navigation
- Class-based design: Single TodoApp class with methods - rejected: Object-oriented overhead unnecessary, functional approach is clearer for this use case
- Package structure: `todo/` package with `__init__.py`, modules - rejected: Overcomplicates Phase I, single file is educational

**Trade-offs**:
- Single file can grow lengthy (but Phase I is small)
- Harder to parallelize development (but Phase I is person-month scale)
- Less clear boundaries (but functions with clear names provide structure)

---

## Decision: Testing with pytest and pytest-cov

**What**: Use pytest for unit testing and pytest-cov for coverage measurement.

**Rationale**:
- Per Phase I constitution: "Testing: pytest, pytest-asyncio, pytest-cov"
- pytest is standard for Python testing
- pytest-cov integrates seamlessly for coverage reporting
- Fixtures allow clean test isolation
- Parameterized tests reduce test code duplication
- Provides foundation for Phase II+ testing infrastructure

**Test structure** (separate file):
```python
# tests/test_todo_app.py
import pytest
from todo_app import Task, add_task, view_tasks, update_task, delete_task, toggle_task_status

def test_add_task_success():
    """Test successful task addition"""
    tasks = []
    next_id = add_task(tasks, 1, "Test task")
    assert next_id == 2
    assert len(tasks) == 1
    assert tasks[0].description == "Test task"

def test_add_task_empty_description():
    """Test rejection of empty description"""
    tasks = []
    next_id = add_task(tasks, 1, "   ")  # Whitespace only
    assert next_id == 1  # ID not incremented
    assert len(tasks) == 0  # Task not added
```

**Coverage goal**: 95%+ per Phase I quality principles

**Test categories** (from plan.md):
- Task creation tests
- Task retrieval tests
- Task update tests
- Task deletion tests
- Status toggle tests
- ID generation tests
- Menu tests
- Error handling tests

**Per Phase I success criteria SC-003**: "100% success rate during testing"

**Alternatives considered**:
- unittest (built-in): Verboser syntax, less ergonomic, fewer plugins
- doctests: Not suitable for comprehensive test suite
- no testing framework (just assert statements): Poor reporting, no fixtures, no parameterized tests

**Trade-offs**:
- External dependency (pytest) - acceptable per Phase I constitution
- Adds setup overhead (requirements.txt, CI) - but testing is mandatory per quality principles
- More test code than implementation code (common in well-tested systems)

---

## Summary Table

| Decision | What | Rationale | Alternatives Rejected |
|----------|------|-----------|----------------------|
| Standard Library Only | No external dependencies | Phase I constraints, simplicity | click, rich, pydantic |
| List Storage | Python list for tasks | Natural ordering, simplicity | dict mapping, set |
| Sequential IDs | Integers starting at 1 | Spec requirement, user-friendly | UUID4, random int |
| While-True Loop | Menu loop architecture | Standard pattern, clear flow | Recursion, state machine |
| Try-Except | Error handling | Graceful failures, user recovery | EAFP only, assertions |
| Single File | todo_app.py only | Phase I scope, clarity | Multi-file MVC, package |
| pytest | Testing framework | Standard, coverage, fixtures | unittest, doctests |

## Research Status

**Phase 0 complete** ✅

**Clarifications resolved**: None - all technical decisions clear from specification and constitution

**Next**: Proceed to Phase 1 design documentation (data-model.md, quickstart.md)
