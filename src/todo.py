"""
Todo application data models and business logic.

This module contains the Task class for representing individual todo items
and the TodoManager class for managing collections of tasks.
"""

from typing import List, Optional


class Task:
    """
    Represents a single todo item with properties for tracking and management.

    Attributes:
        id (int): Unique identifier for the task
        title (str): Title of the task
        description (str): Optional detailed description of the task
        completed (bool): Completion status of the task
    """

    def __init__(self, task_id: int, title: str, description: str = "", completed: bool = False):
        """
        Initialize a new Task instance.

        Args:
            task_id (int): Unique identifier for the task
            title (str): Title of the task
            description (str): Optional detailed description of the task
            completed (bool): Initial completion status of the task
        """
        self.id = task_id
        self.title = title.strip()
        self.description = description.strip()
        self.completed = completed

    def __str__(self) -> str:
        """
        Return string representation of the task.

        Returns:
            str: Formatted string representation of the task
        """
        status = "[X]" if self.completed else "[ ]"
        return f"ID: {self.id} | {status} {self.title}"

    def to_string(self) -> str:
        """
        Return detailed string representation of the task.

        Returns:
            str: Detailed formatted string representation of the task
        """
        status = "[X]" if self.completed else "[ ]"
        result = f"ID: {self.id} | {status} {self.title}"
        if self.description:
            result += f"\n     Description: {self.description}"
        return result


class TodoManager:
    """
    Manages the collection of tasks and provides operations for the todo application.

    Attributes:
        tasks (List[Task]): List of Task objects currently in the system
        next_id (int): The next available ID to assign to new tasks
    """

    def __init__(self):
        """
        Initialize a new TodoManager instance.
        """
        self.tasks: List[Task] = []
        self.next_id = 1

    def add_task(self, title: str, description: str = "") -> str:
        """
        Create and add a new Task to the collection.

        Args:
            title (str): Title of the new task
            description (str): Optional description of the new task

        Returns:
            str: Confirmation message

        Raises:
            ValueError: If title is empty or only whitespace
        """
        title = title.strip()
        if not title:
            raise ValueError("Task title cannot be empty or only whitespace")

        task = Task(self.next_id, title, description)
        self.tasks.append(task)
        task_id = self.next_id
        self.next_id += 1

        return f"Task added successfully with ID: {task_id}"

    def view_tasks(self) -> List[Task]:
        """
        Return a list of all tasks in the collection.

        Returns:
            List[Task]: List of all tasks
        """
        return self.tasks

    def update_task(self, task_id: int, new_title: str = None, new_description: str = None) -> str:
        """
        Update an existing task's properties.

        Args:
            task_id (int): ID of the task to update
            new_title (str): New title for the task (optional)
            new_description (str): New description for the task (optional)

        Returns:
            str: Confirmation message

        Raises:
            ValueError: If task ID doesn't exist or title is empty
        """
        task = self._find_task_by_id(task_id)

        if new_title is not None:
            new_title = new_title.strip()
            if not new_title:
                raise ValueError("Task title cannot be empty or only whitespace")
            task.title = new_title

        if new_description is not None:
            task.description = new_description.strip()

        return f"Task {task_id} updated successfully"

    def delete_task(self, task_id: int) -> str:
        """
        Remove a task from the collection.

        Args:
            task_id (int): ID of the task to delete

        Returns:
            str: Confirmation message

        Raises:
            ValueError: If task ID doesn't exist
        """
        task = self._find_task_by_id(task_id)
        self.tasks.remove(task)
        return f"Task {task_id} deleted successfully"

    def mark_task(self, task_id: int) -> str:
        """
        Toggle the completion status of a task.

        Args:
            task_id (int): ID of the task to mark

        Returns:
            str: Confirmation message

        Raises:
            ValueError: If task ID doesn't exist
        """
        task = self._find_task_by_id(task_id)
        task.completed = not task.completed
        status = "complete" if task.completed else "incomplete"
        return f"Task {task_id} marked as {status}"

    def _find_task_by_id(self, task_id: int) -> Task:
        """
        Find a task by its ID.

        Args:
            task_id (int): ID of the task to find

        Returns:
            Task: The task with the specified ID

        Raises:
            ValueError: If task ID doesn't exist
        """
        for task in self.tasks:
            if task.id == task_id:
                return task
        raise ValueError(f"Task with ID {task_id} not found")