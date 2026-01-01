# Quickstart Guide for Todo App v2.0 - Interactive Arrow-Key Menu

## Prerequisites
- Python 3.13+ installed on your system
- Basic command-line knowledge

## Setup
1. Clone or download the project
2. Navigate to the project directory
3. No additional setup required - the application uses only standard Python libraries

## Running the Application
```bash
python src/main.py
```

## Using the Interactive Menu
Once the application is running, you'll see a main menu with options:

```
TODO APPLICATION
================
→ Add Task
  View Tasks
  Update Task
  Delete Task
  Mark Complete
  Exit
```

### Navigation Controls:
- ↑ (Up Arrow): Move selection up
- ↓ (Down Arrow): Move selection down
- Enter: Select the highlighted option
- Q or Esc: Exit the application

### Available Operations:
- **Add Task**: Add a new task with title and description
- **View Tasks**: Display all tasks with their status
- **Update Task**: Modify an existing task by ID
- **Delete Task**: Remove a task by ID
- **Mark Complete**: Toggle completion status by ID
- **Exit**: Quit the application

## Sample Session
```
TODO APPLICATION
================
→ Add Task
  View Tasks
  Update Task
  Delete Task
  Mark Complete
  Exit

[Selected: Add Task]
Enter task title: Buy groceries
Enter task description: Milk, bread, eggs
Task added successfully with ID: 1

TODO APPLICATION
================
  Add Task
→ View Tasks
  Update Task
  Delete Task
  Mark Complete
  Exit

[Selected: View Tasks]
ID: 1 | [ ] Buy groceries
     Description: Milk, bread, eggs

TODO APPLICATION
================
  Add Task
  View Tasks
  Update Task
  Delete Task
→ Mark Complete
  Exit

[Selected: Mark Complete]
Enter task ID to mark: 1
Task 1 marked as complete

TODO APPLICATION
================
  Add Task
  View Tasks
  Update Task
  Delete Task
  Mark Complete
→ Exit

[Selected: Exit]
Goodbye!
```

## Troubleshooting
- If menu navigation doesn't work, ensure you're running in a terminal that supports keyboard input
- If arrow keys don't respond, try using a different terminal or command prompt
- All input validation errors will be displayed and you'll be returned to the menu