"""Task data model for todo items."""

from dataclasses import dataclass
from .task_status import TaskStatus


@dataclass
class Task:
    """Represents a todo task with unique ID, title, description, and status."""

    id: int
    title: str
    description: str
    status: TaskStatus
