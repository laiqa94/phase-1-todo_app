# CLI Interface Contract: Todo Console App

**Feature**: 001-todo-console
**Date**: 2025-12-30
**Version**: 1.0
**Type**: User Interface Specification

## Overview

This document defines the command-line interface contract for the Todo Console Application. It specifies the exact input/output behavior, menu structure, error messages, and user interaction flows.

## Main Menu

### Display Format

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

### Menu Behavior

- Display menu after every operation completes
- Display menu on startup after welcome message
- Accept integer input from 1-6
- Invalid choice: Display error and redisplay menu
- Choice 6: Exit application with confirmation message

---

## Operation 1: Add Task

### Flow

```
1. Display: "Enter task title: "
2. User enters title
3. Validate: Non-empty string
4. Display: "Enter task description: "
5. User enters description
6. Validate: Non-empty string
7. Create task via TodoService
8. Display success message with task ID
9. Return to main menu
```

### Input Specifications

**Title Input**:
- Prompt: `"Enter task title: "`
- Type: String
- Validation: Non-empty after trim (remove leading/trailing whitespace)
- Max Length: No limit (but display may truncate in view)

**Description Input**:
- Prompt: `"Enter task description: "`
- Type: String
- Validation: Non-empty after trim
- Max Length: No limit

### Output Specifications

**Success Message**:
```
✓ Task created successfully!
  ID: {task_id}
  Title: {task_title}
```

**Error Messages**:
- Empty title: `✗ Error: Title cannot be empty. Please try again.`
- Empty description: `✗ Error: Description cannot be empty. Please try again.`

### Example Session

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

## Operation 2: View All Tasks

### Flow

```
1. Retrieve all tasks from TodoService
2. If no tasks: Display "No tasks found" message
3. If tasks exist: Display formatted table
4. Wait for user to press Enter
5. Return to main menu
```

### Output Format

**When Tasks Exist**:
```
--- All Tasks ---

ID | Title                         | Description                  | Status
---------------------------------------------------------------------------------
1  | Buy groceries                 | Milk, eggs, bread            | Incomplete
2  | Finish project report         | Due Friday                   | Complete
3  | Call dentist                  | Schedule appointment         | Incomplete

Total tasks: 3 (2 incomplete, 1 complete)

Press Enter to continue...
```

**When No Tasks**:
```
--- All Tasks ---

No tasks found. Create your first task by selecting option 1.

Press Enter to continue...
```

### Formatting Rules

- **Title**: Left-aligned, max 30 characters, truncate with "..." if longer
- **Description**: Left-aligned, max 30 characters, truncate with "..." if longer
- **Status**: Display "Complete" or "Incomplete" (capitalized)
- **Column Separators**: Use " | " (space-pipe-space)
- **Header Separator**: Use dashes (80 characters)
- **Summary Line**: Show total count and status breakdown

---

## Operation 3: Update Task

### Flow

```
1. Display: "Enter task ID to update: "
2. User enters task ID
3. Validate: Integer
4. Look up task by ID
5. If not found: Display error, return to menu
6. Display current task details
7. Display: "Enter new title (leave empty to keep current): "
8. User enters title or presses Enter
9. Display: "Enter new description (leave empty to keep current): "
10. User enters description or presses Enter
11. Validate: At least one field must be updated
12. Update task via TodoService
13. Display success message
14. Return to main menu
```

### Input Specifications

**Task ID Input**:
- Prompt: `"Enter task ID to update: "`
- Type: Integer
- Validation: Must be valid integer

**Title Input**:
- Prompt: `"Enter new title (leave empty to keep current): "`
- Type: String or empty
- Validation: If provided, must be non-empty after trim

**Description Input**:
- Prompt: `"Enter new description (leave empty to keep current): "`
- Type: String or empty
- Validation: If provided, must be non-empty after trim

### Output Specifications

**Current Task Display**:
```
Current task details:
  ID: {task_id}
  Title: {current_title}
  Description: {current_description}
  Status: {current_status}
```

**Success Message**:
```
✓ Task updated successfully!
  ID: {task_id}
  New Title: {new_title}
  New Description: {new_description}
```

**Error Messages**:
- Invalid ID format: `✗ Error: Invalid ID format. Please enter a number.`
- Task not found: `✗ Error: Task ID {task_id} not found.`
- No fields updated: `✗ Error: No changes made. Please provide at least one new value.`
- Empty value provided: `✗ Error: {field_name} cannot be empty.`

### Example Session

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

## Operation 4: Delete Task

### Flow

```
1. Display: "Enter task ID to delete: "
2. User enters task ID
3. Validate: Integer
4. Look up task by ID
5. If not found: Display error, return to menu
6. Display task details
7. Display: "Are you sure you want to delete this task? (y/n): "
8. User enters confirmation
9. If 'y': Delete task, display success
10. If 'n': Cancel, display cancelled message
11. Return to main menu
```

### Input Specifications

**Task ID Input**:
- Prompt: `"Enter task ID to delete: "`
- Type: Integer
- Validation: Must be valid integer

**Confirmation Input**:
- Prompt: `"Are you sure you want to delete this task? (y/n): "`
- Type: Single character
- Validation: Must be 'y', 'Y', 'n', or 'N'

### Output Specifications

**Task Details Display**:
```
Task to delete:
  ID: {task_id}
  Title: {task_title}
  Description: {task_description}
  Status: {task_status}
```

**Success Message**:
```
✓ Task deleted successfully.
  Deleted task ID: {task_id}
```

**Cancelled Message**:
```
ℹ Task deletion cancelled.
```

**Error Messages**:
- Invalid ID format: `✗ Error: Invalid ID format. Please enter a number.`
- Task not found: `✗ Error: Task ID {task_id} not found.`
- Invalid confirmation: `✗ Error: Please enter 'y' for yes or 'n' for no.`

### Example Session

```
Enter your choice (1-6): 4

--- Delete Task ---

Enter task ID to delete: 1

Task to delete:
  ID: 1
  Title: Buy groceries
  Description: Milk, eggs, bread
  Status: Incomplete

Are you sure you want to delete this task? (y/n): y

✓ Task deleted successfully.
  Deleted task ID: 1

Press Enter to continue...
```

---

## Operation 5: Toggle Task Status

### Flow

```
1. Display: "Enter task ID to toggle status: "
2. User enters task ID
3. Validate: Integer
4. Look up task by ID
5. If not found: Display error, return to menu
6. Display current status
7. Toggle status via TodoService
8. Display new status
9. Return to main menu
```

### Input Specifications

**Task ID Input**:
- Prompt: `"Enter task ID to toggle status: "`
- Type: Integer
- Validation: Must be valid integer

### Output Specifications

**Current Status Display**:
```
Current task:
  ID: {task_id}
  Title: {task_title}
  Status: {current_status}
```

**Success Message**:
```
✓ Task status updated successfully!
  ID: {task_id}
  New Status: {new_status}
```

**Error Messages**:
- Invalid ID format: `✗ Error: Invalid ID format. Please enter a number.`
- Task not found: `✗ Error: Task ID {task_id} not found.`

### Example Session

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

## Operation 6: Exit

### Flow

```
1. Display: "Are you sure you want to exit? (y/n): "
2. User enters confirmation
3. If 'y': Display goodbye message, exit application
4. If 'n': Cancel, return to main menu
```

### Input Specifications

**Confirmation Input**:
- Prompt: `"Are you sure you want to exit? (y/n): "`
- Type: Single character
- Validation: Must be 'y', 'Y', 'n', or 'N'

### Output Specifications

**Exit Confirmation**:
```
=====================================
        Exiting Application
=====================================

REMINDER: All tasks have been deleted from memory.

Thank you for using Todo Console App!
Goodbye!
```

**Cancelled Message**:
```
ℹ Exit cancelled. Returning to main menu...
```

**Error Messages**:
- Invalid confirmation: `✗ Error: Please enter 'y' for yes or 'n' for no.`

---

## Error Handling Contract

### General Error Handling

**Unexpected Errors**:
```
✗ An unexpected error occurred.
  Please try again or restart the application.
  Error details: {error_message}
```

**Input Timeout**: Not applicable (blocking input)

**Keyboard Interrupt (Ctrl+C)**:
```
=====================================
      Application Interrupted
=====================================

REMINDER: All tasks have been deleted from memory.

Goodbye!
```

### Error Recovery

- After any error, return to main menu
- Never exit application due to user input errors
- Display helpful messages that guide user to correct action
- Allow immediate retry of failed operations

---

## Visual Design Elements

### Symbols

- Success: `✓` (check mark)
- Error: `✗` (X mark)
- Info: `ℹ` (info symbol)

### Section Headers

```
--- Section Name ---
```

### Dividers

```
=====================================
```

### Wait for Input

```
Press Enter to continue...
```

---

## Input Validation Summary

| Input Type | Validation Rules | Error Behavior |
|------------|------------------|----------------|
| Menu choice | Integer 1-6 | Display error, redisplay menu |
| Task ID | Positive integer | Display "Invalid ID format" |
| Task title | Non-empty string after trim | Display "Title cannot be empty" |
| Task description | Non-empty string after trim | Display "Description cannot be empty" |
| Yes/No confirmation | 'y', 'Y', 'n', 'N' | Display "Please enter y or n" |

---

## Performance Requirements

- Menu display: Instant (<100ms)
- View all tasks: <1 second for 1000 tasks
- All other operations: <500ms

---

## Accessibility Considerations

- All text output should be plain ASCII (no special formatting that breaks screen readers)
- Clear, descriptive prompts
- Consistent error message format
- Status indicators use both symbols and text

---

## Testing Checklist

### Functional Tests

- [ ] Main menu displays correctly on startup
- [ ] Each menu option (1-6) works as expected
- [ ] Invalid menu choice shows error and redisplays menu
- [ ] Add task with valid inputs creates task successfully
- [ ] Add task with empty title/description shows error
- [ ] View tasks shows "No tasks found" when empty
- [ ] View tasks displays table correctly with tasks
- [ ] Update task with valid ID updates successfully
- [ ] Update task with invalid ID shows "not found" error
- [ ] Update task with no changes shows error
- [ ] Delete task with valid ID deletes successfully
- [ ] Delete task with invalid ID shows "not found" error
- [ ] Delete task confirmation 'n' cancels deletion
- [ ] Toggle status with valid ID toggles successfully
- [ ] Toggle status with invalid ID shows "not found" error
- [ ] Exit with confirmation 'y' exits application
- [ ] Exit with confirmation 'n' returns to menu
- [ ] Ctrl+C exits gracefully with message

### Edge Case Tests

- [ ] Very long task title (1000+ chars) displays correctly
- [ ] Very long task description (1000+ chars) displays correctly
- [ ] Unicode characters in title/description display correctly
- [ ] Special characters (@#$%^&*) in title/description work
- [ ] Task ID 1, 100, 10000 all work correctly
- [ ] Invalid task IDs (0, -1, 999999) show correct error
- [ ] Non-numeric task ID input ("abc", "1.5") shows correct error
- [ ] Empty input (just pressing Enter) handled correctly
- [ ] Whitespace-only input treated as empty

---

## Implementation Notes

### CLI Module Structure

**Files**:
- `src/cli/menu.py`: Menu display functions
- `src/cli/handlers.py`: Command handler functions
- `src/cli/validators.py`: Input validation functions

**Separation of Concerns**:
- Menu display functions only print (no input)
- Handlers orchestrate input → validation → service → output
- Validators are pure functions (input → validated output or exception)

---

## Summary

This CLI interface contract provides:
- ✅ Clear, user-friendly prompts and messages
- ✅ Comprehensive error handling for all input types
- ✅ Consistent visual design and formatting
- ✅ Graceful error recovery (never crash)
- ✅ Confirmation dialogs for destructive operations
- ✅ Helpful feedback for every user action
- ✅ Accessibility considerations
- ✅ Complete test coverage criteria

**Next Steps**: Create quickstart guide for setup and usage
