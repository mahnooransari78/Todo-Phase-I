"""
Unit tests for the CLI module.

This module contains unit tests for the CLI class and its command handling.
"""
import unittest
from unittest.mock import Mock, patch
from src.cli import CLI
from src.todo import TodoManager


class TestCLI(unittest.TestCase):
    """Test cases for the CLI class."""

    def setUp(self):
        """Set up a CLI instance with a mock TodoManager for testing."""
        self.todo_manager = TodoManager()
        self.cli = CLI(self.todo_manager)

    def test_handle_command_add(self):
        """Test handling the /add command."""
        with patch('builtins.input', side_effect=['Test title', 'Test description']):
            result = self.cli.handle_command('/add')

        self.assertIn("Task added successfully", result)
        self.assertEqual(len(self.todo_manager.tasks), 1)
        self.assertEqual(self.todo_manager.tasks[0].title, "Test title")
        self.assertEqual(self.todo_manager.tasks[0].description, "Test description")

    def test_handle_command_view(self):
        """Test handling the /view command."""
        # Test with no tasks
        result = self.cli.handle_command('/view')
        self.assertEqual(result, "No tasks found")

        # Test with tasks
        self.todo_manager.add_task("Task 1", "Description 1")
        self.todo_manager.add_task("Task 2", "Description 2")

        result = self.cli.handle_command('/view')
        self.assertIn("Task 1", result)
        self.assertIn("Task 2", result)
        self.assertIn("Description 1", result)
        self.assertIn("Description 2", result)

    def test_handle_command_update(self):
        """Test handling the /update command."""
        self.todo_manager.add_task("Original title", "Original description")

        with patch('builtins.input', side_effect=['New title', 'New description']):
            result = self.cli.handle_command('/update 1')

        self.assertIn("updated successfully", result)
        self.assertEqual(self.todo_manager.tasks[0].title, "New title")
        self.assertEqual(self.todo_manager.tasks[0].description, "New description")

    def test_handle_command_delete(self):
        """Test handling the /delete command."""
        self.todo_manager.add_task("Task to delete")

        result = self.cli.handle_command('/delete 1')

        self.assertIn("deleted successfully", result)
        self.assertEqual(len(self.todo_manager.tasks), 0)

    def test_handle_command_mark(self):
        """Test handling the /mark command."""
        self.todo_manager.add_task("Task to mark")

        result = self.cli.handle_command('/mark 1')

        self.assertIn("marked as complete", result)
        self.assertTrue(self.todo_manager.tasks[0].completed)

        result = self.cli.handle_command('/mark 1')
        self.assertIn("marked as incomplete", result)
        self.assertFalse(self.todo_manager.tasks[0].completed)

    def test_handle_command_exit(self):
        """Test handling the /exit command."""
        result = self.cli.handle_command('/exit')
        self.assertEqual(result, "Goodbye!")

    def test_handle_unknown_command(self):
        """Test handling an unknown command."""
        result = self.cli.handle_command('/unknown')
        self.assertIn("Unknown command", result)

    def test_handle_command_case_insensitive(self):
        """Test that commands are case insensitive."""
        result = self.cli.handle_command('/VIEW')
        self.assertEqual(result, "No tasks found")

    def test_handle_update_command_format(self):
        """Test handling update command with proper format."""
        self.todo_manager.add_task("Task 1")

        with patch('builtins.input', side_effect=['Updated title', '']):
            result = self.cli.handle_command('/update 1')

        self.assertIn("updated successfully", result)
        self.assertEqual(self.todo_manager.tasks[0].title, "Updated title")

    def test_handle_delete_command_format(self):
        """Test handling delete command with proper format."""
        self.todo_manager.add_task("Task 1")

        result = self.cli.handle_command('/delete 1')

        self.assertIn("deleted successfully", result)

    def test_handle_mark_command_format(self):
        """Test handling mark command with proper format."""
        self.todo_manager.add_task("Task 1")

        result = self.cli.handle_command('/mark 1')

        self.assertIn("marked as complete", result)

    def test_error_handling_for_invalid_ids(self):
        """Test error handling for commands with invalid IDs."""
        # For update, provide some input to bypass the "no changes provided" check
        with patch('builtins.input', side_effect=['New title', 'New description']):
            result = self.cli.handle_command('/update 999')

        self.assertIn("not found", result.lower())  # Should show error since 999 doesn't exist

        result = self.cli.handle_command('/delete 999')
        self.assertIn("not found", result.lower())

        result = self.cli.handle_command('/mark 999')
        self.assertIn("not found", result.lower())


if __name__ == '__main__':
    unittest.main()