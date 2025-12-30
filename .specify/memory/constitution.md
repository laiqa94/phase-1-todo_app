# Todo Console Application Constitution
<!--
SYNC IMPACT REPORT:
Version: 0.0.0 → 1.0.0 (Initial version - MAJOR version as first ratification)
Added Principles:
  - I. Spec-Driven Development First
  - II. Clean Python Code
  - III. In-Memory Only
  - IV. Simple CLI Interaction
  - V. Separation of Concerns
  - VI. Extensibility First
Added Sections:
  - Code Standards
  - Testing Requirements
  - Development Workflow
Templates Status:
  ✅ plan-template.md: Constitution Check section aligns with principles
  ✅ spec-template.md: Requirements structure aligns with spec-driven approach
  ✅ tasks-template.md: Task structure supports modular development
Follow-up TODOs: None
-->

## Core Principles

### I. Spec-Driven Development First

**Rule**: No implementation code SHALL be written until the specification, plan, and tasks are complete and approved.

**Requirements**:
- Every feature MUST start with `/sp.specify` to create `spec.md`
- Planning MUST be completed via `/sp.plan` before task generation
- Tasks MUST be generated via `/sp.tasks` before implementation
- Implementation MUST only occur via `/sp.implement` after tasks are approved
- Each phase MUST be completed and approved before proceeding to the next

**Rationale**: Spec-driven development ensures clear requirements, prevents scope creep, enables testability, and maintains alignment between intent and implementation. This systematic approach reduces rework and improves code quality.

### II. Clean Python Code

**Rule**: All code MUST follow Python 3.13+ best practices and prioritize readability and maintainability.

**Requirements**:
- Use type hints for all function signatures and class attributes
- Follow PEP 8 style guidelines strictly
- Use descriptive variable and function names (no single-letter names except loop counters)
- Keep functions small and focused (single responsibility)
- Use dataclasses or NamedTuples for structured data
- Avoid complex nested structures; prefer flat and explicit code
- Document complex logic with inline comments (not docstrings for every function)
- No external dependencies unless absolutely necessary

**Rationale**: Clean code is easier to understand, test, maintain, and extend. Python 3.13+ features provide modern idioms that improve code clarity and reduce bugs. Minimal dependencies reduce complexity and potential security vulnerabilities.

### III. In-Memory Only

**Rule**: The application MUST NOT persist data to databases, files, or external storage systems.

**Requirements**:
- All data MUST be stored in Python data structures (lists, dictionaries, dataclasses)
- Application state MUST reset when the program exits
- No file I/O operations for data persistence
- No database connections or ORM usage
- No serialization/deserialization of application state

**Exceptions**:
- Configuration files MAY be read at startup (if needed in future phases)
- Logging MAY write to files or stdout (not user data)

**Rationale**: In-memory storage simplifies the architecture, eliminates persistence complexity, and makes the application easier to test and reason about. This constraint enables rapid development and focuses attention on core business logic rather than storage concerns.

### IV. Simple CLI Interaction

**Rule**: User interaction MUST use only simple console input/output operations.

**Requirements**:
- Use Python's built-in `input()` for user input
- Use `print()` for all output to users
- Present clear, numbered menus for user choices
- Validate all user input and provide helpful error messages
- Use simple text-based formatting (no rich/curses libraries)
- Commands MUST be intuitive and self-documenting
- Provide clear feedback for every user action

**Interface Contract**:
- Main menu presents numbered options
- User enters number or command name
- System responds with confirmation or error message
- System returns to main menu after each operation

**Rationale**: Simple CLI interaction reduces dependencies, improves testability, and ensures the application works in any terminal environment. This approach aligns with the "in-memory only" principle and keeps the codebase minimal.

### V. Separation of Concerns

**Rule**: Code MUST be organized into distinct modules with clear responsibilities.

**Required Structure**:
```
src/
├── models/      # Data structures only (dataclasses, types)
├── services/    # Business logic (create, update, delete, query)
├── cli/         # User interaction and menu handling
└── main.py      # Entry point and application initialization
```

