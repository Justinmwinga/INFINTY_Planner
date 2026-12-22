
from dataclasses import dataclass, field
from datetime import datetime


@dataclass
class Task:
    """Represents a task in INFINTY Planner."""

    title: str
    description: str = ""
    priority: str = "Medium"
    due_date: str | None = None
    completed: bool = False
    task_id: int | None = None

    created_at: str = field(
        default_factory=lambda: datetime.now().isoformat(
            timespec="seconds"
        )
    )
