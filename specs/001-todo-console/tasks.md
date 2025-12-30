# Tasks: In-Memory Python Todo Console App

**Input**: Design documents from `/specs/001-todo-console/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: Tests are NOT requested in the feature specification, therefore NO test tasks are included.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story?] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3, US4)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, at repository root
- Paths shown below use absolute references from repository root

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [ ] T001 Create src/ directory in repository root
- [ ] T002 Create src/models/ directory for data structures
- [ ] T003 Create src/services/ directory for business logic
- [ ] T004 Create src/cli/ directory for user interface
- [ ] T005 [P] Create src/__init__.py as empty package marker
- [ ] T006 [P] Create src/models/__init__.py as empty package marker
- [ ] T007 [P] Create src/services/__init__.py as empty package marker
- [ ] T008 [P] Create src/cli/__init__.py as empty package marker
- [ ] T009 Create pyproject.toml with project metadata (name: "todo-console", version: "0.1.0", requires-python: ">=3.13")
- [ ] T010 Create .gitignore with Python patterns (__pycache__/, *.pyc, .venv/, *.egg-info/)

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [ ] T011 Create TaskStatus enum in src/models/task_status.py with values INCOMPLETE="incomplete" and COMPLETE="complete"
- [ ] T012 Create Task dataclass in src/models/task.py with fields: id (int), title (str), description (str), status (TaskStatus) and full type hints
- [ ] T013 Update src/models/__init__.py to export Task and TaskStatus classes
- [ ] T014 Create input validation utilities in src/cli/validators.py with functions: validate_non_empty(value: str, field_name: str) -> str, validate_integer(value: str, field_name: str) -> int, validate_menu_choice(choice: str, min_val: int, max_val: int) -> int
- [ ] T015 Create menu display functions in src/cli/menu.py: display_main_menu() -> None, display_tasks(tasks: list[Task]) -> None, display_success(message: str) -> None, display_error(message: str) -> None

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Add and View Tasks (Priority: P1) 🎯 MVP

**Goal**: Enable users to add tasks and view all tasks

**Independent Test**: Launch application, add multiple tasks with different titles and descriptions, view list to confirm all tasks appear with correct details and auto-generated IDs

### Implementation for User Story 1

- [ ] T016 [P] [US1] Create TodoService class in src/services/todo_service.py with __init__ method initializing empty tasks dict (dict[int, Task]) and next_id counter set to 1
- [ ] T017 [US1] Implement add_task(title: str, description: str) -> Task method in TodoService that creates Task with current next_id, status INCOMPLETE, adds to tasks dict, increments next_id, and returns created task
- [ ] T018 [US1] Implement get_all_tasks() -> list[Task] method in TodoService that returns list of all task values from tasks dict
- [ ] T019 [US1] Update src/services/__init__.py to export TodoService class
- [ ] T020 [P] [US1] Create handle_add_task(service: TodoService) -> None function in src/cli/handlers.py that prompts for title and description, validates non-empty inputs using validate_non_empty, calls service.add_task, and displays success message with task ID
- [ ] T021 [P] [US1] Create handle_view_tasks(service: TodoService) -> None function in src/cli/handlers.py that calls service.get_all_tasks, displays "No tasks found" if empty or formatted table with ID/Title/Description/Status columns if tasks exist
- [ ] T022 [US1] Create main application loop in src/main.py: initialize TodoService, display warning about in-memory storage, enter infinite loop displaying main menu (options 1-6), get user choice, dispatch to appropriate handler (add_task for 1, view_tasks for 2, exit for 6), handle invalid choice with error message
- [ ] T023 [US1] Update src/cli/__init__.py to export handler functions (handle_add_task, handle_view_tasks)
- [ ] T024 [US1] Add exit confirmation logic in src/main.py: when user selects option 6, prompt "Are you sure you want to exit? (y/n)", validate y/Y/n/N input, display goodbye message and exit if y, return to menu if n

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - Mark Tasks Complete or Incomplete (Priority: P2)

**Goal**: Enable users to toggle task completion status by ID

**Independent Test**: Add several tasks, mark some as complete, verify status changes in list, mark incomplete again to verify toggle functionality

### Implementation for User Story 2

- [ ] T025 [P] [US2] Implement get_task_by_id(task_id: int) -> Task | None method in TodoService (src/services/todo_service.py) that looks up task in tasks dict and returns Task or None if not found
- [ ] T026 [US2] Implement toggle_task_status(task_id: int) -> bool method in TodoService that calls get_task_by_id, returns False if not found, otherwise toggles task.status between COMPLETE and INCOMPLETE and returns True
- [ ] T027 [US2] Create handle_toggle_status(service: TodoService) -> None function in src/cli/handlers.py that prompts for task ID, validates integer using validate_integer, displays current task details, calls service.toggle_task_status, displays success with new status or error if task not found
- [ ] T028 [US2] Update main application loop in src/main.py to add option 5 "Toggle Task Status" in menu display and dispatcher to call handle_toggle_status when user selects 5
- [ ] T029 [US2] Update src/cli/__init__.py to export handle_toggle_status function

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Update Task Details (Priority: P3)

**Goal**: Enable users to update task title and/or description by ID

**Independent Test**: Create tasks, update their titles and descriptions individually, verify changes persist when viewing task list

### Implementation for User Story 3

- [ ] T030 [US3] Implement update_task(task_id: int, title: str | None = None, description: str | None = None) -> bool method in TodoService (src/services/todo_service.py) that calls get_task_by_id, returns False if not found, updates task.title if title provided, updates task.description if description provided, returns True
- [ ] T031 [US3] Create handle_update_task(service: TodoService) -> None function in src/cli/handlers.py that prompts for task ID, validates integer, displays current task details, prompts for new title (optional - "leave empty to keep current"), prompts for new description (optional), validates at least one field provided and non-empty if provided, calls service.update_task, displays success or error
- [ ] T032 [US3] Update main application loop in src/main.py to add option 3 "Update Task" in menu display and dispatcher to call handle_update_task when user selects 3
- [ ] T033 [US3] Update src/cli/__init__.py to export handle_update_task function

**Checkpoint**: At this point, User Stories 1, 2, AND 3 should all work independently

---

## Phase 6: User Story 4 - Delete Tasks (Priority: P4)

**Goal**: Enable users to delete tasks by ID

**Independent Test**: Create multiple tasks, delete specific tasks by ID, verify they no longer appear in task list while other tasks remain intact

### Implementation for User Story 4

- [ ] T034 [US4] Implement delete_task(task_id: int) -> bool method in TodoService (src/services/todo_service.py) that calls get_task_by_id, returns False if not found, otherwise deletes task from tasks dict using del and returns True
- [ ] T035 [US4] Create handle_delete_task(service: TodoService) -> None function in src/cli/handlers.py that prompts for task ID, validates integer, displays task details, prompts for confirmation "Are you sure you want to delete this task? (y/n)", validates y/Y/n/N input, calls service.delete_task if confirmed, displays success or cancelled message
- [ ] T036 [US4] Update main application loop in src/main.py to add option 4 "Delete Task" in menu display and dispatcher to call handle_delete_task when user selects 4
- [ ] T037 [US4] Update src/cli/__init__.py to export handle_delete_task function

**Checkpoint**: All user stories (1-4) should now be independently functional

---

## Phase 7: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories and project documentation

- [ ] T038 [P] Add error handling try-except blocks in all CLI handlers (src/cli/handlers.py) to catch ValueError from validators and display error messages without crashing
- [ ] T039 [P] Add visual separators and formatting in menu display (src/cli/menu.py): use "=====" dividers, add blank lines for readability, format task table with headers and column alignment
- [ ] T040 [P] Add data loss warnings in src/main.py: display "WARNING: All data is stored in memory only. Your tasks will be lost when you exit." at startup and "REMINDER: All tasks have been deleted from memory." at exit
- [ ] T041 [P] Create README.md in repository root with sections: Project Overview, Features, Requirements (Python 3.13+, UV), Installation (UV setup steps), Running the Application (uv run python src/main.py), Usage (brief description of each menu option), Important Notes (data loss warning), Project Structure (directory layout), Development (constitution reference)
- [ ] T042 [P] Update CLAUDE.md in repository root to include: feature branch (001-todo-console), constitution version (1.0.0), command usage (how to run /sp.specify, /sp.plan, /sp.tasks, /sp.implement), project structure conventions (models/services/cli separation), development workflow (spec → plan → tasks → implement), testing notes (tests optional, not included in Phase 1)
- [ ] T043 Add keyboard interrupt (Ctrl+C) handling in src/main.py main loop to catch KeyboardInterrupt, display goodbye message, and exit gracefully
- [ ] T044 Add input validation for menu choices in src/main.py to handle non-numeric input and out-of-range choices (not 1-6) with error messages
- [ ] T045 Verify all functions have type hints for parameters and return values across all modules (models, services, cli)
- [ ] T046 Verify PEP 8 compliance: line length ≤88 characters, proper indentation (4 spaces), snake_case naming, imports organized (standard library → third-party → local)
- [ ] T047 Test application with edge cases: very long titles (1000+ chars), Unicode characters (emoji, international), special characters (@#$%^&*), whitespace-only input, very large task IDs (10000+), rapid operations (add 100 tasks quickly)

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3-6)**: All depend on Foundational phase completion
  - User stories CAN proceed in parallel (if staffed) once Foundation is complete
  - Or sequentially in priority order (P1 → P2 → P3 → P4)
- **Polish (Phase 7)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - Uses get_task_by_id from service layer (T025 must be done, but T025 is part of US2 phase)
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) - Uses get_task_by_id (will be implemented in US2 or US3)
- **User Story 4 (P4)**: Can start after Foundational (Phase 2) - Uses get_task_by_id (will be implemented in US2, US3, or US4)

**Note**: get_task_by_id is introduced in US2 (T025) but is also needed by US3 and US4. If implementing stories in parallel, implement get_task_by_id in Foundational phase or ensure US2 starts first.

### Within Each User Story

- User Story 1 (Add and View):
  - T016 (TodoService class) MUST complete before T017-T018
  - T017-T018 (service methods) can run in parallel
  - T020-T021 (handlers) can run in parallel after T017-T018 complete
  - T022 (main loop) requires T020-T021 complete
  - T023-T024 can run in parallel after T022 complete

- User Story 2 (Toggle Status):
  - T025 MUST complete before T026
  - T026 MUST complete before T027
  - T027 MUST complete before T028
  - T028 MUST complete before T029

- User Story 3 (Update):
  - T030 MUST complete before T031
  - T031 MUST complete before T032
  - T032 MUST complete before T033

- User Story 4 (Delete):
  - T034 MUST complete before T035
  - T035 MUST complete before T036
  - T036 MUST complete before T037

- Polish Phase:
  - All tasks (T038-T047) can run in parallel as they touch different concerns

### Parallel Opportunities

- **Setup Phase (Phase 1)**: Tasks T005-T008 can run in parallel (all create __init__.py files)
- **Foundational Phase (Phase 2)**: T011-T013 can run in parallel (models), T014-T015 can run in parallel (CLI utilities) after models complete
- **User Story 1**: T016 first, then T017-T018 in parallel, then T020-T021 in parallel, then T023-T024 in parallel
- **Polish Phase**: T038-T042 can all run in parallel (different files), T045-T047 are validation tasks (run after all implementation)
- **Cross-Story Parallel**: After Foundational completes, all user stories (Phase 3-6) can be worked on in parallel by different team members

---

## Parallel Example: Foundational Phase

```bash
# After Setup (Phase 1) completes, launch these tasks in parallel:
# Group 1: Models (can run simultaneously)
Task T011: Create TaskStatus enum
Task T012: Create Task dataclass

