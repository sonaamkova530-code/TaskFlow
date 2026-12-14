from dataclasses import dataclass
from datetime import datetime
from uuid import UUID
from taskflow.domain.entities import Task


@dataclass(frozen=True)
class CreateTaskCommand:
    title: str
    description: str = ""
    priority: str = "medium"
    assignee_id: int | None = None


@dataclass(frozen=True)
class TaskDTO:
    id: UUID
    title: str
    description: str
    status: str
    priority: str
    assignee_id: int | None
    created_at: datetime
    updated_at: datetime

    @classmethod
    def from_entity(cls, task: Task) -> 'TaskDTO':
        return cls(
            id=task.id,
            title=task.title.value,
            description=task.description,
            status=task.status.value,
            priority=task.priority.value,
            assignee_id=task.assignee_id,
            created_at=task.created_at,
            updated_at=task.updated_at,
        )


@dataclass(frozen=True)
class ChangeTaskStatusCommand:
    task_id: UUID
    new_status: str


@dataclass(frozen=True)
class AssignTaskCommand:
    task_id: UUID
    assignee_id: str


@dataclass(frozen=True)
class ListTasksQuery:
    status: str | None = None
    assignee_id: str | None = None
