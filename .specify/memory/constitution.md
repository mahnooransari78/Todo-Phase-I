<!--
Sync Impact Report:
- Version change: 0.1.0 → 1.0.0
- Modified principles: All principles were newly defined for this project
- Added sections: Core Principles, Development Standards, Implementation Guidelines, Governance
- Removed sections: None (new constitution)
- Templates requiring updates: ✅ Updated
- Follow-up TODOs: None
-->
# Todo In-Memory Python Console App Constitution

## Core Principles

### I. Spec-Driven Development
All features and implementations must be derived from and aligned with formal specifications. Start with high-level specs, break down into feature-level specs, then implementation specs. All changes must be traceable back to a specification requirement.

### II. Clean Code and PEP 8 Compliance
Follow PEP 8 style guidelines with meaningful variable and function names. Keep functions small and single-responsibility (SRP). Include docstrings for modules, classes, and functions. Handle errors gracefully and avoid global variables in favor of encapsulation.

### III. Test-First Development (NON-NEGOTIABLE)
TDD is mandatory: Tests written before implementation, following Red-Green-Refactor cycle. Aim for 80%+ code coverage on core logic. Validate inputs to prevent crashes and ensure idempotency where applicable.

### IV. Minimal Dependencies
Use only standard Python libraries unless absolutely necessary. Prefer built-in modules (sys, os, etc.) over external dependencies. If third-party libraries are needed, add them via UV package manager.

### V. Console-First Interface
Design for command-line interface with text-based input/output. Support commands like /add, /view, /update, /delete, /mark, /exit. Ensure clear, readable output formatting with consistent status indicators.

### VI. In-Memory Data Management
Store all data in memory using appropriate data structures (lists, dictionaries). Do not implement persistent storage in this version. Focus on core CRUD operations and task management functionality.

## Development Standards

### Technology Stack
- Language: Python 3.13+
- Package Manager: UV for dependency management and virtual environments
- Testing: Python's unittest or pytest framework
- AI Tools: Claude Code for code generation/refinement; Spec-Kit Plus for spec management
- Environment: Console-only; no web/server components

### Code Quality Requirements
- Follow PEP 8 guidelines strictly
- Include comprehensive docstrings for all modules, classes, and functions
- Implement proper error handling for invalid inputs and edge cases
- Maintain small, focused functions with single responsibility
- Use meaningful variable and function names that clearly express intent

### Testing Standards
- Include unit tests in /src/tests/ using Python's unittest or pytest
- Achieve 80%+ code coverage on core logic
- Test all five core operations: Add, View, Update, Delete, Mark Complete
- Validate input handling and error scenarios
- Ensure idempotency where applicable (e.g., marking complete multiple times)

## Implementation Guidelines

### Core Data Structures
- Use a Task class with attributes: id (int), title (str), description (str), completed (bool)
- Use a TodoManager class to handle the list of tasks and operations
- Implement console loop to accept commands with proper error handling
- Support error handling for invalid IDs, empty inputs, and out-of-range selections

### Feature Requirements
- Add Task: Prompt for title and description; assign unique ID; store in memory
- View Tasks: List all tasks with ID, title, description, and status ([ ] Incomplete, [X] Complete)
- Update Task: Select by ID; update title or description
- Delete Task: Remove by ID with confirmation
- Mark Complete: Toggle completion status by ID

### Architecture Constraints
- All data stored in memory (no persistent storage)
- No user authentication required
- No GUI implementation
- No advanced features like due dates, priorities, or categories
- Console-only interaction model

## Governance

This constitution serves as the authoritative guide for all development decisions in the Todo In-Memory Python Console App project. All code changes, feature additions, and architectural decisions must align with these principles. Amendments to this constitution require explicit documentation of the change, its rationale, and impact assessment. All pull requests and code reviews must verify compliance with these principles before approval.

**Version**: 1.0.0 | **Ratified**: 2025-12-31 | **Last Amended**: 2025-12-31
