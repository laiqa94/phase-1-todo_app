# Implementation Plan: In-Memory Python Todo Console App

**Branch**: `001-todo-console` | **Date**: 2025-12-30 | **Spec**: [spec.md](./spec.md)
**Input**: Feature specification from `/specs/001-todo-console/spec.md`
**Constitution Version**: 1.0.0

## Summary

Build a command-line todo application that stores tasks in memory only, following Python 3.13+ best practices and PEP 8 standards. The application will provide five core operations (add, view, update, delete, toggle status) through a simple console interface with numbered menu navigation. All data will be stored in Python data structures (dataclasses) with no persistence, and the codebase will follow strict separation of concerns (models, services, CLI).

**Technical Approach**: Single-project Python application using dataclasses for the Task model, a TodoService class for business logic, and a CLI module for user interaction. The application will use only Python standard library with no external dependencies beyond UV for environment management.

## Technical Context

**Language/Version**: Python 3.13+
**Primary Dependencies**: None (Python standard library only)
**Storage**: In-memory only (Python lists/dictionaries, no persistence)
**Testing**: pytest (optional, only if tests explicitly requested)
**Target Platform**: Cross-platform console (Windows, macOS, Linux)
**Project Type**: Single project (console application)
**Performance Goals**: <1 second response for all operations with up to 1000 tasks
**Constraints**: <2 seconds startup time, <100MB memory for 10,000 tasks, 100% graceful error handling
**Scale/Scope**: Support 10,000 tasks per session without performance degradation

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

### ✅ I. Spec-Driven Development First

- [x] Specification completed via `/sp.specify` (spec.md exists)
- [x] Planning in progress via `/sp.plan` (this document)
- [x] Tasks will be generated via `/sp.tasks` after plan approval
- [x] Implementation will occur via `/sp.implement` after task approval

**Status**: COMPLIANT

### ✅ II. Clean Python Code

- [x] Python 3.13+ specified as language version
- [x] Type hints will be used for all functions and class attributes
- [x] PEP 8 compliance documented as requirement
- [x] Dataclasses specified for structured data (Task model)
- [x] No external dependencies (standard library only)
- [x] Function design limits: max 30 lines, max 5 parameters

**Status**: COMPLIANT

### ✅ III. In-Memory Only

- [x] No database connections or ORM usage
- [x] No file I/O for data persistence
- [x] Data stored in Python data structures (lists, dictionaries, dataclasses)
- [x] Application state resets on exit

**Status**: COMPLIANT

### ✅ IV. Simple CLI Interaction

- [x] Built-in `input()` for user input
- [x] Built-in `print()` for output
- [x] Numbered menu interface specified
- [x] No external UI libraries (rich, curses, etc.)
- [x] Input validation at CLI boundary

**Status**: COMPLIANT

### ✅ V. Separation of Concerns

- [x] `src/models/` for data structures (Task, TaskStatus)
- [x] `src/services/` for business logic (TodoService)
- [x] `src/cli/` for user interaction (menu, input/output)
- [x] `src/main.py` for application entry point

**Status**: COMPLIANT

### ✅ VI. Extensibility First

- [x] Service layer designed to be storage-agnostic (easy to add persistence later)
- [x] CLI layer thin and focused (easy to add web API later)
- [x] Task model flexible (easy to add fields like priority, due_date)
- [x] No hardcoded values that would prevent future enhancements

**Status**: COMPLIANT

### Constitution Compliance Summary

**Overall Status**: ✅ **FULLY COMPLIANT**

All six core principles are satisfied by the planned architecture. No violations to track.

## Project Structure

### Documentation (this feature)

```text
specs/001-todo-console/
├── spec.md              # Feature specification (completed)
├── plan.md              # This file (in progress)
├── research.md          # Phase 0 output (will be created)
├── data-model.md        # Phase 1 output (will be created)
├── quickstart.md        # Phase 1 output (will be created)
├── contracts/           # Phase 1 output (will be created)
│   └── cli-interface.md # CLI interface contract
└── checklists/
    └── requirements.md  # Quality checklist (completed)
```