# After Group 1 completes:
Task T013: Update models __init__.py

# Group 2: CLI utilities (can run simultaneously after models)
Task T014: Create validators
Task T015: Create menu displays
```

---

## Parallel Example: User Story 1

```bash
# After Foundational (Phase 2) completes:

# Step 1: Create service class structure
Task T016: Create TodoService class

# Step 2: Implement service methods (parallel after T016)
Task T017: Implement add_task method
Task T018: Implement get_all_tasks method

# Step 3: Create handlers (parallel after T017-T018)
Task T020: Create handle_add_task
Task T021: Create handle_view_tasks

# Step 4: Wire main loop (sequential after T020-T021)
Task T022: Create main application loop

# Step 5: Finalize (parallel after T022)
Task T023: Update CLI __init__.py
Task T024: Add exit confirmation
```

---

## Parallel Example: Polish Phase

```bash
# All polish tasks can run in parallel once user stories complete:
Task T038: Add error handling try-except
Task T039: Add visual separators
Task T040: Add data loss warnings
Task T041: Create README.md
Task T042: Update CLAUDE.md
Task T043: Add keyboard interrupt handling
Task T044: Add menu choice validation

# Final validation tasks (sequential after all implementation):
Task T045: Verify type hints
Task T046: Verify PEP 8 compliance
Task T047: Test edge cases
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup (T001-T010)
2. Complete Phase 2: Foundational (T011-T015) - CRITICAL blocking phase
3. Complete Phase 3: User Story 1 (T016-T024)
4. **STOP and VALIDATE**: Test User Story 1 independently
5. Deploy/demo if ready (add and view tasks works!)

