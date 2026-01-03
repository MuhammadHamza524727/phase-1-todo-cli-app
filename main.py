#!/usr/bin/env python3
"""
CLI Todo Application - Hackathon-ready implementation

This application implements a simple todo list using a two-agent architecture:
- TaskManagerAgent: Handles all task logic and in-memory storage
- CLIAgent: Handles user interaction, command parsing, and delegates to TaskManagerAgent

Features:
- Add, delete, update, view, and toggle completion status of tasks
- In-memory storage with auto-incrementing IDs
- Clean, modular design for hackathon reuse
"""

import sys
from typing import List, Dict, Optional, Union


class TaskNotFoundError(Exception):
    """Raised when a task with a specific ID is not found."""
    pass


class InvalidTaskDescriptionError(Exception):
    """Raised when a task description is invalid (empty or whitespace only)."""
    pass


class TaskManagerAgent:
    """
    Agent responsible for all task logic and in-memory storage.

    Manages a collection of tasks with CRUD operations and maintains
    auto-incrementing IDs for new tasks.
    """

    def __init__(self) -> None:
        """Initialize the TaskManagerAgent with an empty task list and ID counter."""
        self._tasks: List[Dict[str, Union[int, str, bool]]] = []
        self._next_id: int = 1

    def add_task(self, description: str) -> int:
        """
        Add a new task with the given description.

        Args:
            description: The task description

        Returns:
            The ID of the newly created task

        Raises:
            InvalidTaskDescriptionError: If description is empty or whitespace only
        """
        if not description or description.strip() == "":
            raise InvalidTaskDescriptionError("Task description cannot be empty")

        task = {
            "id": self._next_id,
            "description": description.strip(),
            "completed": False
        }
        self._tasks.append(task)
        task_id = self._next_id
        self._next_id += 1
        return task_id

    def get_all_tasks(self) -> List[Dict[str, Union[int, str, bool]]]:
        """
        Get all tasks in the task list.

        Returns:
            List of all task dictionaries
        """
        return self._tasks.copy()

    def get_task_by_id(self, task_id: int) -> Dict[str, Union[int, str, bool]]:
        """
        Get a specific task by its ID.

        Args:
            task_id: The ID of the task to retrieve

        Returns:
            The task dictionary

        Raises:
            TaskNotFoundError: If no task with the given ID exists
        """
        for task in self._tasks:
            if task["id"] == task_id:
                return task.copy()

        raise TaskNotFoundError(f"Task with ID {task_id} not found")

    def update_task(self, task_id: int, new_description: str) -> bool:
        """
        Update the description of an existing task.

        Args:
            task_id: The ID of the task to update
            new_description: The new description for the task

        Returns:
            True if the task was updated successfully, False otherwise

        Raises:
            TaskNotFoundError: If no task with the given ID exists
            InvalidTaskDescriptionError: If new description is empty or whitespace only
        """
        if not new_description or new_description.strip() == "":
            raise InvalidTaskDescriptionError("Task description cannot be empty")

        for task in self._tasks:
            if task["id"] == task_id:
                task["description"] = new_description.strip()
                return True

        raise TaskNotFoundError(f"Task with ID {task_id} not found")

    def toggle_complete(self, task_id: int) -> bool:
        """
        Toggle the completion status of a task.

        Args:
            task_id: The ID of the task to toggle

        Returns:
            True if the task status was toggled successfully, False otherwise

        Raises:
            TaskNotFoundError: If no task with the given ID exists
        """
        for task in self._tasks:
            if task["id"] == task_id:
                task["completed"] = not task["completed"]
                return True

        raise TaskNotFoundError(f"Task with ID {task_id} not found")

    def delete_task(self, task_id: int) -> bool:
        """
        Delete a task by its ID.

        Args:
            task_id: The ID of the task to delete

        Returns:
            True if the task was deleted successfully, False otherwise

        Raises:
            TaskNotFoundError: If no task with the given ID exists
        """
        for i, task in enumerate(self._tasks):
            if task["id"] == task_id:
                del self._tasks[i]
                return True

        raise TaskNotFoundError(f"Task with ID {task_id} not found")

    def display_tasks(self) -> str:
        """
        Format and return all tasks as a string for display.

        Returns:
            Formatted string representation of all tasks
        """
        if not self._tasks:
            return "No tasks found"

        # Create header
        result = f"{'ID':<4} {'Description':<40} {'Status':<12}\n"
        result += "-" * 58 + "\n"

        # Add each task
        for task in self._tasks:
            status = "Complete" if task["completed"] else "Incomplete"
            description = task["description"][:37] + "..." if len(task["description"]) > 40 else task["description"]
            result += f"{task['id']:<4} {description:<40} {status:<12}\n"

        return result.rstrip()


