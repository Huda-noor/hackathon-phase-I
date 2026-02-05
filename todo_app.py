#!/usr/bin/env python3
"""
Phase I Todo Console Application
Evolution of Todo Project

Features:
- Add tasks
- View task list
- Update task descriptions
- Delete tasks
- Mark tasks complete/incomplete

Constraints:
- In-memory only (no persistence)
- Single user
- No databases, files, or external services
"""

from dataclasses import dataclass
from typing import List, Optional, Tuple


@dataclass
class Task:
    """Represents a todo task with ID, description, and completion status."""
    id: int
    description: str
    status: str = "Incomplete"

    def __post_init__(self):
        """Validate task attributes after initialization."""
        if not isinstance(self.id, int):
            raise TypeError("Task ID must be an integer")
        if self.id < 1:
            raise ValueError("Task ID must be positive")
        if not self.description or not self.description.strip():
            raise ValueError("Task description cannot be empty")
        if self.status not in ["Incomplete", "Complete"]:
            raise ValueError("Status must be 'Incomplete' or 'Complete'")
        self.description = self.description.strip()

    def update_description(self, new_description: str) -> None:
        """Update task description."""
        if not new_description or not new_description.strip():
            raise ValueError("Description cannot be empty")
        self.description = new_description.strip()

    def toggle_status(self) -> str:
        """Toggle between Incomplete and Complete status."""
        self.status = "Complete" if self.status == "Incomplete" else "Incomplete"
        return self.status

    def __str__(self) -> str:
        """Return formatted display string."""
        return f"ID: {self.id} | Description: {self.description} | Status: {self.status}"


def find_task_by_id(tasks: List[Task], task_id: int) -> Optional[Task]:
    """Find a task by its ID."""
    for task in tasks:
        if task.id == task_id:
            return task
    return None


def validate_task_id_string(input_str: str, tasks: List[Task]) -> Optional[int]:
    """Validate task ID string and return integer ID or None."""
    try:
        task_id = int(input_str)
        if task_id < 1:
            return None
        if find_task_by_id(tasks, task_id) is None:
            return None
        return task_id
    except ValueError:
        return None


def add_task(tasks: List[Task], description: str, next_id: int) -> Tuple[int, Task]:
    """Add a new task to the collection."""
    if not description or not description.strip():
        raise ValueError("Description cannot be empty")

    new_task = Task(id=next_id, description=description)
    tasks.append(new_task)
    return (next_id + 1, new_task)


def view_tasks(tasks: List[Task]) -> None:
    """Display all tasks in a formatted list."""
    if not tasks:
        print("No tasks found")
        return

    for task in tasks:
        print(task)


def update_task(tasks: List[Task], task_id: int, new_description: str) -> bool:
    """Update task description."""
    task = find_task_by_id(tasks, task_id)
    if not task:
        return False

    try:
        task.update_description(new_description)
        return True
    except ValueError:
        return False


def delete_task(tasks: List[Task], task_id: int) -> bool:
    """Delete a task from the collection."""
    task = find_task_by_id(tasks, task_id)
    if not task:
        return False

    tasks.remove(task)
    return True


def toggle_task_status(tasks: List[Task], task_id: int) -> bool:
    """Toggle task completion status."""
    task = find_task_by_id(tasks, task_id)
    if not task:
        return False

    task.toggle_status()
    return True


def display_menu() -> None:
    """Display the main menu."""
    print("\n=== Todo Application ===")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Toggle Task Status")
    print("6. Exit")
    print()


def get_menu_choice() -> str:
    """Get and return user's menu choice."""
    return input("Enter your choice (1-6): ").strip()


def get_description() -> str:
    """Get task description from user with validation."""
    while True:
        description = input("Enter task description: ").strip()
        if description:
            return description
        print("Description cannot be empty. Please enter a valid description.")


def update_task_interactive(tasks: List[Task]) -> None:
    """Interactive update task workflow."""
    task_id_str = input("Enter task ID: ").strip()
    task_id = validate_task_id_string(task_id_str, tasks)

    if task_id is None:
        print("Invalid task ID or task not found.")
        return

    new_description = input("Enter new description: ").strip()
    if not new_description:
        print("Description cannot be empty.")
        return

    if update_task(tasks, task_id, new_description):
        print("Task updated successfully")
    else:
        print("Failed to update task")


def delete_task_interactive(tasks: List[Task]) -> None:
    """Interactive delete task workflow."""
    task_id_str = input("Enter task ID: ").strip()
    task_id = validate_task_id_string(task_id_str, tasks)

    if task_id is None:
        print("Invalid task ID or task not found.")
        return

    confirm = input("Are you sure you want to delete this task? (y/n): ").strip().lower()
    if confirm == 'y':
        if delete_task(tasks, task_id):
            print("Task deleted successfully")
        else:
            print("Failed to delete task")
    else:
        print("Delete cancelled")


def toggle_task_status_interactive(tasks: List[Task]) -> None:
    """Interactive toggle task status workflow."""
    task_id_str = input("Enter task ID: ").strip()
    task_id = validate_task_id_string(task_id_str, tasks)

    if task_id is None:
        print("Invalid task ID or task not found.")
        return

    if toggle_task_status(tasks, task_id):
        task = find_task_by_id(tasks, task_id)
        if task:
            print(f"Task status changed to: {task.status}")
    else:
        print("Failed to toggle task status")


def main() -> None:
    """Main application entry point."""
    tasks: List[Task] = []
    next_id: int = 1
    running: bool = True

    print("Welcome to Todo App - Phase I (In-Memory)")
    print("Type your choice (1-6) or '6' to exit")

    while running:
        try:
            display_menu()
            choice = get_menu_choice()

            if choice == '1':
                # Add task
                description = get_description()
                next_id, _ = add_task(tasks, description, next_id)
                print(f"Task added successfully with ID: {next_id - 1}")

            elif choice == '2':
                # View tasks
                view_tasks(tasks)

            elif choice == '3':
                # Update task
                update_task_interactive(tasks)

            elif choice == '4':
                # Delete task
                delete_task_interactive(tasks)

            elif choice == '5':
                # Toggle task status
                toggle_task_status_interactive(tasks)

            elif choice == '6':
                # Exit
                running = False
                print("Goodbye!")

            else:
                print("Invalid choice. Please select 1-6.")

        except Exception as e:
            print(f"An unexpected error occurred: {e}")


if __name__ == "__main__":
    main()
