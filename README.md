# In-Memory Todo Console Application

A simple, clean command-line todo application built with Python 3.13+. All tasks are stored in memory and will be lost when the application exits.

## Features

- **Add Task**: Create new tasks with title and description
- **View Tasks**: Display all tasks with their ID, title, description, and status
- **Update Task**: Modify existing task title and/or description
- **Delete Task**: Remove tasks with confirmation dialog
- **Toggle Status**: Switch tasks between complete and incomplete

## Requirements

- Python 3.13 or higher
- UV package manager (recommended)

## Installation

1. Clone this repository:
```bash
git clone <repository-url>
cd Todo_app
```

2. Create and activate virtual environment using UV:
```bash
uv venv
# Windows
.venv\Scripts\activate
# Linux/Mac
source .venv/bin/activate
```

3. Install dependencies (none required - uses Python standard library only):
```bash
uv pip install -e .
```

## Usage

Run the application:
```bash
python src/main.py
```

### Menu Options

```
1. Add Task       - Create a new task
2. View Tasks     - Display all tasks
3. Update Task    - Modify an existing task
4. Delete Task    - Remove a task (with confirmation)
5. Toggle Status  - Switch between complete/incomplete
6. Exit           - Close the application
```

### Example Workflow

1. **Add a task**:
   - Select option 1
   - Enter title: "Buy groceries"
   - Enter description: "Milk, bread, eggs"
   - Task created with auto-generated ID

2. **View all tasks**:
   - Select option 2
   - See formatted table with all task details

3. **Toggle task status**:
   - Select option 5
   - Enter task ID
   - Status switches between complete/incomplete

4. **Update a task**:
   - Select option 3
   - Enter task ID
   - Optionally update title and/or description
   - Leave blank to keep current values

5. **Delete a task**:
   - Select option 4
   - Enter task ID
   - Confirm deletion (y/n)

## Project Structure

```
Todo_app/
├── src/
│   ├── models/              # Data models
│   │   ├── task.py          # Task dataclass
│   │   └── task_status.py   # TaskStatus enum
│   ├── services/            # Business logic
│   │   └── todo_service.py  # TodoService class
│   ├── cli/                 # User interface
│   │   ├── handlers.py      # Command handlers
│   │   ├── menu.py          # Display functions
│   │   └── validators.py    # Input validation
│   └── main.py              # Application entry point
├── pyproject.toml           # Project metadata
└── README.md                # This file
```

## Architecture

### Separation of Concerns

- **Models**: Pure data structures (Task, TaskStatus)
- **Services**: Business logic with no UI dependencies
- **CLI**: User interaction and input validation
- **Main**: Application initialization and main loop

### Data Storage

- Tasks stored in memory using `dict[int, Task]` for O(1) operations
- Sequential ID generation starting from 1
- No persistence - data resets on application exit

### Error Handling

- Input validation at CLI boundary
- Non-empty string validation for titles and descriptions
- Integer validation for task IDs and menu choices
- Graceful handling of invalid inputs with clear error messages

## Development

### Code Standards

- Python 3.13+ with full type hints
- PEP 8 compliant
- Dataclasses for data models
- Enum for status values
- No external dependencies

### Testing

To manually test the application:

1. Add multiple tasks
2. View tasks to verify creation
3. Toggle status on different tasks
4. Update task details
5. Delete tasks with and without confirmation
6. Test edge cases:
   - Empty input strings (should show error)
   - Invalid task IDs (should show error)
   - Large IDs and Unicode characters
   - Exit confirmation

## Known Limitations

- **No Persistence**: All tasks are lost when the application exits
- **No Undo**: Deleted tasks cannot be recovered
- **Single User**: No multi-user support or authentication
- **Console Only**: No GUI or web interface

## Future Enhancements

Potential features for future phases:

- File-based persistence (JSON, CSV)
- Database integration (SQLite)
- Task categories and tags
- Due dates and reminders
- Search and filter capabilities
- Task priorities
- Web interface
- API endpoints

## License

This is a learning project created following spec-driven development methodology.

## Support

For issues or questions, refer to the project specifications in `specs/001-todo-console/`.