**Module Responsibilities**:
- **models/**: Define data structures (Task, TodoList); NO business logic
- **services/**: Implement business operations; NO CLI interaction
- **cli/**: Handle user I/O, menu display, input validation; NO business logic
- **main.py**: Initialize application, wire dependencies, start CLI loop

**Anti-patterns to AVOID**:
- Business logic in CLI handlers
- CLI operations in service methods
- Data structure methods containing business rules
- Circular dependencies between modules

**Rationale**: Separation of concerns enables independent testing of business logic, makes code easier to understand and modify, and prepares the codebase for future extensions (e.g., adding a web API layer without touching business logic).

### VI. Extensibility First

**Rule**: Code MUST be structured to facilitate future enhancements without major refactoring.

**Design Principles**:
- Use abstract interfaces where multiple implementations are foreseeable
- Avoid hardcoding values that may vary in future phases
- Design services to be storage-agnostic (today in-memory, tomorrow database)
- Keep CLI layer thin so alternative interfaces can be added easily
- Write code that is easy to test in isolation

**Future-Proofing Guidelines**:
- If a feature might need persistence later, design the service layer to abstract storage
- If additional task attributes might be needed, use flexible data structures
- If output formats might change, separate formatting from logic
- Document extension points in comments where appropriate

**Balance**: Do NOT over-engineer for hypothetical requirements, but DO avoid design choices that would require major rewrites for obvious next steps (e.g., adding persistence, adding priority levels, adding due dates).

**Rationale**: Extensibility ensures the codebase can grow without requiring significant rewrites. By anticipating obvious future needs (persistence, additional features), we avoid technical debt while maintaining simplicity for the current phase.

## Code Standards

### Data Structures

All tasks MUST include:
- `id`: Unique integer identifier (auto-generated)
- `title`: Short string describing the task (required, non-empty)
- `description`: Detailed string explaining the task (required, non-empty)
- `status`: Boolean or enum (`complete` | `incomplete`)

Use Python dataclasses for all structured data:
```python
from dataclasses import dataclass
from enum import Enum

class TaskStatus(Enum):
    INCOMPLETE = "incomplete"
    COMPLETE = "complete"

@dataclass
class Task:
    id: int
    title: str
    description: str
    status: TaskStatus
```

### Error Handling

- Validate all user input at the CLI boundary
- Use descriptive error messages that guide users to correct actions
- NEVER allow the application to crash from invalid input
- Use try-except blocks ONLY for genuine error conditions (not for control flow)
- Log unexpected errors for debugging (but don't expose internals to users)

### Function Design

- Maximum function length: 30 lines (excluding docstrings)
- Maximum function parameters: 5
- Return explicit types, avoid returning `None` ambiguously
- Use type hints for all parameters and return values

## Testing Requirements

### Test-Driven Development (TDD)

**TDD is OPTIONAL unless explicitly requested in the feature specification.**

If tests are requested:
- Write tests FIRST before implementation
- Ensure tests FAIL before writing implementation code
- Follow Red-Green-Refactor cycle strictly
- All tests MUST pass before considering a task complete

### Testing Scope (if tests are included)

**Unit Tests**:
- Test each service method in isolation
- Mock dependencies
- Test edge cases and error conditions
- Use pytest as the testing framework

**Integration Tests**:
- Test CLI interaction flows
- Verify service layer interacts correctly with models
- Test complete user journeys

**Test Organization**:
```
tests/
├── unit/
│   ├── test_models.py
│   └── test_services.py
└── integration/
    └── test_cli_flows.py
```

## Development Workflow

### Phase Sequence (STRICT ORDER)

1. **Specification** (`/sp.specify`): Define requirements, user stories, and acceptance criteria
2. **Planning** (`/sp.plan`): Research, design architecture, identify dependencies
3. **Task Generation** (`/sp.tasks`): Break down plan into actionable, testable tasks
4. **Implementation** (`/sp.implement`): Execute tasks following TDD if tests are requested
5. **Validation**: Verify all acceptance criteria are met
6. **Documentation**: Update relevant documentation (if needed)

### Command Usage

- `/sp.specify`: Create or update feature specification
- `/sp.plan`: Execute implementation planning workflow
- `/sp.tasks`: Generate actionable task list
- `/sp.implement`: Execute all tasks from tasks.md
- `/sp.phr`: Create Prompt History Record (automatic in most cases)
- `/sp.adr`: Document architectural decisions (when suggested)

### Prompt History Records (PHR)

**Every user interaction MUST be recorded in a PHR after completion.**

PHRs are automatically routed to:
- `history/prompts/constitution/` for constitution-related changes
- `history/prompts/<feature-name>/` for feature-specific work
- `history/prompts/general/` for general requests

PHR MUST include:
- Full verbatim user prompt (not truncated)
- Concise assistant response summary
- Stage (constitution | spec | plan | tasks | red | green | refactor | explainer | misc | general)
- Feature name (if applicable)
- Files modified
- Tests run/added (if applicable)

### Architectural Decision Records (ADR)

When architecturally significant decisions are made, the assistant MUST suggest documenting them:

**ADR Suggestion Format**:
```
📋 Architectural decision detected: [brief description]
   Document reasoning and tradeoffs? Run `/sp.adr [decision-title]`
```

**ADR Criteria** (ALL must be true):
- Decision has long-term consequences (framework, data model, API design, security, platform choice)
- Multiple viable alternatives were considered
- Decision is cross-cutting and influences system design

**Never auto-create ADRs**; always require explicit user consent.

## Governance

### Authority

This Constitution supersedes all other practices and conventions. In case of conflict between this Constitution and any other guidance, the Constitution takes precedence.

### Amendment Process

1. Amendments MUST be proposed explicitly (via `/sp.constitution`)
2. Amendments MUST include rationale for the change
3. Version number MUST be incremented according to semantic versioning:
   - **MAJOR**: Backward-incompatible changes (principle removal or redefinition)
   - **MINOR**: New principles or sections added
   - **PATCH**: Clarifications, wording improvements, typo fixes
4. Dependent templates (spec, plan, tasks) MUST be reviewed and updated if affected
5. Amendment date MUST be recorded as `Last Amended`

### Compliance Review

- All code reviews MUST verify compliance with Constitution principles
- All PRs MUST pass Constitution checks defined in `plan.md`
- Any complexity introduced MUST be justified in the Complexity Tracking table
- Violations MUST be flagged and either corrected or explicitly justified

### Versioning and Traceability

All specifications, plans, and tasks MUST reference the Constitution version they were created under. If the Constitution is amended, existing artifacts MAY require updates to maintain alignment.

---

**Version**: 1.0.0 | **Ratified**: 2025-12-30 | **Last Amended**: 2025-12-30