### Source Code (repository root)

```text
src/
├── __init__.py          # Package marker
├── models/
│   ├── __init__.py      # Export Task, TaskStatus
│   ├── task.py          # Task dataclass definition
│   └── task_status.py   # TaskStatus enum definition
├── services/
│   ├── __init__.py      # Export TodoService
│   └── todo_service.py  # Business logic (add, update, delete, list, toggle)
├── cli/
│   ├── __init__.py      # Export CLIApp
│   ├── menu.py          # Menu display and navigation logic
│   ├── handlers.py      # Command handlers for each operation
│   └── validators.py    # Input validation utilities
└── main.py              # Application entry point and main loop

tests/                   # Optional (only if tests requested)
├── __init__.py
├── unit/
│   ├── __init__.py
│   ├── test_models.py
│   └── test_services.py
└── integration/
    ├── __init__.py
    └── test_cli_flows.py

# Project configuration files (repository root)
pyproject.toml           # UV project configuration
README.md                # Setup and usage instructions
CLAUDE.md                # Claude Code CLI usage instructions (existing)
.gitignore               # Git ignore patterns
```

**Structure Decision**: Selected **Option 1: Single project** structure as this is a standalone console application with no web, mobile, or multi-service components. The structure follows the constitution's required organization (models, services, cli, main.py) and provides clear separation of concerns. Tests directory is included but will only be populated if tests are explicitly requested during task generation.

## Complexity Tracking

> **No complexity violations detected. This table is empty.**

All architecture decisions align with constitution principles. No justification required.

## Phase 0: Research & Analysis

**Goal**: Resolve any technical uncertainties and establish best practices for Python 3.13+ console applications.

### Research Areas

Since all technical context fields are resolved and the requirements are clear, Phase 0 research will focus on best practices validation:

1. **Python 3.13+ Best Practices**
   - Research: Confirm best practices for dataclasses with type hints
   - Research: Identify any new Python 3.13 features that could improve code quality
   - Research: Validate PEP 8 compliance strategies

2. **Console Application Patterns**
   - Research: Best practices for input validation in console applications
   - Research: Error handling patterns for user-facing CLI applications
   - Research: Menu navigation patterns (numbered vs named commands)

3. **In-Memory Data Management**
   - Research: Efficient data structures for task storage (list vs dict)
   - Research: ID generation strategies (counter vs UUID)
   - Research: Memory efficiency considerations for large task lists

**Output**: `research.md` documenting findings and confirming architecture decisions

## Phase 1: Design Artifacts

**Prerequisites**: Phase 0 research complete

### 1. Data Model Design (`data-model.md`)

**Entities**:

- **TaskStatus** (Enum)
  - Values: INCOMPLETE, COMPLETE
  - Purpose: Type-safe status representation

- **Task** (Dataclass)
  - Fields: id (int), title (str), description (str), status (TaskStatus)
  - Validation: title and description non-empty, id positive integer
  - Immutability: Fields can be updated via service methods

- **TodoService** (Class)
  - State: tasks (list or dict), next_id (int)
  - Operations: add_task, get_all_tasks, get_task_by_id, update_task, delete_task, toggle_status
  - Returns: Result objects or raise custom exceptions

**Relationships**:
- TodoService manages a collection of Task instances
- Task instances are created and manipulated only through TodoService
- CLI layer interacts only with TodoService, never directly with Task storage

### 2. CLI Interface Contract (`contracts/cli-interface.md`)

**Main Menu Options**:
1. Add Task
2. View All Tasks
3. Update Task
4. Delete Task
5. Toggle Task Status
6. Exit

**Input/Output Contracts**:

- **Add Task**
  - Input: Title (string), Description (string)
  - Output: Success message with new task ID, or error message
  - Validation: Non-empty title and description

