"""Menu display functions for the CLI interface."""

from models.task import Task


def display_main_menu() -> None:
    """Display the main application menu with all available options."""
    print("\n" + "=" * 50)
    print("          Todo Console Application")
    print("=" * 50)
    print("\nMain Menu:")
    print("  1. Add Task")
    print("  2. View All Tasks")
    print("  3. Update Task")
    print("  4. Delete Task")
    print("  5. Toggle Task Status")
    print("  6. Exit")
    print()


def display_tasks(tasks: list[Task]) -> None:
    """
    Display all tasks in a formatted table.

    Args:
        tasks: List of Task objects to display
    """
    if not tasks:
        print("\n" + "-" * 50)
        print("No tasks found. Create your first task by selecting option 1.")
        print("-" * 50)
        return

    print("\n" + "-" * 90)
    print("All Tasks")
    print("-" * 90)
    print(f"{'ID':<5} | {'Title':<30} | {'Description':<30} | {'Status':<12}")
    print("-" * 90)

    for task in tasks:
        # Truncate long titles and descriptions
        title = task.title[:27] + "..." if len(task.title) > 30 else task.title
        desc = (
            task.description[:27] + "..."
            if len(task.description) > 30
            else task.description
        )
        status = task.status.value.capitalize()

        print(f"{task.id:<5} | {title:<30} | {desc:<30} | {status:<12}")

    print("-" * 90)

    # Summary
    total = len(tasks)
    from models.task_status import TaskStatus

    complete_count = sum(1 for t in tasks if t.status == TaskStatus.COMPLETE)
    incomplete_count = total - complete_count
    print(
        f"\nTotal tasks: {total} ({incomplete_count} incomplete, {complete_count} complete)"
    )
    print()


def display_success(message: str) -> None:
    """
    Display a success message with visual indicator.

    Args:
        message: Success message to display
    """
    print(f"\n[OK] {message}\n")


def display_error(message: str) -> None:
    """
    Display an error message with visual indicator.

    Args:
        message: Error message to display
    """
    print(f"\n[X] Error: {message}\n")
