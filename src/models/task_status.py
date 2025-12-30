"""Task status enumeration for completion state tracking."""

from enum import Enum


class TaskStatus(Enum):
    """Enumeration for task completion status."""

    INCOMPLETE = "incomplete"
    COMPLETE = "complete"
