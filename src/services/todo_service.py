"""Todo service for managing tasks in memory."""

from models.task import Task
from models.task_status import TaskStatus


class TodoService:
    """Service layer for managing todo tasks in memory."""

    def __init__(self) -> None:
        """Initialize empty task collection with ID counter."""
        self.tasks: dict[int, Task] = {}
        self.next_id: int = 1

    def add_task(self, title: str, description: str) -> Task:
        """
        Create and add a new task.

        Args:
            title: Task title (non-empty)
            description: Task description (non-empty)

        Returns:
            The created Task object with assigned ID
        """
        task = Task(
            id=self.next_id,
            title=title,
            description=description,
            status=TaskStatus.INCOMPLETE,
        )
        self.tasks[self.next_id] = task
        self.next_id += 1
        return task

    def get_all_tasks(self) -> list[Task]:
        """
        Retrieve all tasks.

        Returns:
            List of all Task objects (empty list if no tasks)
        """
        return list(self.tasks.values())

    def get_task_by_id(self, task_id: int) -> Task | None:
        """
        Retrieve a task by ID.

        Args:
            task_id: The unique identifier of the task

        Returns:
            Task object if found, None if not found
        """
        return self.tasks.get(task_id)

    def toggle_task_status(self, task_id: int) -> bool:
        """
        Toggle task completion status between COMPLETE and INCOMPLETE.

        Args:
            task_id: The unique identifier of the task

        Returns:
            True if task was found and toggled, False if not found
        """
        task = self.get_task_by_id(task_id)
        if task is None:
            return False

        # Toggle status
        if task.status == TaskStatus.COMPLETE:
            task.status = TaskStatus.INCOMPLETE
        else:
            task.status = TaskStatus.COMPLETE

        return True

    def update_task(
        self, task_id: int, title: str | None = None, description: str | None = None
    ) -> bool:
        """
        Update task title and/or description.

        Args:
            task_id: The unique identifier of the task
            title: New title (None to keep current)
            description: New description (None to keep current)

        Returns:
            True if task was found and updated, False if not found
        """
        task = self.get_task_by_id(task_id)
        if task is None:
            return False

        if title is not None:
            task.title = title
        if description is not None:
            task.description = description

        return True

    def delete_task(self, task_id: int) -> bool:
        """
        Delete a task.

        Args:
            task_id: The unique identifier of the task

        Returns:
            True if task was found and deleted, False if not found
        """
        if task_id in self.tasks:
            del self.tasks[task_id]
            return True
        return False
