#!/usr/bin/env python3
"""
Interactive menu handler with arrow-key navigation for the Todo Console Application v2.0.

This module contains the InteractiveMenu class for handling the main menu
interface with arrow-key navigation, Enter selection, and Q/Esc exit.
"""

import os
from typing import List, Callable
from todo import TodoManager


class MenuOption:
    """
    Represents a single menu option in the interactive menu system.

    Attributes:
        text (str): The display text for the menu option
        function (callable): The function to call when this option is selected
        visible (bool): Whether this option should be shown in the menu
    """

    def __init__(self, text: str, function: Callable, visible: bool = True):
        """
        Initialize a new MenuOption instance.

        Args:
            text (str): The display text for the menu option
            function (callable): The function to call when this option is selected
            visible (bool): Whether this option should be shown in the menu
        """
        self.text = text
        self.function = function
        self.visible = visible


class InteractiveMenu:
    """
    Manages the display and navigation of the main menu with arrow key support.

    Attributes:
        options (list): List of MenuOption objects representing menu items
        current_selection (int): Index of the currently highlighted menu option
        todo_manager (TodoManager): Reference to the TodoManager instance
    """

    def __init__(self, todo_manager: TodoManager):
        """
        Initialize a new InteractiveMenu instance.

        Args:
            todo_manager (TodoManager): Reference to the TodoManager instance
        """
        self.todo_manager = todo_manager
        self.current_selection = 0
        self.options = [
            MenuOption("Add Task", self.add_task),
            MenuOption("View Tasks", self.view_tasks),
            MenuOption("Update Task", self.update_task),
            MenuOption("Delete Task", self.delete_task),
            MenuOption("Mark Complete", self.mark_task),
            MenuOption("Exit", self.exit_app)
        ]

        # Import input handler here to avoid circular imports
        from input_handler import get_key
        self.get_key = get_key

    def display_menu(self):
        """
        Renders the menu with visual indication of current selection.
        """
        print("TODO APPLICATION")
        print("================")

        visible_options = [opt for opt in self.options if opt.visible]

        for i, option in enumerate(visible_options):
            if i == self.current_selection:
                print(f"→ {option.text}")
            else:
                print(f"  {option.text}")

    def navigate_up(self):
        """
        Moves the selection up one option (with wrapping).
        """
        visible_options = [opt for opt in self.options if opt.visible]
        if len(visible_options) > 0:
            self.current_selection = (self.current_selection - 1) % len(visible_options)

    def navigate_down(self):
        """
        Moves the selection down one option (with wrapping).
        """
        visible_options = [opt for opt in self.options if opt.visible]
        if len(visible_options) > 0:
            self.current_selection = (self.current_selection + 1) % len(visible_options)

    def select_option(self):
        """
        Executes the function associated with the current selection.
        """
        visible_options = [opt for opt in self.options if opt.visible]
        if 0 <= self.current_selection < len(visible_options):
            selected_option = visible_options[self.current_selection]
            return selected_option.function()
        return None

    def handle_input(self):
        """
        Handles keyboard input for menu navigation and selection.

        Returns:
            bool or str: True to refresh menu, False to exit, str for messages
        """
        key = self.get_key()

        if key == 'up':
            self.navigate_up()
            # Clear and redraw menu to show new selection
            os.system('cls' if os.name == 'nt' else 'clear')
            self.display_menu()
            return None
        elif key == 'down':
            self.navigate_down()
            # Clear and redraw menu to show new selection
            os.system('cls' if os.name == 'nt' else 'clear')
            self.display_menu()
            return None
        elif key == 'enter':
            result = self.select_option()
            return result
        elif key in ['q', 'Q', 'escape']:
            return False  # Signal to exit the application
        else:
            # Return None to continue the loop without action
            return None

    def add_task(self):
        """
        Handles the 'Add Task' menu option.

        Returns:
            str: Message to display after operation
        """
        try:
            title = input("\nEnter task title: ").strip()
            if not title:
                return "Error: Task title cannot be empty"

            description = input("Enter task description: ").strip()

            result = self.todo_manager.add_task(title, description)
            return result
        except ValueError as e:
            return f"Error: {str(e)}"

    def view_tasks(self):
        """
        Handles the 'View Tasks' menu option.

        Returns:
            str: Message to display after operation
        """
        tasks = self.todo_manager.view_tasks()
        if not tasks:
            return "No tasks found"

        result = []
        for task in tasks:
            result.append(task.to_string())
        return "\n\n".join(result)

    def update_task(self):
        """
        Handles the 'Update Task' menu option.

        Returns:
            str: Message to display after operation
        """
        try:
            task_id_input = input("\nEnter task ID to update: ").strip()
            if not task_id_input:
                return "Error: Task ID cannot be empty"

            task_id = int(task_id_input)

            # Get current task to show current values
            current_task = None
            for task in self.todo_manager.view_tasks():
                if task.id == task_id:
                    current_task = task
                    break

            if not current_task:
                return f"Error: Task with ID {task_id} not found"

            print(f"Current title: {current_task.title}")
            new_title = input("Enter new title (or press Enter to keep current): ").strip()

            print(f"Current description: {current_task.description}")
            new_description = input("Enter new description (or press Enter to keep current): ").strip()

            update_params = {}
            if new_title:
                update_params['new_title'] = new_title
            if new_description:
                update_params['new_description'] = new_description

            if not update_params:
                return "No changes provided"

            result = self.todo_manager.update_task(task_id, **update_params)
            return result

        except ValueError as e:
            return f"Error: {str(e)}"
        except Exception:
            return "Error: Invalid task ID format"

    def delete_task(self):
        """
        Handles the 'Delete Task' menu option.

        Returns:
            str: Message to display after operation
        """
        try:
            task_id_input = input("\nEnter task ID to delete: ").strip()
            if not task_id_input:
                return "Error: Task ID cannot be empty"

            task_id = int(task_id_input)
            result = self.todo_manager.delete_task(task_id)
            return result

        except ValueError as e:
            return f"Error: {str(e)}"
        except Exception:
            return "Error: Invalid task ID format"

    def mark_task(self):
        """
        Handles the 'Mark Complete' menu option.

        Returns:
            str: Message to display after operation
        """
        try:
            task_id_input = input("\nEnter task ID to mark: ").strip()
            if not task_id_input:
                return "Error: Task ID cannot be empty"

            task_id = int(task_id_input)
            result = self.todo_manager.mark_task(task_id)
            return result

        except ValueError as e:
            return f"Error: {str(e)}"
        except Exception:
            return "Error: Invalid task ID format"

    def exit_app(self):
        """
        Handles the 'Exit' menu option.

        Returns:
            bool: False to signal application exit
        """
        return False