# Phase I Data Model & Class Design

**Feature**: Phase I - Console Todo Application
**Date**: 2025-01-28

## Overview

This document defines the data structures and class design for the in-memory todo console application, derived from the Phase I specification and implementation plan.

## Primary Data Structure

### Task Entity

Per specification section "Key Entities":
- Represents a todo item in the system
- Implements FR-002 through FR-006 for task operations

**Class Definition**:

```python
class Task:
    """
    Represents a todo task with ID, description, and completion status.

    Attributes:
        id (int): Unique sequential identifier (auto-incrementing, immutable)
        description (str): Text description of the task (non-empty, user-editable)
        status (str): Completion status - either "Incomplete" or "Complete" (default: Incomplete)
    """

    def __init__(self, id: int, description: str, status: str = "Incomplete"):
        """
        Initialize a new Task.

        Args:
            id (int): Unique sequential identifier
            description (str): Task description (must be non-empty)
            status (str, optional): "Incomplete" or "Complete". Defaults to "Incomplete".

        Raises:
            ValueError: If description is empty after strip()
            ValueError: If status is not "Incomplete" or "Complete"
            TypeError: If id is not an integer
        """
        if not isinstance(id, int):
            raise TypeError("Task ID must be an integer")
        if id < 1:
            raise ValueError("Task ID must be positive")
        if not description or not description.strip():
            raise ValueError("Task description cannot be empty")
        if status not in ["Incomplete", "Complete"]:
            raise ValueError("Status must be 'Incomplete' or 'Complete'")

        self.id = id
        self.description = description.strip()
        self.status = status

    def update_description(self, new_description: str) -> None:
        """
        Update task description.

        Args:
            new_description (str): New description text

        Raises:
            ValueError: If new_description is empty after strip()
        """
        if not new_description or not new_description.strip():
            raise ValueError("Description cannot be empty")
        self.description = new_description.strip()

    def toggle_status(self) -> str:
        """
        Toggle between Incomplete and Complete status.

        Returns:
            str: New status after toggle ("Complete" or "Incomplete")
        """
        self.status = "Complete" if self.status == "Incomplete" else "Incomplete"
        return self.status

    def mark_complete(self) -> None:
        """Mark task as complete."""
        self.status = "Complete"

    def mark_incomplete(self) -> None:
        """Mark task as incomplete."""
        self.status = "Incomplete"

    def __repr__(self) -> str:
        """Return formatted string representation for debugging."""
        return f"Task(id={self.id}, description='{self.description}', status='{self.status}')"

    def __str__(self) -> str:
        """Return user-facing display string."""
        return f"ID: {self.id} | Description: {self.description} | Status: {self.status}"
```

## Task Collection Management

### In-Memory Storage

```python
# Application state stored in module-level variables
tasks: list[Task] = []         # The task collection (in-memory only)
next_id: int = 1               # Counter for sequential ID generation (per FR-010)
```

**Type Information**:
- `tasks` is a list containing Task objects
- Type hint: `list[Task]` for clarity and IDE support
- Initial state: empty list `[]`

**ID Management**:
- `next_id` tracks the next available sequential ID
- Starts at 1 per specification FR-010
- Increments after each successful task addition
- Never decreases (IDs not reused) per implementation decision

### Task Collection Operations

```python
def add_task(tasks: list[Task], description: str, next_id: int) -> tuple[int, Task]:
    """
    Create a new task and add it to the collection.

    Args:
        tasks (list[Task]): The task collection
        description (str): Task description
        next_id (int): The next available ID

    Returns:
        tuple[int, Task]: (incremented_next_id, new_task)

    Raises:
        ValueError: If description is empty
    """
    if not description or not description.strip():
        raise ValueError("Description cannot be empty")

    new_task = Task(id=next_id, description=description)
    tasks.append(new_task)
    return (next_id + 1, new_task)
```

```python
def find_task_by_id(tasks: list[Task], task_id: int) -> Task | None:
    """
    Find a task by its ID.

    Args:
        tasks (list[Task]): The task collection
        task_id (int): ID to search for

    Returns:
        Task | None: Found task or None if not found

    Performance: O(n) - iterates through list
    """
    for task in tasks:
        if task.id == task_id:
            return task
    return None
```

```python
def update_task(tasks: list[Task], task_id: int, new_description: str) -> bool:
    """
    Update task description.

    Args:
        tasks (list[Task]): The task collection
        task_id (int): ID of task to update
        new_description (str): New description text

    Returns:
        bool: True if updated successfully, False if task not found or description invalid
    """
    task = find_task_by_id(tasks, task_id)
    if not task:
        return False

    try:
        task.update_description(new_description)
        return True
    except ValueError:
        return False
```

## Validation Requirements

### Input Validation (Per Specification FR-007, FR-008, FR-009)