**Why MVP First**:
- Delivers core value immediately (add and view tasks)
- Validates architecture and foundation
- Provides working application for early feedback
- User Story 1 alone is a viable product

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready (T001-T015)
2. Add User Story 1 (T016-T024) → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 (T025-T029) → Test independently → Deploy/Demo
4. Add User Story 3 (T030-T033) → Test independently → Deploy/Demo
5. Add User Story 4 (T034-T037) → Test independently → Deploy/Demo
6. Polish (T038-T047) → Final release

**Benefits**:
- Each story adds value without breaking previous stories
- Can stop at any point with working application
- Allows for user feedback between stories
- Reduces risk (small increments easier to test)

### Parallel Team Strategy

With multiple developers:

1. **Team completes Setup + Foundational together** (T001-T015)
2. **Once Foundational is done, assign user stories**:
   - Developer A: User Story 1 (T016-T024) - Priority 1
   - Developer B: User Story 2 (T025-T029) - Priority 2
   - Developer C: User Story 3 (T030-T033) - Priority 3
   - Developer D: User Story 4 (T034-T037) - Priority 4
3. **Stories complete and integrate independently**
4. **Team works on Polish together** (T038-T047)

**Important**: Developer B should implement T025 (get_task_by_id) early and commit so Developers C and D can use it, OR move T025 into Foundational phase.

