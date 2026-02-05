# Phase I Todo Console Application - Quick Start Guide

**Version**: 1.0.0 - Phase I (In-Memory Console)
**Last Updated**: 2025-01-28

This guide helps you get started with the Phase I todo console application, understand its features, and use it effectively.

## Overview

The Phase I todo application is a simple, in-memory task management tool that runs in your terminal. It's designed as the first step in the Evolution of Todo project, demonstrating core CRUD (Create, Read, Update, Delete) and task completion tracking functionality without external dependencies.

### Key Features

- ✅ Interactive menu-driven interface
- ✅ Add new tasks with descriptions
- ✅ View all tasks in a formatted list
- ✅ Edit task descriptions
- ✅ Delete unwanted tasks
- ✅ Mark tasks complete/incomplete
- ✅ Clear error messages and validation

### Constraints (By Design)

- ⚠️ **No persistence**: Tasks are lost when you close the application
- ⚠️ **Single user**: One session at a time
- ⚠️ **In-memory only**: No files or databases
- ⚠️ **Console-only**: Terminal-based, no web interface

## Prerequisites

**Required**:
- Python 3.11 or higher installed on your system
- Terminal/command prompt access

**Optional (for development)**:
- pytest (for running tests)
- pytest-cov (for coverage reports)

Verify Python version:
```bash
python --version  # Should show 3.11.0 or higher
```

## Installation

### Option 1: Direct Python File (Recommended for Phase I)

1. **Navigate to project directory**:
   ```bash
   cd /path/to/evolution-todo-phase1
   ```

2. **Run directly**:
   ```bash
   python todo_app.py
   ```

### Option 2: Make Executable (Linux/macOS)

1. **Add shebang to top of todo_app.py**:
   ```python
   #!/usr/bin/env python3
   ```

2. **Make executable**:
   ```bash
   chmod +x todo_app.py
   ```

3. **Run**:
   ```bash
   ./todo_app.py
   ```

### Option 3: Development Environment

1. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Run**:
   ```bash
   python todo_app.py
   ```

3. **Run tests**:
   ```bash
   pytest tests/ -v --cov=todo_app --cov-report=term-missing
   ```

## How to Use

### Starting the Application

```bash
$ python todo_app.py

=== Todo Application ===
1. Add Task
2. View Tasks
3. Update Task
4. Delete Task
5. Toggle Task Status
6. Exit

Enter your choice (1-6):
```

### Basic Workflow Example

Here's a complete example demonstrating all core features:

```bash
$ python todo_app.py

=== Todo Application ===
1. Add Task
2. View Tasks
3. Update Task
4. Delete Task
5. Toggle Task Status
6. Exit

Enter your choice (1-6): 1
Enter task description: Buy groceries
Task added successfully with ID: 1

=== Todo Application ===
1. Add Task
2. View Tasks
3. Update Task
4. Delete Task
5. Toggle Task Status
6. Exit

Enter your choice (1-6): 1
Enter task description: Finish project report
Task added successfully with ID: 2

=== Todo Application ===
1. Add Task
2. View Tasks
3. Update Task
4. Delete Task
5. Toggle Task Status
6. Exit

Enter your choice (1-6): 2

ID: 1 | Description: Buy groceries | Status: Incomplete
ID: 2 | Description: Finish project report | Status: Incomplete

=== Todo Application ===
1. Add Task
2. View Tasks
3. Update Task
4. Delete Task
5. Toggle Task Status
6. Exit

Enter your choice (1-6): 5
Enter task ID: 1
Task status changed to: Complete

=== Todo Application ===
1. Add Task
2. View Tasks
3. Update Task
4. Delete Task
5. Toggle Task Status
6. Exit

Enter your choice (1-6): 2

ID: 1 | Description: Buy groceries | Status: Complete
ID: 2 | Description: Finish project report | Status: Incomplete

=== Todo Application ===
1. Add Task
2. View Tasks
3. Update Task
4. Delete Task
5. Toggle Task Status
6. Exit

Enter your choice (1-6): 3
Enter task ID: 2
Enter new description: Finish project report and email to team
Task updated successfully

=== Todo Application ===
1. Add Task
2. View Tasks
3. Update Task
4. Delete Task
5. Toggle Task Status
6. Exit

Enter your choice (1-6): 4
Enter task ID: 1  # Once complete, remove it
Task deleted successfully

=== Todo Application ===
1. Add Task
2. View Tasks
3. Update Task
4. Delete Task
5. Toggle Task Status
6. Exit

Enter your choice (1-6): 6
Goodbye!
```

