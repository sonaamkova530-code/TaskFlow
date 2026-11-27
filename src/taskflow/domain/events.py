from dataclasses import dataclass, field
from datetime import datetime, timezone
from uuid import UUID
from taskflow.domain.value_objects import TaskPriority, TaskStatus


@dataclass(frozen=True)
class DomainEvent:
    occurred_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc), kw_only=True)

@dataclass(frozen=True)
class TaskCreated(DomainEvent):
    task_id: UUID
    title: str
    priority: TaskPriority

@dataclass(frozen=True)
class TaskStatusChanged(DomainEvent):
    task_id: UUID
    old_status: TaskStatus
    new_status: TaskStatus

@dataclass(frozen=True)
class TaskAssigned(DomainEvent):
    task_id: UUID
    assignee_id: int