---

## Notes

- **[P] tasks** = different files, no dependencies, can run in parallel
- **[Story] label** maps task to specific user story for traceability
- Each user story should be independently completable and testable
- **Tests are NOT included** as they were not requested in the specification
- Commit after each task or logical group of parallel tasks
- Stop at any checkpoint to validate story independently
- **Avoid**: vague tasks, same file conflicts, cross-story dependencies that break independence
- Total Tasks: 47 (10 Setup + 5 Foundational + 9 US1 + 5 US2 + 4 US3 + 4 US4 + 10 Polish)
- Estimated MVP (US1 only): 24 tasks (10 + 5 + 9)
- Estimated Full Feature: 47 tasks

---

## Task Execution Checklist

Before starting implementation (`/sp.implement`):

- [ ] All design documents reviewed (plan.md, data-model.md, contracts/)
- [ ] User story priorities understood (P1 most critical)
- [ ] Project structure clear (models/services/cli separation)
- [ ] Constitution principles reviewed (v1.0.0)
- [ ] Development environment ready (Python 3.13+, UV installed)
- [ ] Git branch `001-todo-console` checked out
- [ ] Ready to start with Phase 1: Setup

During implementation:

- [ ] Follow task order (Phase 1 → 2 → 3 → 4 → 5 → 6 → 7)
- [ ] Complete entire Foundational phase before starting any user story
- [ ] Test each user story independently at its checkpoint
- [ ] Add type hints to all functions
- [ ] Follow PEP 8 style guidelines
- [ ] Handle all errors gracefully (no crashes)
- [ ] Update __init__.py files when adding new modules

After implementation:

- [ ] All 47 tasks marked complete
- [ ] Application runs without errors
- [ ] All user stories work independently
- [ ] README.md and CLAUDE.md updated
- [ ] Edge cases tested
- [ ] Ready for final validation and demo
