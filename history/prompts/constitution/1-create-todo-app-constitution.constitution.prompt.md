---
id: 1
title: Create Todo App Constitution
stage: constitution
date: 2025-12-31
surface: agent
model: claude-sonnet-4-5-20250929
feature: none
branch: master
user: Claude User
command: sp.constitution
labels: [constitution, todo-app, setup]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
 - .specify/memory/constitution.md
tests:
 - none
---

## Prompt

```text
Project Constitution: Todo In-Memory Python Console App
1. Project Overview
Mission Statement
This project aims to create a simple, efficient, in-memory command-line todo application in Python. The app will manage tasks without persistent storage, focusing on core CRUD operations (Create, Read, Update, Delete) plus marking tasks as complete. It serves as a demonstration of spec-driven development using AI-assisted tools like Claude Code and Spec-Kit Plus, emphasizing clean code, modularity, and best practices.
Scope

In Scope: Basic task management features (Add, Delete, Update, View, Mark Complete). Tasks include title, description, and completion status. All data stored in memory (e.g., a list or dictionary).
Out of Scope: Persistent storage (e.g., files, databases), user authentication, GUI, advanced features like due dates, priorities, or categories.
Assumptions: The app runs in a console environment. Users interact via text commands. No external dependencies beyond standard Python libraries unless specified.

Success Criteria

Fully functional console app demonstrating all 5 basic features.
Adherence to spec-driven development: All features derived from iterative specs in the specs_history folder.
Clean, testable code with proper structure.
Repository setup with all required deliverables.

2. Development Principles
Spec-Driven Development

Use Spec-Kit Plus to generate and refine specifications iteratively.
Start with high-level specs, break down into feature-level specs, then implementation specs.
Track all spec versions in specs_history/ (e.g., spec_v1.md, spec_v2.md).
Claude Code will assist in generating code based on specs, ensuring alignment.

Clean Code Principles

Follow PEP 8 style guidelines.
Use meaningful variable/function names.
Keep functions small and single-responsibility (SRP).
Include docstrings for modules, classes, and functions.
Handle errors gracefully (e.g., invalid inputs).
No global variables; prefer encapsulation.

Testing and Quality

Include unit tests in /src/tests/ using Python's unittest or pytest.
Aim for 80%+ code coverage on core logic.
Validate inputs to prevent crashes.
Ensure idempotency where applicable (e.g., marking complete multiple times).

Technology Stack

Package Manager: UV (for dependency management and virtual environments).
Language: Python 3.13+.
AI Tools: Claude Code for code generation/refinement; Spec-Kit Plus for spec management.
Dependencies: Minimal – use built-in modules (e.g., sys, os). If needed, add third-party libs via UV (e.g., click for CLI if specs evolve).
Environment: Console-only; no web/server components.

File Descriptions

constitution.md: Defines project guidelines (this document).
specs_history/: Chronological specs for traceability.
src/: Python code organized by modules.
README.md: Includes installation (e.g., uv venv, uv pip install), running the app (python src/main.py), and example commands.
CLAUDE.md: Prompts and guidelines for integrating Claude Code (e.g., "Generate code for adding a task based on spec_vX").

4. Features and Specifications
High-Level Features

Add Task: Prompt for title and description; assign unique ID; store in memory.
View Tasks: List all tasks with ID, title, description, and status (e.g., [ ] Incomplete, [X] Complete).
Update Task: Select by ID; update title or description.
Delete Task: Remove by ID.
Mark Complete: Toggle completion status by ID.

Implementation Guidelines

Use a Task class with attributes: id (int), title (str), description (str), completed (bool).
Use a TodoManager class to handle the list of tasks and operations.
Console loop: Accept commands like /add, /view, /update <id>, /delete <id>, /mark <id>, /exit.
Error handling: Invalid IDs, empty inputs.

Iteration Process

Start with initial spec.
Use Spec-Kit Plus to refine based on feedback.
Generate code snippets with Claude Code.
Test and commit iteratively.
```

## Response snapshot

Created a comprehensive project constitution for the Todo In-Memory Python Console App with six core principles:
1. Spec-Driven Development - All features must be derived from formal specifications
2. Clean Code and PEP 8 Compliance - Following Python best practices
3. Test-First Development - TDD with 80%+ code coverage
4. Minimal Dependencies - Using only standard Python libraries
5. Console-First Interface - Text-based command-line interface
6. In-Memory Data Management - All data stored in memory, no persistent storage

The constitution also includes Development Standards, Implementation Guidelines, and Governance sections with specific requirements for the technology stack, code quality, testing standards, and architectural constraints.

## Outcome

- ✅ Impact: Created foundational project constitution document that will guide all future development
- 🧪 Tests: No tests created yet, constitution is a governance document
- 📁 Files: Created/updated .specify/memory/constitution.md with complete constitution
- 🔁 Next prompts: Implement the todo app based on this constitution
- 🧠 Reflection: The constitution captures all the key requirements from the user input and establishes clear development guidelines

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): Begin implementing the todo app features based on the constitution