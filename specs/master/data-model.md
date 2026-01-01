# Data Model for Todo App v2.0 - Interactive Arrow-Key Menu

## Entities

### Task
**Description**: Represents a single todo item with properties for tracking and management (reused from v1).

**Attributes**:
- `id` (int): Unique auto-incrementing identifier for the task (required, positive integer)
- `title` (str): Title/description of the task (required, non-empty string)
- `description` (str): Optional detailed description of the task (optional, can be empty string)
- `completed` (bool): Completion status of the task (required, defaults to False)

**Validation Rules**:
- ID must be unique and auto-incremented
- Title must not be empty or only whitespace
- ID must be a positive integer

**State Transitions**:
- `incomplete` → `complete`: When user marks task as complete
- `complete` → `incomplete`: When user marks completed task as incomplete

### TodoManager
**Description**: Manages the collection of tasks and provides operations for the todo application (reused from v1).

**Attributes**:
- `tasks` (list): List of Task objects currently in the system
- `next_id` (int): The next available ID to assign to new tasks (starts at 1)

**Operations**:
- `add_task(title: str, description: str)`: Creates and adds a new Task to the collection
- `view_tasks()`: Returns a list of all tasks in the collection
- `update_task(task_id: int, new_title: str, new_description: str)`: Updates an existing task's properties
- `delete_task(task_id: int)`: Removes a task from the collection
- `mark_task(task_id: int)`: Toggles the completion status of a task

**Validation Rules**:
- Task ID must exist in the collection when performing update, delete, or mark operations
- Title must not be empty or only whitespace when adding or updating
- Task ID must be a positive integer

### MenuOption
**Description**: Represents a single menu option in the interactive menu system.

**Attributes**:
- `text` (str): The display text for the menu option
- `function` (callable): The function to call when this option is selected
- `visible` (bool): Whether this option should be shown in the menu

### InteractiveMenu
**Description**: Manages the display and navigation of the main menu with arrow key support.

**Attributes**:
- `options` (list): List of MenuOption objects representing menu items
- `current_selection` (int): Index of the currently highlighted menu option
- `todo_manager` (TodoManager): Reference to the TodoManager instance

**Operations**:
- `display_menu()`: Renders the menu with visual indication of current selection
- `navigate_up()`: Moves the selection up one option (with wrapping)
- `navigate_down()`: Moves the selection down one option (with wrapping)
- `select_option()`: Executes the function associated with the current selection

## Relationships
- TodoManager "has many" Tasks (composition relationship)
- Each Task belongs to exactly one TodoManager instance
- InteractiveMenu "has many" MenuOptions (composition relationship)
- InteractiveMenu "uses" TodoManager (dependency relationship)