"""
Command-line interface handler for the Todo Console Application.

This module processes user commands and translates them into appropriate
actions on the TodoManager.
"""

import re
try:
    from .todo import TodoManager  # Relative import for when used as module
except ImportError:
    from todo import TodoManager  # Absolute import for when run directly


class CLI:
    """
    Command-line interface handler that processes user commands and
    interacts with the TodoManager.
    """

    def __init__(self, todo_manager: TodoManager):
        """
        Initialize the CLI with a TodoManager instance.

        Args:
            todo_manager (TodoManager): The TodoManager to interact with
        """
        self.todo_manager = todo_manager

    def handle_command(self, command: str) -> str:
        """
        Process a user command and execute the appropriate action.

        Args:
            command (str): The command entered by the user

        Returns:
            str: The result of the command execution
        """
        command = command.strip().lower()

        if command == 'add':
            return self._handle_add()
        elif command == 'view':
            return self._handle_view()
        elif command.startswith('update'):
            return self._handle_update(command)
        elif command.startswith('delete'):
            return self._handle_delete(command)
        elif command.startswith('mark'):
            return self._handle_mark(command)
        elif command == 'exit':
            return "Goodbye!"
        else:
            return f"Unknown command: {command}. Available commands: add, view, update <id>, delete <id>, mark <id>, exit"

    def _handle_add(self) -> str:
        """
        Handle the add command to add a new task.

        Returns:
            str: Result of the add operation
        """
        title = input("Enter task title: ").strip()
        if not title:
            return "Error: Task title cannot be empty"

        description = input("Enter task description: ").strip()
        try:
            return self.todo_manager.add_task(title, description)
        except ValueError as e:
            return f"Error: {str(e)}"

    def _handle_view(self) -> str:
        """
        Handle the view command to display all tasks.

        Returns:
            str: Formatted list of all tasks or a message if no tasks exist
        """
        tasks = self.todo_manager.view_tasks()
        if not tasks:
            return "No tasks found"

        result = []
        for task in tasks:
            result.append(task.to_string())
        return "\n\n".join(result)

    def _handle_update(self, command: str) -> str:
        """
        Handle the update command to update a task.

        Args:
            command (str): The full update command

        Returns:
            str: Result of the update operation
        """
        # Extract task ID from command
        match = re.search(r'update\s+(\d+)', command)
        if not match:
            return "Usage: update <id>"

        try:
            task_id = int(match.group(1))
        except ValueError:
            return "Error: Task ID must be a number"

        # Get new title and description
        new_title = input(f"Enter new title for task {task_id} (leave blank to keep current): ").strip()
        new_description = input(f"Enter new description for task {task_id} (leave blank to keep current): ").strip()

        # Prepare update parameters
        update_params = {}
        if new_title:
            update_params['new_title'] = new_title
        if new_description:
            update_params['new_description'] = new_description

        # If no changes provided, return early
        if not update_params:
            return "No changes provided"

        try:
            return self.todo_manager.update_task(task_id, **update_params)
        except ValueError as e:
            return f"Error: {str(e)}"

    def _handle_delete(self, command: str) -> str:
        """
        Handle the delete command to delete a task.

        Args:
            command (str): The full delete command

        Returns:
            str: Result of the delete operation
        """
        # Extract task ID from command
        match = re.search(r'delete\s+(\d+)', command)
        if not match:
            return "Usage: delete <id>"

        try:
            task_id = int(match.group(1))
        except ValueError:
            return "Error: Task ID must be a number"

        try:
            return self.todo_manager.delete_task(task_id)
        except ValueError as e:
            return f"Error: {str(e)}"

    def _handle_mark(self, command: str) -> str:
        """
        Handle the mark command to toggle task completion status.

        Args:
            command (str): The full mark command

        Returns:
            str: Result of the mark operation
        """
        # Extract task ID from command
        match = re.search(r'mark\s+(\d+)', command)
        if not match:
            return "Usage: mark <id>"

        try:
            task_id = int(match.group(1))
        except ValueError:
            return "Error: Task ID must be a number"

        try:
            return self.todo_manager.mark_task(task_id)
        except ValueError as e:
            return f"Error: {str(e)}"