- **View All Tasks**
  - Input: None
  - Output: Formatted list of all tasks or "No tasks found" message
  - Format: ID | Title | Description | Status

- **Update Task**
  - Input: Task ID (integer), New Title (optional), New Description (optional)
  - Output: Success message or error message ("Task ID not found", "Invalid ID format")
  - Validation: At least one field must be updated, non-empty values

- **Delete Task**
  - Input: Task ID (integer)
  - Output: Success message or error message ("Task ID not found", "Invalid ID format")

- **Toggle Task Status**
  - Input: Task ID (integer)
  - Output: Success message with new status or error message ("Task ID not found", "Invalid ID format")

**Error Handling**:
- Invalid menu choice: Display error, redisplay menu
- Invalid task ID: Display "Task ID not found", return to menu
- Non-numeric ID: Display "Invalid ID format", return to menu
- Empty input: Display "Field cannot be empty", retry input

### 3. Quickstart Guide (`quickstart.md`)

**Setup Steps**:
1. Install Python 3.13+
2. Install UV: `curl -LsSf https://astral.sh/uv/install.sh | sh` (Unix) or download from GitHub (Windows)
3. Clone repository
4. Navigate to project directory
5. Create virtual environment: `uv venv`
6. Activate virtual environment
7. Run application: `uv run python src/main.py`

**Usage Examples**:
- Adding a task
- Viewing tasks
- Updating a task
- Deleting a task
- Toggling task status
- Exiting the application

**Troubleshooting**:
- Python version issues
- UV installation issues
- Module import errors

## Implementation Steps Overview

The detailed tasks will be generated by `/sp.tasks`, but here's the high-level implementation flow:

### Step 1: Project Setup
- Initialize UV project with `pyproject.toml`
- Create directory structure (src/, src/models/, src/services/, src/cli/)
- Create all `__init__.py` files
- Create `.gitignore` file

### Step 2: Core Data Model
- Implement `TaskStatus` enum in `src/models/task_status.py`
- Implement `Task` dataclass in `src/models/task.py`
- Add type hints for all fields
- Export models in `src/models/__init__.py`

### Step 3: Business Logic Layer
- Implement `TodoService` class in `src/services/todo_service.py`
  - Initialize with empty task list and next_id counter
  - Implement `add_task(title: str, description: str) -> Task`
  - Implement `get_all_tasks() -> list[Task]`
  - Implement `get_task_by_id(task_id: int) -> Task | None`
  - Implement `update_task(task_id: int, title: str | None, description: str | None) -> bool`
  - Implement `delete_task(task_id: int) -> bool`
  - Implement `toggle_task_status(task_id: int) -> bool`
- Export service in `src/services/__init__.py`

### Step 4: Input Validation Utilities
- Implement validation functions in `src/cli/validators.py`
  - `validate_non_empty(value: str, field_name: str) -> str`
  - `validate_integer(value: str, field_name: str) -> int`
  - `validate_menu_choice(choice: str, min_val: int, max_val: int) -> int`

### Step 5: CLI Menu System
- Implement menu display in `src/cli/menu.py`
  - `display_main_menu() -> None`
  - `display_tasks(tasks: list[Task]) -> None`
  - `display_success(message: str) -> None`
  - `display_error(message: str) -> None`

### Step 6: Command Handlers
- Implement command handlers in `src/cli/handlers.py`
  - `handle_add_task(service: TodoService) -> None`
  - `handle_view_tasks(service: TodoService) -> None`
  - `handle_update_task(service: TodoService) -> None`
  - `handle_delete_task(service: TodoService) -> None`
  - `handle_toggle_status(service: TodoService) -> None`

### Step 7: Main Application Loop
- Implement entry point in `src/main.py`
  - Initialize TodoService
  - Display welcome message and data warning
  - Enter main loop with menu display and command dispatch
  - Handle exit gracefully

