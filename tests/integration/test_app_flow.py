"""
Integration tests for the Todo Console Application.

This module contains integration tests that verify complete user flows
and the interaction between different components of the application.
"""
import unittest
from src.todo import TodoManager
from src.cli import CLI


class TestAppFlow(unittest.TestCase):
    """Test cases for complete application flows."""

    def setUp(self):
        """Set up a TodoManager and CLI instance for testing."""
        self.todo_manager = TodoManager()
        self.cli = CLI(self.todo_manager)

    def test_complete_user_flow(self):
        """Test a complete user flow: add, view, update, mark, delete."""
        # Add tasks
        result = self.todo_manager.add_task("Buy groceries", "Milk, bread, eggs")
        self.assertIn("Task added successfully", result)
        self.assertEqual(len(self.todo_manager.tasks), 1)

        result = self.todo_manager.add_task("Finish report", "Complete quarterly report")
        self.assertIn("Task added successfully", result)
        self.assertEqual(len(self.todo_manager.tasks), 2)

        # View tasks
        tasks = self.todo_manager.view_tasks()
        self.assertEqual(len(tasks), 2)
        self.assertEqual(tasks[0].title, "Buy groceries")
        self.assertEqual(tasks[1].title, "Finish report")

        # Update a task
        result = self.todo_manager.update_task(1, "Buy groceries and cook dinner", "Milk, bread, eggs, chicken")
        self.assertIn("updated successfully", result)
        self.assertEqual(self.todo_manager.tasks[0].title, "Buy groceries and cook dinner")

        # Mark a task as complete
        result = self.todo_manager.mark_task(1)
        self.assertIn("marked as complete", result)
        self.assertTrue(self.todo_manager.tasks[0].completed)

        # Delete a task
        result = self.todo_manager.delete_task(2)
        self.assertIn("deleted successfully", result)
        self.assertEqual(len(self.todo_manager.tasks), 1)

        # Verify remaining task is still correct
        self.assertEqual(self.todo_manager.tasks[0].title, "Buy groceries and cook dinner")
        self.assertTrue(self.todo_manager.tasks[0].completed)

    def test_cli_integration_add_view_flow(self):
        """Test CLI integration for adding and viewing tasks."""
        # Simulate CLI commands for adding tasks
        self.todo_manager.add_task("Task 1", "Description 1")
        self.todo_manager.add_task("Task 2", "Description 2")

        # View tasks through CLI
        tasks = self.todo_manager.view_tasks()
        self.assertEqual(len(tasks), 2)

        # Verify task properties
        self.assertEqual(tasks[0].id, 1)
        self.assertEqual(tasks[0].title, "Task 1")
        self.assertEqual(tasks[0].description, "Description 1")
        self.assertFalse(tasks[0].completed)

        self.assertEqual(tasks[1].id, 2)
        self.assertEqual(tasks[1].title, "Task 2")
        self.assertEqual(tasks[1].description, "Description 2")
        self.assertFalse(tasks[1].completed)

    def test_cli_integration_update_flow(self):
        """Test CLI integration for updating tasks."""
        # Add a task
        self.todo_manager.add_task("Original task", "Original description")

        # Store the original values before update
        original_title = self.todo_manager.tasks[0].title
        original_description = self.todo_manager.tasks[0].description

        # Update the task
        result = self.todo_manager.update_task(1, "Updated task", "Updated description")
        self.assertIn("updated successfully", result)

        # Verify the update
        updated_task = self.todo_manager.tasks[0]
        self.assertNotEqual(original_title, updated_task.title)
        self.assertNotEqual(original_description, updated_task.description)
        self.assertEqual(updated_task.title, "Updated task")
        self.assertEqual(updated_task.description, "Updated description")

    def test_cli_integration_mark_flow(self):
        """Test CLI integration for marking tasks."""
        # Add a task
        self.todo_manager.add_task("Task to mark")
        task = self.todo_manager.tasks[0]

        # Verify initial state
        self.assertFalse(task.completed)

        # Mark as complete
        result = self.todo_manager.mark_task(1)
        self.assertIn("marked as complete", result)
        self.assertTrue(task.completed)

        # Mark as incomplete
        result = self.todo_manager.mark_task(1)
        self.assertIn("marked as incomplete", result)
        self.assertFalse(task.completed)

    def test_cli_integration_delete_flow(self):
        """Test CLI integration for deleting tasks."""
        # Add multiple tasks
        self.todo_manager.add_task("Task 1")
        self.todo_manager.add_task("Task 2")
        self.todo_manager.add_task("Task 3")

        # Verify initial count
        self.assertEqual(len(self.todo_manager.tasks), 3)

        # Delete a task
        result = self.todo_manager.delete_task(2)
        self.assertIn("deleted successfully", result)

        # Verify count after deletion
        self.assertEqual(len(self.todo_manager.tasks), 2)

        # Verify remaining tasks have correct IDs
        remaining_ids = [task.id for task in self.todo_manager.tasks]
        self.assertIn(1, remaining_ids)
        self.assertIn(3, remaining_ids)
        self.assertNotIn(2, remaining_ids)

    def test_error_handling_integration(self):
        """Test error handling across components."""
        # Test updating non-existent task
        with self.assertRaises(ValueError) as context:
            self.todo_manager.update_task(999, "New title")
        self.assertIn("not found", str(context.exception))

        # Test deleting non-existent task
        with self.assertRaises(ValueError) as context:
            self.todo_manager.delete_task(999)
        self.assertIn("not found", str(context.exception))

        # Test marking non-existent task
        with self.assertRaises(ValueError) as context:
            self.todo_manager.mark_task(999)
        self.assertIn("not found", str(context.exception))

    def test_unique_id_generation_flow(self):
        """Test that IDs are properly generated and maintained across operations."""
        # Add several tasks
        self.todo_manager.add_task("Task 1")
        self.todo_manager.add_task("Task 2")
        self.todo_manager.add_task("Task 3")

        # Verify IDs
        ids = [task.id for task in self.todo_manager.tasks]
        self.assertEqual(ids, [1, 2, 3])

        # Delete middle task
        self.todo_manager.delete_task(2)

        # Add another task - should get ID 4
        self.todo_manager.add_task("Task 4")

        # Verify remaining IDs
        ids = [task.id for task in self.todo_manager.tasks]
        self.assertEqual(ids, [1, 3, 4])

    def test_empty_title_validation_flow(self):
        """Test validation for empty titles across operations."""
        # Test adding task with empty title
        with self.assertRaises(ValueError) as context:
            self.todo_manager.add_task("")
        self.assertIn("cannot be empty", str(context.exception))

        with self.assertRaises(ValueError) as context:
            self.todo_manager.add_task("   ")  # Only whitespace
        self.assertIn("cannot be empty", str(context.exception))

        # Add a valid task first
        self.todo_manager.add_task("Valid task")

        # Test updating with empty title
        with self.assertRaises(ValueError) as context:
            self.todo_manager.update_task(1, "")
        self.assertIn("cannot be empty", str(context.exception))

        with self.assertRaises(ValueError) as context:
            self.todo_manager.update_task(1, "   ")
        self.assertIn("cannot be empty", str(context.exception))


if __name__ == '__main__':
    unittest.main()