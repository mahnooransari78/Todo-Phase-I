# Todo In-Memory Python Console App

A simple, efficient in-memory command-line todo application in Python. The app manages tasks without persistent storage, focusing on core CRUD operations (Create, Read, Update, Delete) plus marking tasks as complete.

## Features

- Add Task: Prompt for title and description; assign unique ID; store in memory
- View Tasks: List all tasks with ID, title, description, and status ([ ] Incomplete, [X] Complete)
- Update Task: Select by ID; update title or description
- Delete Task: Remove by ID with confirmation
- Mark Complete: Toggle completion status by ID

## Installation

1. Make sure you have Python 3.13+ installed
2. Install UV package manager:
   ```bash
   pip install uv
   ```
3. Create a virtual environment:
   ```bash
   uv venv
   ```
4. Activate the virtual environment:
   ```bash
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```

## Running the App

```bash
python src/main.py
```

## Example Commands

Once the app is running, you can use the following commands:
- `/add` - Add a new task
- `/view` - View all tasks
- `/update <id>` - Update a task by ID
- `/delete <id>` - Delete a task by ID
- `/mark <id>` - Mark a task as complete/incomplete
- `/exit` - Exit the application

## Project Structure

```
├── .specify/                 # Spec-Kit Plus configuration
│   └── memory/
│       └── constitution.md   # Project principles and guidelines
├── specs_history/           # Historical specifications
├── src/                     # Python source code
│   └── main.py              # Main application entry point
├── tests/                   # Unit and integration tests
├── history/                 # Prompt History Records
│   └── prompts/             # PHRs organized by stage
└── README.md               # This file
```

## Development

This project follows spec-driven development principles as outlined in the constitution. All features are derived from formal specifications and implemented following clean code practices.

### Technology Stack
- Language: Python 3.13+
- Package Manager: UV
- Testing: Python's unittest or pytest
- AI Tools: Claude Code for code generation/refinement; Spec-Kit Plus for spec management

### Code Quality
- Follows PEP 8 style guidelines
- Includes comprehensive docstrings
- Implements proper error handling
- Maintains small, focused functions with single responsibility
- Uses meaningful variable and function names

## Contributing

1. Create a feature branch from the main branch
2. Follow the spec-driven development process
3. Write tests for new functionality
4. Ensure all tests pass before submitting a pull request
5. Follow the project's constitution and coding standards