### Step 8: Error Handling
- Add try-except blocks for input validation in CLI handlers
- Ensure no user input can crash the application
- Provide helpful error messages for all failure cases

### Step 9: Documentation
- Create `README.md` with setup and run instructions
- Update `CLAUDE.md` with Claude Code CLI usage (if needed)
- Ensure all code has inline comments for complex logic

### Step 10: Testing (Optional)
- Only if tests are explicitly requested in `/sp.tasks`
- Unit tests for TodoService methods
- Integration tests for CLI flows
- Run tests and ensure all pass

## Key Design Decisions

### Decision 1: Task Storage Structure

**Chosen**: Dictionary with task ID as key (`dict[int, Task]`)

**Rationale**:
- O(1) lookup by ID for get, update, delete, toggle operations
- Memory efficient for the target scale (10,000 tasks)
- Natural fit for unique ID-based operations

**Alternatives Considered**:
- List with linear search: O(n) lookup, simpler but slower
- OrderedDict: No significant benefit over dict in Python 3.7+

**Impact**: Faster operations, slightly more complex ID generation logic

---

### Decision 2: ID Generation Strategy

**Chosen**: Sequential integer counter starting from 1

**Rationale**:
- Simple and predictable for users
- No dependencies (unlike UUID)
- IDs are short and easy to type
- Meets requirement for "unique integer IDs"

**Alternatives Considered**:
- UUID: Overly complex for in-memory application
- Random integers: Risk of collisions, harder to reason about

**Impact**: Simple implementation, user-friendly IDs

---

### Decision 3: Error Handling Approach

**Chosen**: Return boolean/None from service methods, handle errors in CLI layer

**Rationale**:
- Keeps service layer simple and focused on business logic
- CLI layer controls user-facing error messages
- No exceptions for expected failures (e.g., task not found)

**Alternatives Considered**:
- Raise custom exceptions: More complex, no significant benefit for this scale
- Return Result objects: Over-engineered for simple operations

**Impact**: Clear error handling boundaries, simple service layer

---

### Decision 4: Menu Navigation

**Chosen**: Numbered menu options (1-6)

**Rationale**:
- Aligns with constitution requirement for "numbered menus"
- Intuitive for non-technical users
- Easy to validate input (integer in range)

**Alternatives Considered**:
- Named commands: More typing, higher error rate
- Both numbers and names: Unnecessary complexity

**Impact**: Simple, user-friendly interface

## Risks & Mitigations

### Risk 1: Memory Limitations with Large Task Lists

**Risk**: Performance degradation or memory issues with 10,000+ tasks

**Likelihood**: Low (Python handles 10k objects easily)

**Mitigation**:
- Use dict for O(1) lookups
- Avoid unnecessary data copying
- Test with large datasets during validation
- Document recommended task limits in README

### Risk 2: Input Validation Gaps

**Risk**: Unexpected input patterns bypassing validation

**Likelihood**: Medium (user input is unpredictable)

**Mitigation**:
- Comprehensive input validation in validators.py
- Try-except blocks for all input parsing
- Test with edge cases (unicode, special chars, very long strings)
- Never trust user input

### Risk 3: User Confusion about Data Loss

**Risk**: Users don't understand data is lost on exit

**Likelihood**: High (common expectation that apps persist data)

**Mitigation**:
- Display warning on application startup
- Display confirmation message on exit
- Document behavior clearly in README
- Consider adding confirmation before exit

## Next Steps

1. **Review and Approve Plan**: User reviews this plan and approves
2. **Generate Tasks**: Run `/sp.tasks` to create detailed task breakdown
3. **Implementation**: Run `/sp.implement` to execute tasks
4. **Validation**: Verify all acceptance scenarios from spec.md

## Notes

- This plan follows the spec-driven development workflow defined in constitution v1.0.0
- All design decisions align with the six core principles
- No external dependencies required (Python standard library only)
- Testing is optional unless explicitly requested during task generation
- Architecture is designed for easy extensibility (persistence, web API, additional features)
