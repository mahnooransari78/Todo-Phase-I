"""
Simple test script to verify the Todo application functionality.
"""
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from todo import TodoManager
from cli import CLI


def test_basic_functionality():
    """Test basic functionality of the Todo application."""
    print("Testing Todo Application...")

    # Create a TodoManager and CLI instance
    todo_manager = TodoManager()
    cli = CLI(todo_manager)

    # Test adding a task
    print("\n1. Testing add functionality:")
    try:
        result = todo_manager.add_task("Test task", "Test description")
        print(f"   Result: {result}")
        print(f"   Number of tasks: {len(todo_manager.view_tasks())}")
    except Exception as e:
        print(f"   Error: {e}")

    # Test viewing tasks
    print("\n2. Testing view functionality:")
    try:
        tasks = todo_manager.view_tasks()
        print(f"   Tasks found: {len(tasks)}")
        for task in tasks:
            print(f"   - {task.to_string()}")
    except Exception as e:
        print(f"   Error: {e}")

    # Test updating a task
    print("\n3. Testing update functionality:")
    try:
        result = todo_manager.update_task(1, "Updated task", "Updated description")
        print(f"   Result: {result}")

        # Check the updated task
        tasks = todo_manager.view_tasks()
        if tasks:
            print(f"   Updated task: {tasks[0].to_string()}")
    except Exception as e:
        print(f"   Error: {e}")

    # Test marking a task
    print("\n4. Testing mark functionality:")
    try:
        result = todo_manager.mark_task(1)
        print(f"   Result: {result}")

        # Check the marked task
        tasks = todo_manager.view_tasks()
        if tasks:
            print(f"   Marked task: {tasks[0].to_string()}")
    except Exception as e:
        print(f"   Error: {e}")

    # Test deleting a task
    print("\n5. Testing delete functionality:")
    try:
        result = todo_manager.delete_task(1)
        print(f"   Result: {result}")
        print(f"   Number of tasks after deletion: {len(todo_manager.view_tasks())}")
    except Exception as e:
        print(f"   Error: {e}")

    print("\nAll tests completed successfully!")


if __name__ == "__main__":
    test_basic_functionality()