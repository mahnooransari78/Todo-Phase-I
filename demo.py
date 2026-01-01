"""
Script to demonstrate the Todo application functionality.
"""
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from todo import TodoManager


def demo_application():
    """Demonstrate the Todo application functionality."""
    print("Todo Application Demo")
    print("=" * 30)

    # Create a TodoManager instance
    todo_manager = TodoManager()

    print("\n1. Adding tasks:")
    result = todo_manager.add_task("Buy groceries", "Milk, bread, eggs")
    print(f"   Result: {result}")

    result = todo_manager.add_task("Finish report", "Complete quarterly report")
    print(f"   Result: {result}")

    print("\n2. Viewing all tasks:")
    tasks = todo_manager.view_tasks()
    for task in tasks:
        print(f"   {task.to_string()}")

    print("\n3. Marking a task as complete:")
    result = todo_manager.mark_task(1)
    print(f"   Result: {result}")

    print("\n4. Viewing tasks after marking:")
    tasks = todo_manager.view_tasks()
    for task in tasks:
        print(f"   {task.to_string()}")

    print("\n5. Updating a task:")
    print("   Updating task 2 with new title and description")
    result = todo_manager.update_task(2, "Finish important report", "Complete the quarterly report for work")
    print(f"   Result: {result}")

    print("\n6. Viewing tasks after update:")
    tasks = todo_manager.view_tasks()
    for task in tasks:
        print(f"   {task.to_string()}")

    print("\n7. Deleting a task:")
    result = todo_manager.delete_task(1)
    print(f"   Result: {result}")

    print("\n8. Final view after deletion:")
    tasks = todo_manager.view_tasks()
    if tasks:
        for task in tasks:
            print(f"   {task.to_string()}")
    else:
        print("   No tasks found")

    print("\nDemo completed successfully!")


if __name__ == "__main__":
    demo_application()