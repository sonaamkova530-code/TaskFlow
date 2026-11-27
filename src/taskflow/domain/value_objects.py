from enum import StrEnum
from dataclasses import dataclass
from taskflow.domain.exceptions import DomainValidationError


class TaskStatus(StrEnum):
    TODO = "todo"
    IN_PROGRESS = "in_progress"
    IN_REVIEW = "in_review"
    DONE = "done"
    CANCELED = "canceled"


class TaskPriority(StrEnum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"


@dataclass(frozen=True)
class TaskTitle:
    value: str

    def __post_init__(self) -> None:
        cleaned = self.value.strip()
        if not 3 <= len(cleaned) <= 120:
            raise DomainValidationError("Task title must be between 3 and 120 characters.")
        object.__setattr__(self, "value", cleaned)
