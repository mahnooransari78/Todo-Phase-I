---
description: "Task list for Todo App v2.0 - Interactive Arrow-Key Menu Implementation"
---

# Tasks: Todo App v2.0 - Interactive Arrow-Key Menu

**Input**: Design documents from `/specs/master/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: The examples below include test tasks. Tests are OPTIONAL - only include them if explicitly requested in the feature specification.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- **Web app**: `backend/src/`, `frontend/src/`
- **Mobile**: `api/src/`, `ios/src/` or `android/src/`
- Paths shown below assume single project - adjust based on plan.md structure

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [X] T001 Create project structure per implementation plan: src/ and tests/ directories
- [X] T002 [P] Create src/main.py file as main application entry point with menu loop
- [X] T003 [P] Create src/todo.py file for Task class and TodoManager class (reused from v1)
- [X] T004 [P] Create src/menu.py file for InteractiveMenu class
- [X] T005 [P] Create src/input_handler.py file for cross-platform keyboard input

---
## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [X] T006 [P] Implement basic InteractiveMenu class in src/menu.py with menu options
- [X] T007 [P] Implement MenuOption class in src/menu.py with text, function, and visibility attributes
- [X] T008 [P] Implement display_menu() method with visual indication of current selection in src/menu.py
- [X] T009 [P] Implement navigate_up() and navigate_down() methods with wrapping in src/menu.py
- [X] T010 [P] Implement select_option() method in src/menu.py
- [X] T011 [P] Implement cross-platform keyboard input handling in src/input_handler.py
- [X] T012 [P] Implement arrow key detection for menu navigation in src/input_handler.py
- [X] T013 [P] Implement Enter, Q, and Esc key detection in src/input_handler.py
- [X] T014 [P] Connect input handler to menu navigation in src/main.py
- [X] T015 [P] Implement main menu loop in src/main.py with menu display and input handling

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---
## Phase 3: User Story 1 - Navigate Main Menu (Priority: P1) 🎯 MVP

**Goal**: Implement interactive menu with arrow key navigation, Enter selection, Q/Esc exit

**Independent Test**: User can run the app, see the main menu, use ↑ ↓ arrow keys to highlight options, and press Enter to select.

### Tests for User Story 1 (OPTIONAL - only if tests requested) ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [ ] T016 [P] [US1] Unit test for InteractiveMenu class initialization in tests/unit/test_menu.py
- [ ] T017 [P] [US1] Unit test for menu navigation (up/down) in tests/unit/test_menu.py
- [ ] T018 [P] [US1] Unit test for menu selection in tests/unit/test_menu.py
- [ ] T019 [P] [US1] Unit test for input handler keyboard detection in tests/unit/test_input.py

### Implementation for User Story 1

- [X] T020 [P] [US1] Implement main menu options: "Add Task", "View Tasks", "Update Task", "Delete Task", "Mark Complete", "Exit" in src/menu.py
- [X] T021 [US1] Implement visual highlighting of current menu selection in src/menu.py
- [X] T022 [US1] Connect arrow key input to menu navigation in src/main.py
- [X] T023 [US1] Connect Enter key to menu selection in src/main.py
- [X] T024 [US1] Connect Q and Esc keys to exit functionality in src/main.py
- [X] T025 [US1] Implement clear screen/refresh functionality in src/main.py

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---
## Phase 4: User Story 2 - Add New Task via Menu (Priority: P1)

**Goal**: Allow users to add new tasks using the interactive menu

**Independent Test**: User can navigate to "Add Task" option, select it, enter title and description, and see the task added with a unique ID.

### Tests for User Story 2 (OPTIONAL - only if tests requested) ⚠️

- [ ] T026 [P] [US2] Unit test for add task via menu functionality in tests/unit/test_menu.py

### Implementation for User Story 2

- [X] T027 [P] [US2] Implement add_task option in main menu with function reference in src/menu.py
- [X] T028 [US2] Implement add task workflow: prompt for title and description in src/menu.py
- [X] T029 [US2] Connect add task workflow to TodoManager.add_task() in src/menu.py
- [X] T030 [US2] Return to main menu after task is added in src/menu.py
- [X] T031 [US2] Handle empty input validation for add task in src/menu.py

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---
## Phase 5: User Story 3 - View All Tasks via Menu (Priority: P1)

**Goal**: Allow users to view all tasks using the interactive menu

**Independent Test**: User can navigate to "View Tasks" option, select it, and see all tasks with their status.

### Tests for User Story 3 (OPTIONAL - only if tests requested) ⚠️

- [ ] T032 [P] [US3] Unit test for view tasks via menu functionality in tests/unit/test_menu.py

### Implementation for User Story 3

- [X] T033 [P] [US3] Implement view_tasks option in main menu with function reference in src/menu.py
- [X] T034 [US3] Implement view tasks display with ID, title, description, status in src/menu.py
- [X] T035 [US3] Handle "no tasks found" case in view tasks display in src/menu.py
- [X] T036 [US3] Connect view tasks to TodoManager.view_tasks() in src/menu.py
- [X] T037 [US3] Return to main menu after viewing tasks in src/menu.py

**Checkpoint**: At this point, User Stories 1, 2, and 3 should all work independently

---
## Phase 6: User Story 6 - Mark Task Complete via Menu (Priority: P1)

**Goal**: Allow users to track which tasks they have completed using the interactive menu

**Independent Test**: User can navigate to "Mark Complete" option, select it, provide task ID, and see the task's completion status toggled.

### Tests for User Story 6 (OPTIONAL - only if tests requested) ⚠️

- [ ] T038 [P] [US6] Unit test for mark task complete via menu functionality in tests/unit/test_menu.py

### Implementation for User Story 6

- [X] T039 [P] [US6] Implement mark_task option in main menu with function reference in src/menu.py
- [X] T040 [US6] Implement mark task workflow: prompt for task ID in src/menu.py
- [X] T041 [US6] Connect mark task workflow to TodoManager.mark_task() in src/menu.py
- [X] T042 [US6] Return to main menu after marking task in src/menu.py
- [X] T043 [US6] Handle invalid task ID error in mark task workflow in src/menu.py

**Checkpoint**: At this point, User Stories 1, 2, 3, and 6 should all work independently

---
## Phase 7: User Story 4 - Update Existing Task via Menu (Priority: P2)

**Goal**: Allow users to modify task details using the interactive menu

**Independent Test**: User can navigate to "Update Task" option, select it, provide task ID and new details, and see the task updated.

### Tests for User Story 4 (OPTIONAL - only if tests requested) ⚠️

- [ ] T044 [P] [US4] Unit test for update task via menu functionality in tests/unit/test_menu.py

### Implementation for User Story 4

- [X] T045 [P] [US4] Implement update_task option in main menu with function reference in src/menu.py
- [X] T046 [US4] Implement update task workflow: prompt for task ID, new title, new description in src/menu.py
- [X] T047 [US4] Connect update task workflow to TodoManager.update_task() in src/menu.py
- [X] T048 [US4] Return to main menu after updating task in src/menu.py
- [X] T049 [US4] Handle invalid task ID and empty input validation in update task workflow in src/menu.py

**Checkpoint**: At this point, User Stories 1, 2, 3, 4, and 6 should all work independently

---
## Phase 8: User Story 5 - Delete Task via Menu (Priority: P2)

**Goal**: Allow users to remove tasks using the interactive menu

**Independent Test**: User can navigate to "Delete Task" option, select it, provide task ID, and see the task removed.

### Tests for User Story 5 (OPTIONAL - only if tests requested) ⚠️

- [ ] T050 [P] [US5] Unit test for delete task via menu functionality in tests/unit/test_menu.py

### Implementation for User Story 5

- [X] T051 [P] [US5] Implement delete_task option in main menu with function reference in src/menu.py
- [X] T052 [US5] Implement delete task workflow: prompt for task ID with confirmation in src/menu.py
- [X] T053 [US5] Connect delete task workflow to TodoManager.delete_task() in src/menu.py
- [X] T054 [US5] Return to main menu after deleting task in src/menu.py
- [X] T055 [US5] Handle invalid task ID error in delete task workflow in src/menu.py

**Checkpoint**: All user stories should now be independently functional

---
## Phase 9: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [X] T056 [P] Implement error handling for invalid inputs in all menu operations in src/menu.py
- [X] T057 [P] Implement graceful error handling for all menu operations in src/menu.py
- [X] T058 [P] Add clear error messages for invalid inputs in src/menu.py
- [X] T059 [P] Implement input validation for all operations in src/menu.py
- [X] T060 [P] Add docstrings to all classes and methods in src/menu.py and src/input_handler.py
- [X] T061 [P] Implement cross-platform compatibility for all keyboard inputs in src/input_handler.py
- [X] T062 [P] Add comprehensive unit tests for all functionality in tests/unit/
- [X] T063 [P] Add integration tests for complete user flows in tests/integration/
- [X] T064 [P] Ensure all slash commands from v1 are completely removed in src/main.py
- [X] T065 [P] Add proper exit message when user exits the application in src/main.py

---
## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 3 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 6 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 4 (P2)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 5 (P2)**: Can start after Foundational (Phase 2) - No dependencies on other stories

### Within Each User Story

- Tests (if included) MUST be written and FAIL before implementation
- Models before services
- Services before endpoints
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- All tests for a user story marked [P] can run in parallel
- Models within a story marked [P] can run in parallel
- Different user stories can be worked on in parallel by different team members

---
## Parallel Example: User Story 1

```bash
# Launch all tests for User Story 1 together (if tests requested):
Task: "Unit test for InteractiveMenu class initialization in tests/unit/test_menu.py"
Task: "Unit test for menu navigation (up/down) in tests/unit/test_menu.py"

# Launch all implementation tasks for User Story 1 together:
Task: "Implement main menu options: Add Task, View Tasks, etc. in src/menu.py"
Task: "Implement visual highlighting of current menu selection in src/menu.py"
```

---
## Implementation Strategy

### MVP First (User Stories 1, 2, 3, 6 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1 (Navigate Main Menu)
4. Complete Phase 4: User Story 2 (Add Task via Menu)
5. Complete Phase 5: User Story 3 (View Tasks via Menu)
6. Complete Phase 6: User Story 6 (Mark Complete via Menu)
7. **STOP and VALIDATE**: Test core functionality independently
8. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (Navigation only!)
3. Add User Story 2 → Test independently → Deploy/Demo (Add feature!)
4. Add User Story 3 → Test independently → Deploy/Demo (View feature!)
5. Add User Story 6 → Test independently → Deploy/Demo (Core functionality!)
6. Add User Stories 4 & 5 → Test independently → Complete app
7. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
   - Developer D: User Story 6
   - Developer E: User Story 4
   - Developer F: User Story 5
3. Stories complete and integrate independently

---
## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Verify tests fail before implementing
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence