"""Command handlers for CLI operations."""

from services.todo_service import TodoService
from cli.validators import validate_non_empty, validate_integer
from cli.menu import display_success, display_error, display_tasks


def handle_add_task(service: TodoService) -> None:
    """
    Handle the add task operation.

    Args:
        service: TodoService instance for task operations
    """
    print("\n" + "-" * 50)
    print("Add Task")
    print("-" * 50)

    try:
        title = input("Enter task title: ")
        title = validate_non_empty(title, "Title")

        description = input("Enter task description: ")
        description = validate_non_empty(description, "Description")

        task = service.add_task(title, description)
        display_success(f"Task created successfully!\n  ID: {task.id}\n  Title: {task.title}")
    except ValueError as e:
        display_error(str(e))

    input("Press Enter to continue...")


def handle_view_tasks(service: TodoService) -> None:
    """
    Handle the view all tasks operation.

    Args:
        service: TodoService instance for task operations
    """
    tasks = service.get_all_tasks()
    display_tasks(tasks)
    input("Press Enter to continue...")


def handle_toggle_status(service: TodoService) -> None:
    """
    Handle the toggle task status operation.

    Args:
        service: TodoService instance for task operations
    """
    print("\n" + "-" * 50)
    print("Toggle Task Status")
    print("-" * 50)

    try:
        task_id_str = input("Enter task ID to toggle status: ")
        task_id = validate_integer(task_id_str, "Task ID")

        # Get current task details
        task = service.get_task_by_id(task_id)
        if task is None:
            display_error(f"Task ID {task_id} not found")
            input("Press Enter to continue...")
            return

        print(f"\nCurrent task:")
        print(f"  ID: {task.id}")
        print(f"  Title: {task.title}")
        print(f"  Status: {task.status.value.capitalize()}")

        # Toggle status
        success = service.toggle_task_status(task_id)
        if success:
            # Get updated task to show new status
            updated_task = service.get_task_by_id(task_id)
            display_success(
                f"Task status updated successfully!\n"
                f"  ID: {task_id}\n"
                f"  New Status: {updated_task.status.value.capitalize()}"
            )
        else:
            display_error(f"Task ID {task_id} not found")

    except ValueError as e:
        display_error(str(e))

    input("Press Enter to continue...")


def handle_update_task(service: TodoService) -> None:
    """
    Handle the update task operation.

    Args:
        service: TodoService instance for task operations
    """
    print("\n" + "-" * 50)
    print("Update Task")
    print("-" * 50)

    try:
        task_id_str = input("Enter task ID to update: ")
        task_id = validate_integer(task_id_str, "Task ID")

        # Get current task details
        task = service.get_task_by_id(task_id)
        if task is None:
            display_error(f"Task ID {task_id} not found")
            input("Press Enter to continue...")
            return

        print(f"\nCurrent task details:")
        print(f"  ID: {task.id}")
        print(f"  Title: {task.title}")
        print(f"  Description: {task.description}")
        print(f"  Status: {task.status.value.capitalize()}")
        print()

        # Get new values
        new_title_input = input(
            "Enter new title (leave empty to keep current): "
        ).strip()
        new_desc_input = input(
            "Enter new description (leave empty to keep current): "
        ).strip()

        # Validate at least one field is being updated
        if not new_title_input and not new_desc_input:
            display_error("No changes made. Please provide at least one new value.")
            input("Press Enter to continue...")
            return

        # Validate non-empty if provided
        new_title = None
        new_desc = None

        if new_title_input:
            new_title = validate_non_empty(new_title_input, "Title")

        if new_desc_input:
            new_desc = validate_non_empty(new_desc_input, "Description")

        # Update task
        success = service.update_task(task_id, title=new_title, description=new_desc)
        if success:
            display_success(
                f"Task updated successfully!\n"
                f"  ID: {task_id}\n"
                f"  New Title: {new_title if new_title else task.title}\n"
                f"  New Description: {new_desc if new_desc else task.description}"
            )
        else:
            display_error(f"Task ID {task_id} not found")

    except ValueError as e:
        display_error(str(e))

    input("Press Enter to continue...")


def handle_delete_task(service: TodoService) -> None:
    """
    Handle the delete task operation.

    Args:
        service: TodoService instance for task operations
    """
    print("\n" + "-" * 50)
    print("Delete Task")
    print("-" * 50)

    try:
        task_id_str = input("Enter task ID to delete: ")
        task_id = validate_integer(task_id_str, "Task ID")

        # Get task details
        task = service.get_task_by_id(task_id)
        if task is None:
            display_error(f"Task ID {task_id} not found")
            input("Press Enter to continue...")
            return

        print(f"\nTask to delete:")
        print(f"  ID: {task.id}")
        print(f"  Title: {task.title}")
        print(f"  Description: {task.description}")
        print(f"  Status: {task.status.value.capitalize()}")
        print()

        # Confirmation
        confirm = input("Are you sure you want to delete this task? (y/n): ").strip().lower()

        if confirm not in ["y", "yes"]:
            print("\n[i] Task deletion cancelled.")
            input("Press Enter to continue...")
            return

        # Delete task
        success = service.delete_task(task_id)
        if success:
            display_success(f"Task deleted successfully.\n  Deleted task ID: {task_id}")
        else:
            display_error(f"Task ID {task_id} not found")

    except ValueError as e:
        display_error(str(e))

    input("Press Enter to continue...")
