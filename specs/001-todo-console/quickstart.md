# Quickstart Guide: Todo Console App

**Feature**: 001-todo-console
**Date**: 2025-12-30
**Version**: 1.0
**Audience**: End users and developers

## Overview

This guide will help you set up and run the In-Memory Python Todo Console Application on your local machine. The application is a simple command-line tool for managing todo tasks that stores all data in memory (no persistence).

## Prerequisites

Before you begin, ensure you have:

1. **Python 3.13 or higher** installed on your system
2. **UV package manager** installed (for dependency management)
3. **Terminal or Command Prompt** access

---

## Installation

### Step 1: Install Python 3.13+

#### Windows
1. Download Python 3.13+ from [python.org](https://www.python.org/downloads/)
2. Run the installer
3. **Important**: Check "Add Python to PATH" during installation
4. Verify installation:
   ```cmd
   python --version
   ```
   Should show: `Python 3.13.x`

#### macOS
```bash
# Using Homebrew
brew install python@3.13

# Verify installation
python3 --version
```

#### Linux (Ubuntu/Debian)
```bash
# Add deadsnakes PPA (if Python 3.13 not in default repos)
sudo add-apt-repository ppa:deadsnakes/ppa
sudo apt update
sudo apt install python3.13

# Verify installation
python3.13 --version
```

---

### Step 2: Install UV

UV is a fast Python package and project manager that replaces pip and venv.

#### Windows (PowerShell)
```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

#### macOS/Linux
```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

**Verify Installation**:
```bash
uv --version
```

---

### Step 3: Clone the Repository

```bash
# Clone the repository
git clone <repository-url>

# Navigate to project directory
cd Todo_app
```

If you don't have Git installed, you can download the repository as a ZIP file and extract it.

---

### Step 4: Set Up Python Environment

```bash
# Create virtual environment using UV
uv venv

# Activate virtual environment
# Windows
.venv\Scripts\activate

# macOS/Linux
source .venv/bin/activate
```

You should see `(.venv)` at the beginning of your command prompt, indicating the virtual environment is active.

---

## Running the Application

### Quick Start

```bash
# Run the application using UV
uv run python src/main.py
```

### Alternative: Run Directly

If you've activated the virtual environment:

```bash
# Windows
python src\main.py

# macOS/Linux
python3 src/main.py
```

---

## Using the Application

### Main Menu

When you start the application, you'll see:

```
=====================================
     Todo Console Application
=====================================

WARNING: All data is stored in memory only.
         Your tasks will be lost when you exit.

Main Menu:
  1. Add Task
  2. View All Tasks
  3. Update Task
  4. Delete Task
  5. Toggle Task Status
  6. Exit

Enter your choice (1-6):
```

### Creating Your First Task

1. Press `1` and Enter to select "Add Task"
2. Enter task title when prompted (e.g., "Buy groceries")
3. Enter task description (e.g., "Milk, eggs, bread")
4. See confirmation with task ID
5. Press Enter to return to main menu

**Example**:
```
Enter your choice (1-6): 1

--- Add Task ---

Enter task title: Buy groceries
Enter task description: Milk, eggs, bread

✓ Task created successfully!
  ID: 1
  Title: Buy groceries

Press Enter to continue...
```

---

### Viewing All Tasks

1. Press `2` and Enter to select "View All Tasks"
2. See formatted table of all tasks
3. Press Enter to return to main menu

**Example**:
```
Enter your choice (1-6): 2

--- All Tasks ---

ID | Title                         | Description                  | Status
---------------------------------------------------------------------------------
1  | Buy groceries                 | Milk, eggs, bread            | Incomplete
2  | Finish project report         | Due Friday                   | Complete

Total tasks: 2 (1 incomplete, 1 complete)

Press Enter to continue...
```

---

### Updating a Task

1. Press `3` and Enter to select "Update Task"
2. Enter the task ID you want to update
3. Enter new title (or press Enter to keep current)
4. Enter new description (or press Enter to keep current)
5. See confirmation with updated details

**Example**:
```
Enter your choice (1-6): 3

--- Update Task ---

Enter task ID to update: 1

Current task details:
  ID: 1
  Title: Buy groceries
  Description: Milk, eggs, bread
  Status: Incomplete

Enter new title (leave empty to keep current): Buy groceries and cook dinner
Enter new description (leave empty to keep current):

✓ Task updated successfully!
  ID: 1
  New Title: Buy groceries and cook dinner
  New Description: Milk, eggs, bread (unchanged)

Press Enter to continue...
```

---

### Marking a Task as Complete

1. Press `5` and Enter to select "Toggle Task Status"
2. Enter the task ID you want to toggle
3. See confirmation with new status

**Example**:
```
Enter your choice (1-6): 5

--- Toggle Task Status ---

Enter task ID to toggle status: 1

Current task:
  ID: 1
  Title: Buy groceries
  Status: Incomplete

✓ Task status updated successfully!
  ID: 1
  New Status: Complete

Press Enter to continue...
```

---

### Deleting a Task

1. Press `4` and Enter to select "Delete Task"
2. Enter the task ID you want to delete
3. Confirm deletion by typing `y` and pressing Enter
4. See confirmation that task was deleted

**Example**:
```
Enter your choice (1-6): 4

--- Delete Task ---

Enter task ID to delete: 1

Task to delete:
  ID: 1
  Title: Buy groceries
  Description: Milk, eggs, bread
  Status: Complete

Are you sure you want to delete this task? (y/n): y

✓ Task deleted successfully.
  Deleted task ID: 1

Press Enter to continue...
```

---

### Exiting the Application

1. Press `6` and Enter to select "Exit"
2. Confirm exit by typing `y` and pressing Enter
3. See goodbye message

**Example**:
```
Enter your choice (1-6): 6

Are you sure you want to exit? (y/n): y

=====================================
        Exiting Application
=====================================

REMINDER: All tasks have been deleted from memory.

Thank you for using Todo Console App!
Goodbye!
```

---

## Important Notes

### ⚠️ Data Persistence Warning

**ALL TASKS ARE LOST WHEN YOU EXIT THE APPLICATION.**

This is by design for Phase I. The application stores all data in memory only, with no file or database persistence. Future phases may add save/load functionality.

**Workarounds**:
- Keep the application running as long as you need your tasks
- Take screenshots of your task list before exiting
- Copy/paste tasks to a text file manually

---

## Common Operations

### Workflow Examples

#### Daily Task Management
```
1. Start application: uv run python src/main.py
2. View existing tasks: Choose option 2
3. Add new tasks: Choose option 1 (repeat as needed)
4. Mark completed tasks: Choose option 5 with task IDs
5. View updated list: Choose option 2
6. Exit when done: Choose option 6
```

#### Bulk Task Entry
```
1. Start application
2. Choose option 1 (Add Task)
3. Enter task details
4. Press Enter to return to menu
5. Repeat options 1-4 for each task
6. Choose option 2 to view all tasks
```

#### Task Review and Update
```
1. View all tasks (option 2)
2. Note task IDs that need updates
3. Update tasks one by one (option 3)
4. Toggle status as needed (option 5)
5. View final list (option 2)
```

---

## Troubleshooting

### Issue: "Python not found" or "Command not recognized"

**Cause**: Python not installed or not in PATH

**Solutions**:
- **Windows**: Reinstall Python with "Add to PATH" checked
- **macOS/Linux**: Use full path: `/usr/local/bin/python3.13`
- Verify with: `python --version` or `python3 --version`

---

### Issue: "uv: command not found"

**Cause**: UV not installed or not in PATH

**Solutions**:
- Reinstall UV using installation commands above
- Restart terminal after installation
- Add UV to PATH manually (see UV documentation)

---

### Issue: "No module named 'models'" or import errors

**Cause**: Running from wrong directory or virtual environment not activated

**Solutions**:
- Ensure you're in the `Todo_app` root directory
- Activate virtual environment: `. .venv/bin/activate` (Unix) or `.venv\Scripts\activate` (Windows)
- Check file structure: `src/models/` should exist
- Try: `uv run python src/main.py` (runs with correct environment automatically)

---

### Issue: Application crashes on startup

**Cause**: Missing dependencies or incompatible Python version

**Solutions**:
- Verify Python version: `python --version` (must be 3.13+)
- Recreate virtual environment:
  ```bash
  rm -rf .venv
  uv venv
  uv run python src/main.py
  ```
- Check for error messages in terminal

---

### Issue: Cannot enter international characters (Unicode)

**Cause**: Terminal encoding not set to UTF-8

**Solutions**:
- **Windows**: Run `chcp 65001` in Command Prompt before starting app
- **macOS/Linux**: Add to `~/.bashrc` or `~/.zshrc`:
  ```bash
  export LANG=en_US.UTF-8
  export LC_ALL=en_US.UTF-8
  ```
- Use Windows Terminal or iTerm2 for better Unicode support

---

### Issue: "Press Enter to continue..." doesn't work

**Cause**: Terminal input buffering

**Solutions**:
- Press Enter key firmly
- Try different terminal emulator
- On Windows, try Command Prompt instead of PowerShell (or vice versa)

---

### Issue: Task list display is misaligned

**Cause**: Terminal width too narrow or proportional fonts

**Solutions**:
- Widen terminal window (minimum 80 characters)
- Use monospace font (Consolas, Courier New, Monaco)
- Zoom out if text is too large

---

## Tips & Best Practices

### Keyboard Shortcuts

- **Ctrl+C**: Force quit application (use cautiously, loses data immediately)
- **Ctrl+Z**: (Unix) Suspend application, resume with `fg` command
- **Arrow Up**: Recall previous input (in some terminals)

### Task Organization

1. **Use Descriptive Titles**: Short but meaningful (e.g., "Buy groceries" not "Shopping")
2. **Detailed Descriptions**: Add context, deadlines, or notes
3. **Regular Review**: Use "View All Tasks" frequently to stay organized
4. **Complete Then Delete**: Mark tasks complete first, review later, then delete

### Performance Tips

- Application handles 10,000 tasks efficiently
- View operation may slow slightly with 1,000+ tasks
- If experiencing slowdowns, consider deleting old completed tasks

---

## Advanced Usage

### Running Tests (If Available)

```bash
# Run all tests
uv run pytest tests/

# Run specific test file
uv run pytest tests/unit/test_services.py

# Run with coverage
uv run pytest --cov=src tests/
```

### Development Mode

```bash
# Activate virtual environment
source .venv/bin/activate  # Unix
.venv\Scripts\activate     # Windows

# Run with Python directly
python src/main.py

# Or use UV
uv run python src/main.py
```

---

## Getting Help

### In-Application Help

Currently, there is no in-app help command. Refer to this guide or the main menu for available operations.

### Documentation

- **README.md**: Project overview and setup
- **CLAUDE.md**: Claude Code CLI usage instructions
- **This file (quickstart.md)**: User guide

### Reporting Issues

If you encounter bugs or have feature requests, contact the development team or file an issue in the project repository.

---

## What's Next?

After mastering the basics, you might want to:

1. **Explore Edge Cases**: Try very long titles, Unicode characters, large numbers of tasks
2. **Performance Testing**: Add 100+ tasks and observe response times
3. **Workflow Optimization**: Develop your own task management workflow
4. **Feature Requests**: Suggest improvements for future phases (persistence, priorities, due dates)

---

## Summary

You should now be able to:
- ✅ Install Python 3.13+ and UV
- ✅ Set up the project environment
- ✅ Run the application
- ✅ Perform all CRUD operations (Create, Read, Update, Delete)
- ✅ Toggle task completion status
- ✅ Troubleshoot common issues
- ✅ Understand data persistence limitations

**Remember**: All tasks are lost when you exit. This is expected behavior for Phase I.

**Happy task managing!** 🎯