class CLIAgent:
    """
    Agent responsible for user interaction and command handling.

    Parses user commands and delegates operations to the TaskManagerAgent.
    """

    def __init__(self) -> None:
        """Initialize the CLIAgent with a TaskManagerAgent instance."""
        self.task_manager = TaskManagerAgent()

    def display_menu(self) -> None:
        """Display the command menu to the user."""
        print("\n📔CLI Todo Application")
        print("Commands:")
        print("  ➕ Add <description>     - Add a new task")
        print("  📃 List                  - List all tasks")
        print("  💡 Update <id> <text>    - Update task description")
        print("  ❌ Delete <id>           - Delete a task")
        print("  ✅ Toggle <id>           - Toggle task completion status")
        print("  🚪 Exit/quit             - Exit the application")
        print()

    def handle_command(self, command: str) -> bool:
        """
        Handle a single command from the user.

        Args:
            command: The command string to process

        Returns:
            True to continue running, False to exit
        """
        parts = command.strip().split()

        if not parts:
            print("Please enter a command. Type 'help' for available commands.")
            return True

        cmd = parts[0].lower()

        try:
            if cmd in ['exit', 'quit']:
                print("☺️  Goodbye!")
                return False

            elif cmd == 'help':
                self.display_menu()
                return True

            elif cmd == 'add':
                if len(parts) < 2:
                    print("Error: Please provide a task description. Usage: add <description>")
                    return True
                description = ' '.join(parts[1:])
                task_id = self.task_manager.add_task(description)
                print(f"Task added with ID: {task_id}")
                return True

            elif cmd == 'list':
                print("\n" + self.task_manager.display_tasks())
                return True

            elif cmd == 'update':
                if len(parts) < 3:
                    print("Error: Please provide task ID and new description. Usage: update <id> <new text>")
                    return True
                try:
                    task_id = int(parts[1])
                    new_description = ' '.join(parts[2:])
                    self.task_manager.update_task(task_id, new_description)
                    print(f"Task {task_id} updated successfully")
                    return True
                except ValueError:
                    print("Error: Task ID must be a number")
                    return True
                except TaskNotFoundError:
                    print(f"Error: Task with ID {task_id} not found")
                    return True
                except InvalidTaskDescriptionError as e:
                    print(f"Error: {str(e)}")
                    return True

            elif cmd == 'delete':
                if len(parts) < 2:
                    print("Error: Please provide task ID. Usage: delete <id>")
                    return True
                try:
                    task_id = int(parts[1])
                    self.task_manager.delete_task(task_id)
                    print(f"Task {task_id} deleted successfully")
                    return True
                except ValueError:
                    print("Error: Task ID must be a number")
                    return True
                except TaskNotFoundError:
                    print(f"Error: Task with ID {task_id} not found")
                    return True

            elif cmd == 'toggle':
                if len(parts) < 2:
                    print("Error: Please provide task ID. Usage: toggle <id>")
                    return True
                try:
                    task_id = int(parts[1])
                    self.task_manager.toggle_complete(task_id)
                    status = "complete" if self.task_manager.get_task_by_id(task_id)["completed"] else "incomplete"
                    print(f"Task {task_id} marked as {status}")
                    return True
                except ValueError:
                    print("Error: Task ID must be a number")
                    return True
                except TaskNotFoundError:
                    print(f"Error: Task with ID {task_id} not found")
                    return True

            else:
                print(f"Error: Unknown command '{cmd}'. Type 'help' for available commands.")
                return True

        except TaskNotFoundError as e:
            print(f"Error: {str(e)}")
            return True
        except InvalidTaskDescriptionError as e:
            print(f"Error: {str(e)}")
            return True
        except Exception as e:
            print(f"An unexpected error occurred: {str(e)}")
            return True


def main() -> None:
    """Main entry point for the CLI Todo Application."""
    print("Welcome to the CLI Todo Application!")
    print("Type 'help' for available commands or 'exit' to quit.")

    cli_agent = CLIAgent()

    # If command line arguments are provided, run a single command
    if len(sys.argv) > 1:
        command = ' '.join(sys.argv[1:])
        cli_agent.handle_command(command)
    else:
        # Run the main loop
        running = True
        while running:
            try:
                command = input("> ").strip()
                running = cli_agent.handle_command(command)
            except KeyboardInterrupt:
                print("\nGoodbye!")
                break
            except EOFError:
                print("\nGoodbye!")
                break


if __name__ == "__main__":
    main()

# Phase 5 (sp.implement) complete. Project ready to run.