"""Task domain model."""
from dataclasses import dataclass


@dataclass
class Task:
    """Represents a todo item.

    Attributes:
        id: Unique integer identifier (auto-incremented, immutable)
        title: Non-empty task title (required)
        description: Optional task description (default: empty string)
        completed: Completion status (default: False/pending)
    """
    id: int
    title: str
    description: str = ""
    completed: bool = False
