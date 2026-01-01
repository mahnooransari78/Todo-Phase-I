"""
Unit tests for the Todo application data models and business logic.

This module contains unit tests for the Task class and TodoManager class.
"""
import unittest
from src.todo import Task, TodoManager


class TestTask(unittest.TestCase):
    """Test cases for the Task class."""

    def test_task_initialization(self):
        """Test that a Task is properly initialized with the correct attributes."""
        task = Task(1, "Test title", "Test description", False)
        self.assertEqual(task.id, 1)
        self.assertEqual(task.title, "Test title")
        self.assertEqual(task.description, "Test description")
        self.assertEqual(task.completed, False)

    def test_task_completed_by_default(self):
        """Test that a Task can be initialized as completed."""
        task = Task(1, "Test title", completed=True)
        self.assertEqual(task.completed, True)

    def test_task_string_representation(self):
        """Test the string representation of a Task."""
        task = Task(1, "Test title", "Test description", False)
        self.assertIn("ID: 1", str(task))
        self.assertIn("[ ]", str(task))
        self.assertIn("Test title", str(task))

        task.completed = True
        self.assertIn("[X]", str(task))

    def test_task_to_string_detailed(self):
        """Test the detailed string representation of a Task."""
        task = Task(1, "Test title", "Test description", False)
        detailed_str = task.to_string()
        self.assertIn("ID: 1", detailed_str)
        self.assertIn("[ ]", detailed_str)
        self.assertIn("Test title", detailed_str)
        self.assertIn("Description: Test description", detailed_str)

        task = Task(2, "Test title", "", True)
        detailed_str = task.to_string()
        self.assertIn("ID: 2", detailed_str)
        self.assertIn("[X]", detailed_str)
        self.assertIn("Test title", detailed_str)


class TestTodoManager(unittest.TestCase):
    """Test cases for the TodoManager class."""

    def setUp(self):
        """Set up a TodoManager instance for testing."""
        self.manager = TodoManager()

    def test_add_task(self):
        """Test adding a task to the TodoManager."""
        result = self.manager.add_task("Test title", "Test description")
        self.assertEqual(len(self.manager.tasks), 1)
        self.assertEqual(self.manager.tasks[0].id, 1)
        self.assertEqual(self.manager.tasks[0].title, "Test title")
        self.assertEqual(self.manager.tasks[0].description, "Test description")
        self.assertEqual(self.manager.tasks[0].completed, False)
        self.assertIn("Task added successfully", result)

    def test_add_task_without_description(self):
        """Test adding a task without a description."""
        result = self.manager.add_task("Test title")
        self.assertEqual(len(self.manager.tasks), 1)
        self.assertEqual(self.manager.tasks[0].title, "Test title")
        self.assertEqual(self.manager.tasks[0].description, "")

    def test_add_task_empty_title_error(self):
        """Test that adding a task with an empty title raises an error."""
        with self.assertRaises(ValueError):
            self.manager.add_task("")
        with self.assertRaises(ValueError):
            self.manager.add_task("   ")

    def test_view_tasks(self):
        """Test viewing all tasks."""
        self.assertEqual(self.manager.view_tasks(), [])

        self.manager.add_task("Task 1")
        self.manager.add_task("Task 2")
        tasks = self.manager.view_tasks()
        self.assertEqual(len(tasks), 2)
        self.assertEqual(tasks[0].title, "Task 1")
        self.assertEqual(tasks[1].title, "Task 2")

    def test_update_task(self):
        """Test updating a task."""
        self.manager.add_task("Original title", "Original description")
        result = self.manager.update_task(1, "New title", "New description")

        self.assertEqual(self.manager.tasks[0].title, "New title")
        self.assertEqual(self.manager.tasks[0].description, "New description")
        self.assertIn("updated successfully", result)

    def test_update_task_partial(self):
        """Test updating only title or description."""
        self.manager.add_task("Original title", "Original description")

        # Update only title
        self.manager.update_task(1, new_title="New title")
        self.assertEqual(self.manager.tasks[0].title, "New title")
        self.assertEqual(self.manager.tasks[0].description, "Original description")

        # Update only description
        self.manager.add_task("Another task", "Another description")
        self.manager.update_task(2, new_description="Updated description")
        self.assertEqual(self.manager.tasks[1].title, "Another task")
        self.assertEqual(self.manager.tasks[1].description, "Updated description")

    def test_update_task_empty_title_error(self):
        """Test that updating a task with an empty title raises an error."""
        self.manager.add_task("Original title")
        with self.assertRaises(ValueError):
            self.manager.update_task(1, new_title="")
        with self.assertRaises(ValueError):
            self.manager.update_task(1, new_title="   ")

    def test_update_nonexistent_task_error(self):
        """Test that updating a non-existent task raises an error."""
        with self.assertRaises(ValueError):
            self.manager.update_task(999, "New title")

    def test_delete_task(self):
        """Test deleting a task."""
        self.manager.add_task("Task 1")
        self.manager.add_task("Task 2")

        result = self.manager.delete_task(1)
        self.assertEqual(len(self.manager.tasks), 1)
        self.assertEqual(self.manager.tasks[0].title, "Task 2")
        self.assertIn("deleted successfully", result)

    def test_delete_nonexistent_task_error(self):
        """Test that deleting a non-existent task raises an error."""
        with self.assertRaises(ValueError):
            self.manager.delete_task(999)

    def test_mark_task(self):
        """Test marking a task as complete/incomplete."""
        self.manager.add_task("Task 1")

        # Initially incomplete
        self.assertFalse(self.manager.tasks[0].completed)

        # Mark as complete
        result = self.manager.mark_task(1)
        self.assertTrue(self.manager.tasks[0].completed)
        self.assertIn("marked as complete", result)

        # Mark as incomplete
        result = self.manager.mark_task(1)
        self.assertFalse(self.manager.tasks[0].completed)
        self.assertIn("marked as incomplete", result)

    def test_mark_nonexistent_task_error(self):
        """Test that marking a non-existent task raises an error."""
        with self.assertRaises(ValueError):
            self.manager.mark_task(999)

    def test_unique_id_assignment(self):
        """Test that tasks get unique auto-incrementing IDs."""
        self.manager.add_task("Task 1")
        self.manager.add_task("Task 2")
        self.manager.add_task("Task 3")

        ids = [task.id for task in self.manager.tasks]
        self.assertEqual(ids, [1, 2, 3])


if __name__ == '__main__':
    unittest.main()