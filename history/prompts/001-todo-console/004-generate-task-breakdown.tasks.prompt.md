---
id: 004
title: Generate Task Breakdown
stage: tasks
date: 2025-12-30
surface: agent
model: claude-sonnet-4-5
feature: 001-todo-console
branch: 001-todo-console
user: laiqa94
command: /sp.tasks
labels: ["task-generation", "implementation-tasks", "todo-console", "user-stories"]
links:
  spec: specs/001-todo-console/spec.md
  ticket: null
  adr: null
  pr: null
files:
  - specs/001-todo-console/tasks.md
tests:
  - none
---

## Prompt

```text
Convert the plan into concrete development tasks.

Each task must:
- Be small and focused
- Have a clear goal
- Be implementable independently

Include tasks for:
- Project scaffolding
- Task data model
- In-memory storage logic
- CRUD operations
- CLI menu & input handling
- Status toggle logic
- README.md creation
- CLAUDE.md creation

Output format:
- Task ID
- Task title
- Short description
```

## Response snapshot

Generated comprehensive task breakdown with 47 tasks organized by user story priority, enabling independent implementation and incremental delivery.

**Task Organization:**

**Phase 1: Setup (10 tasks)** - T001-T010
- Directory structure creation (src/, src/models/, src/services/, src/cli/)
- Package markers (__init__.py files) [4 parallel tasks]
- Project configuration (pyproject.toml with Python 3.13+ requirement)
- Git ignore patterns

**Phase 2: Foundational (5 tasks)** - T011-T015 ⚠️ BLOCKING
- T011: TaskStatus enum (INCOMPLETE, COMPLETE)
- T012: Task dataclass (id, title, description, status with type hints)
- T013: Export models in __init__.py
- T014: Input validators (validate_non_empty, validate_integer, validate_menu_choice)
- T015: Menu display functions (display_main_menu, display_tasks, display_success, display_error)

**Phase 3: User Story 1 - Add and View Tasks (9 tasks)** - T016-T024 🎯 MVP
- T016: TodoService class with __init__ (tasks dict, next_id counter)
- T017: add_task method (create Task, add to dict, increment ID)
- T018: get_all_tasks method (return list of tasks)
- T019: Export TodoService
- T020-T021: CLI handlers (handle_add_task, handle_view_tasks) [parallel]
- T022: Main application loop (menu, dispatcher, exit)
- T023: Export CLI handlers
- T024: Exit confirmation logic

**Phase 4: User Story 2 - Toggle Status (5 tasks)** - T025-T029
- T025: get_task_by_id method (lookup by ID, return Task or None)
- T026: toggle_task_status method (flip COMPLETE↔INCOMPLETE)
- T027: handle_toggle_status CLI handler
- T028: Update main loop for option 5
- T029: Export handler

**Phase 5: User Story 3 - Update Task (4 tasks)** - T030-T033
- T030: update_task method (update title/description, return bool)
- T031: handle_update_task CLI handler (optional fields)
- T032: Update main loop for option 3
- T033: Export handler

**Phase 6: User Story 4 - Delete Task (4 tasks)** - T034-T037
- T034: delete_task method (remove from dict, return bool)
- T035: handle_delete_task CLI handler (with confirmation)
- T036: Update main loop for option 4
- T037: Export handler

**Phase 7: Polish & Cross-Cutting (10 tasks)** - T038-T047
- T038: Error handling try-except blocks [parallel]
- T039: Visual separators and formatting [parallel]
- T040: Data loss warnings (startup/exit) [parallel]
- T041: Create comprehensive README.md [parallel]
- T042: Update CLAUDE.md with project details [parallel]
- T043: Keyboard interrupt (Ctrl+C) handling
- T044: Menu choice validation
- T045: Verify type hints across all modules
- T046: Verify PEP 8 compliance
- T047: Test edge cases (long strings, Unicode, special chars, large IDs)

**Task Format Compliance:**
- ✅ All 47 tasks follow strict checklist format: `- [ ] [TaskID] [P?] [Story?] Description with file path`
- ✅ [P] markers on 11 parallelizable tasks
- ✅ [US1/US2/US3/US4] story labels on 22 user story tasks
- ✅ Exact file paths in every task description

**Dependencies & Execution Order:**

**Phase Dependencies:**
- Setup (Phase 1): No dependencies, start immediately
- Foundational (Phase 2): After Setup, BLOCKS all user stories
- User Stories (Phases 3-6): All start after Foundational, can run in parallel
- Polish (Phase 7): After all user stories complete

**User Story Independence:**
- US1 (P1): Independent, no dependencies on other stories
- US2 (P2): Adds get_task_by_id (T025), no dependencies
- US3 (P3): Uses get_task_by_id from US2
- US4 (P4): Uses get_task_by_id from US2

**Parallel Opportunities:**
- Setup: T005-T008 (__init__.py files)
- Foundational: T011-T013 (models) || T014-T015 (CLI utilities)
- US1: T017-T018 (methods) || T020-T021 (handlers) || T023-T024 (finalize)
- Polish: T038-T042 (all independent concerns)
- Cross-Story: All 4 user stories can be worked on in parallel after Foundational completes

**Implementation Strategies:**

**MVP First (24 tasks):**
1. Setup (T001-T010)
2. Foundational (T011-T015)
3. User Story 1 only (T016-T024)
→ Delivers working add/view tasks application

**Incremental Delivery:**
1. Setup + Foundational (T001-T015)
2. Add US1 (T016-T024) → Test → Deploy MVP
3. Add US2 (T025-T029) → Test → Deploy
4. Add US3 (T030-T033) → Test → Deploy
5. Add US4 (T034-T037) → Test → Deploy
6. Polish (T038-T047) → Final release

**Parallel Team Strategy:**
- Team completes Setup + Foundational together
- Assign one user story per developer
- Developer B implements T025 early (shared dependency)
- Team completes Polish together

**Key Metrics:**
- Total tasks: 47
- MVP tasks (US1 only): 24
- Parallel opportunities: 11 tasks marked [P]
- User story checkpoints: 4 (one per story)
- Independent test criteria: Defined for each user story

**Tests:** Not included per specification (tests optional, not requested)

## Outcome

- ✅ Impact: Complete task breakdown created; 47 specific, actionable tasks ready for implementation
- 🧪 Tests: No test tasks generated (tests not requested in specification)
- 📁 Files: Created specs/001-todo-console/tasks.md (450 lines)
- 🔁 Next prompts: `/sp.implement` to execute all 47 tasks in order
- 🧠 Reflection: Tasks organized by user story for independent implementation; Foundational phase clearly identified as blocking; MVP path (US1 only) provides early value; parallel opportunities identified throughout; strict checklist format enforced for all tasks

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): PASS - All 47 tasks follow checklist format, user stories mapped correctly, dependencies clear, parallel opportunities identified
- Prompt variant (if applicable): User-story-driven task organization
- Next experiment (smallest change to try): N/A - proceed to implementation with validated task list