**Task Description Validation**:
- Must not be empty after `strip()` operation
- Minimum length: 1 character (non-whitespace)
- Maximum length: Not specified (use reasonable limit: 1000 characters)
- Validation function: `validate_description(description: str) -> bool`

**Task ID Validation**:
- Must be integer
- Must be positive (>= 1)
- Must refer to existing task (exists in collection)
- Validation function: `validate_task_id(tasks: list[Task], input_str: str) -> int | None`

**Menu Choice Validation**:
- Must be one of: '1', '2', '3', '4', '5', '6'
- Case: Menu options are single digits (strings)
- Invalid choice displays error and returns to menu (FR-015)

## Data Integrity Rules

**ID Immutability** (Per FR-010 - "immutable"):
- Task ID cannot be changed after creation
- Enforced by: No setter for `id` attribute, private by convention

**Uniqueness Constraint**:
- All task IDs must be unique within session
- Enforced by: Using `find_task_by_id()` before operations, sequential generation prevents duplicates

**Status Domain**:
- Status must be either "Incomplete" or "Complete" (per FR-006)
- Enforced by: `status in ["Incomplete", "Complete"]` check in Task.__init__
- Initial value: "Incomplete" (default parameter)

**Description Non-Empty**:
- Description must not be empty string or whitespace only (per FR-007)
- Enforced by: Validation in Task.__init__ and update_description()
- Strip() removes leading/trailing whitespace

## State Transitions

**Task Lifecycle**:

1. **Created**: Task(id=n, description="text", status="Incomplete")
   - T0: `tasks = []`, ID counter = 1
   - ADD operation: Call add_task()
   - Result: Task added to collection, ID counter incremented

2. **Updated**: Task(description changes)
   - T1: Task exists in collection
   - UPDATE operation: Call update_task()
   - Result: `task.description` updated to new value

3. **Status Toggled**: Task(status alternates)
   - Task exists in collection
   - TOGGLE operation: Call toggle_task_status()
   - Result: "Incomplete" <-> "Complete" alternation

4. **Deleted**: Task removed from collection
   - Task exists in collection
   - DELETE operation: Call delete_task()
   - Result: Task removed from list, ID not reused

**No Persistence** (Per FR-011):
- All state disappears when application terminates
- No save/load mechanism
- Fresh state on each application start

## Memory Management

**Objects**:
- Task objects held in `tasks` list with references
- When deleted: `tasks.remove(task)` removes reference
- Python garbage collector reclaims memory when reference count drops to 0

**Memory Estimation**:
- Task object overhead: ~56 bytes (object header)
- ID (int): ~28 bytes
- Status (str): ~49 bytes (object overhead + "Incomplete" / "Complete")
- Description (str): 49 bytes + length × 1 byte (ASCII)
- Average task (50 char description): ~200 bytes
- 10,000 tasks: ~2 MB (well within limits)

**Cleanup on Exit**:
- No explicit cleanup needed (no external resources)
- Python interpreter exits, memory automatically freed

## Constraints and Limitations

**Phase I Scope (Per Spec)**:
- No persistence: No file, database, or external storage
- Single user: No multi-session or concurrent access
- In-memory only: Data lost on application exit
- No advanced features: No categories, priorities, due dates, search, sort, filter

**Performance Boundaries**:
- Scale: Designed for up to 10,000 tasks (per plan.md)
- Operations: O(n) find operations acceptable for interactive console use
- No optimization for large datasets (not needed in Phase I)

**Data Model Completeness**:
- Meets all specification requirements (FR-002 through FR-015)
- Task entity fully defined per "Key Entities" section
- No schema migrations (Phase I: no persistence)

## Comparison to Future Phases

**Phase I (Current)**:
- Single Task entity with 3 attributes
- In-memory Python list storage
- No relationships or associations
- No persistence

**Phase II (Next)**:
- Same Task entity structure
- SQLite/Neon PostgreSQL persistence
- SQLModel integration
- User entity (for authentication)
- Task-User relationship (many-to-one)

**Phase III (Future)**:
- Multiple services (tasks, users, notifications)
- Event-driven architecture
- Kafka message streaming
- Separate task collections per service

**Phase IV-V (Future)**:
- Distributed data across Kubernetes pods
- Dapr state management
- Potential task sharding by user
- Event sourcing patterns

---

## Testability

**Unit Testing**:
- Task class: Can instantiate, update, toggle independently
- Collection functions: add_task, find_task_by_id, update_task, delete_task, toggle_task_status accept list parameters, easy to test
- State isolation: Each test creates fresh task list

**Test Scenarios**:
- Valid task creation with description
- Invalid task creation (empty description)
- Task status toggle (incomplete → complete → incomplete)
- Task update with valid/invalid description
- Find task by ID (exists, doesn't exist)
- Edge cases: maximum ID, None inputs

**Integration Testing**:
- Full CRUD operations (create → read → update → delete)
- ID generation sequencing (1, 2, 3, ...)
- State persistence across operations (in memory)