### Feature Details

#### 1. Add Task

**What it does**: Creates a new todo item

**How to use**:
1. Select option **1** from main menu
2. Type your task description (anything goes!)
3. Press Enter
4. See confirmation with assigned task ID

**Example**:
```
Enter your choice (1-6): 1
Enter task description: Review pull requests
Task added successfully with ID: 3
```

**Rules**:
- Description cannot be empty (you'll get an error)
- Leading/trailing spaces are automatically trimmed
- Task ID assigned automatically (sequential: 1, 2, 3, ...)

#### 2. View Tasks

**What it does**: Displays all your todo items in a formatted list

**How to use**:
1. Select option **2** from main menu
2. See formatted list of all tasks

**Example** (with tasks):
```
Enter your choice (1-6): 2

ID: 3 | Description: Review pull requests | Status: Incomplete
ID: 4 | Description: Schedule team meeting | Status: Complete
ID: 5 | Description: Update documentation | Status: Incomplete
```

**Example** (empty task list):
```
Enter your choice (1-6): 2
No tasks found
```

**Display format**:
- `ID: {number} | Description: {text} | Status: {Complete/Incomplete}`
- Tasks appear in order of creation (ID order)
- Complete tasks marked clearly for visual progress tracking

#### 3. Update Task

**What it does**: Changes the description of an existing task

**How to use**:
1. Select option **3** from main menu
2. Enter the task ID (from viewing tasks)
3. Enter the new description
4. See confirmation message

**Example**:
```
Enter your choice (1-6): 3
Enter task ID: 3
Enter new description: Review pull requests on GitHub
Task updated successfully
```

**Rules**:
- Task ID must be a valid number
- Task ID must exist (you'll get "Task not found" error if it doesn't)
- New description cannot be empty

#### 4. Delete Task

**What it does**: Removes a task permanently

**How to use**:
1. Select option **4** from main menu
2. Enter the task ID (from viewing tasks)
3. See confirmation message
4. Task is removed and won't appear in future views

**Example**:
```
Enter your choice (1-6): 4
Enter task ID: 5
Task deleted successfully
```

**Caution**: No undo! Deleted tasks are gone immediately. If you delete by mistake, you'll need to recreate the task.

**Error handling**:
```
Enter your choice (1-6): 4
Enter task ID: 999
Task not found. Please check the ID and try again.
```

#### 5. Toggle Task Status

**What it does**: Switch between Complete and Incomplete

**How to use**:
1. Select option **5** from main menu
2. Enter the task ID (from viewing tasks)
3. See confirmation with new status

**Example** (mark complete):
```
Enter your choice (1-6): 5
Enter task ID: 3
Task status changed to: Complete
```

**Example** (mark incomplete):
```
Enter your choice (1-6): 5
Enter task ID: 3
Task status changed to: Incomplete
```

**Use case**: Great for tracking progress! Mark tasks complete when done, incomplete if you need to revisit.

#### 6. Exit

**What it does**: Closes the application

**How to use**:
1. Select option **6** from main menu
2. See "Goodbye!" message
3. Application terminates

**⚠️ Important**: All tasks are lost when you exit! This is by design in Phase I (in-memory only). Plan accordingly!

### Error Messages and Troubleshooting

**"Description cannot be empty"**
- You tried to add or update a task with no text
- **Solution**: Enter at least one non-whitespace character

**"Invalid task ID. Please enter a number."**
- You entered letters or symbols when a number was expected
- **Solution**: Enter only digits (0-9) for task IDs

**"Task not found. Please check the ID and try again."**
- Task ID doesn't exist (maybe you deleted it or typed wrong)
- **Solution**: Select option 2 to view tasks and see valid IDs

**"Invalid choice. Please select 1-6."**
- You entered a number outside 1-6
- **Solution**: Enter only 1, 2, 3, 4, 5, or 6

**"No tasks found"**
- Your task list is empty (option 2 with no tasks)
- **Solution**: Add some tasks using option 1!

## Tips and Best Practices

### Managing Your Tasks

1. **Check your list often**: Use option 2 to review what's on your plate
2. **Mark completed work**: Use option 5 to track your progress visually
3. **Update unclear tasks**: Use option 3 to clarify descriptions as needed
4. **Clean up**: Delete completed tasks (if you prefer clean lists) or keep them (for accomplishment tracking)

### Task Management Styles

**Style 1: Strict**
- Add tasks with clear, actionable descriptions
- Mark complete when done
- Delete completed tasks to keep list short
- Result: Only incomplete tasks visible

**Style 2: Inbox Method**
- Add everything (brain dump)
- Review daily, update priorities
- Keep completed tasks for a bit (sense of accomplishment)
- Result: Mix of complete/incomplete, longer list

**Style 3: Minimalist**
- Only 3-5 active tasks at a time
- Finish existing tasks before adding new ones
- Result: Easy to scan, less overwhelming

### Console Limitations

- **No copy/paste**: Plan to type descriptions manually
- **No task swapping**: Cut/paste between tasks not supported
- **Session-only**: Remember you lose everything on exit

**Workaround for persistence**: Keep a separate notes file with your tasks, copy into app when you run it (Phase II will solve this!)

## Testing Features

### Manual Testing Checklist

Use this to verify all features work:

- [ ] Add a task → See confirmation with ID
- [ ] Add second task → See different ID
- [ ] View tasks → See both tasks listed
- [ ] Toggle first task → Status changes to Complete
- [ ] View tasks → See Complete status displayed
- [ ] Update second task → Description changes
- [ ] View tasks → New description shown
- [ ] Delete first task → Confirmation shown
- [ ] View tasks → Only second task remains
- [ ] Try invalid ID → "Task not found" displayed
- [ ] Try invalid menu → "Invalid choice" displayed
- [ ] Exit → "Goodbye!" and app closes

### Running Automated Tests

If you're developing/extending:

```bash
# Run all tests
pytest tests/test_todo_app.py -v

# Run with coverage
pytest tests/test_todo_app.py -v --cov=todo_app --cov-report=term-missing

# Expected: 95%+ coverage, all tests pass
```

## What Not To Expect (Phase I Limitations)

This is Phase I - it's intentionally simple! These features are excluded by design:

❌ **No persistence**: Tasks gone when you close
❌ **No task organization**: No categories, tags, priorities
❌ **No search**: Can't find tasks by keyword
❌ **No sort**: Always shown in creation order
❌ **No due dates**: No deadlines or reminders
❌ **No undo**: Can't recover deleted tasks
❌ **No multi-user**: Only one person using at a time
❌ **No Import/Export**: Can't backup tasks

**Future phases will add**: Database persistence, web UI, multi-user, categories, search, and more!

## Getting Help

### Documentation

- **Specification**: `specs/001-phase1-console-todo/spec.md` - WHAT the feature does
- **Plan**: `specs/001-phase1-console-todo/plan.md` - HOW it's implemented
- **Data Model**: `specs/001-phase1-console-todo/data-model.md` - Technical details

### Reporting Issues

For Phase I:
- Check error messages first (usually explains the problem)
- Verify you're following the format (ID numbers, non-empty descriptions)
- Remember: No persistence is by design, not a bug!

## What's Next?

- **See Phase I codebase**: Single-file implementation (`todo_app.py`)
- **Try it out**: Follow this guide, experiment with features
- **Read the plan**: Understand MVC architecture and design decisions
- **Phase II Preview**: Web interface, database persistence, FastAPI backend

---

**Version**: 1.0.0 | **Phase**: I | **Last Updated**: 2025-01-28
