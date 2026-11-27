from dataclasses import dataclass, field
from uuid import UUID, uuid4

from taskflow.domain.exceptions import InvalidStatusError, DomainValidationError
from taskflow.domain.value_objects import TaskStatus, TaskTitle, TaskPriority
from datetime import datetime, timezone
from taskflow.domain.events import DomainEvent, TaskCreated, TaskStatusChanged, TaskAssigned

ALLOWED_TRANSITIONS: dict[TaskStatus, set[TaskStatus]] = {
    TaskStatus.TODO: {TaskStatus.IN_PROGRESS, TaskStatus.CANCELED},
    TaskStatus.IN_PROGRESS: {TaskStatus.IN_REVIEW, TaskStatus.TODO, TaskStatus.CANCELED},
    TaskStatus.IN_REVIEW: {TaskStatus.DONE, TaskStatus.IN_PROGRESS, TaskStatus.CANCELED},
    TaskStatus.DONE: set(),
    TaskStatus.CANCELED: set()
}


@dataclass
class Task:
    id: UUID
    title: TaskTitle
    description: str = ""
    status: TaskStatus = TaskStatus.TODO
    priority: TaskPriority = TaskPriority.MEDIUM
    assignee_id: int | None = None
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))
    updated_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))
    _events: list[DomainEvent] = field(default_factory=list, init=False, repr=False)

    @classmethod
    def create(cls, title: TaskTitle, description: str = "", priority: TaskPriority = TaskPriority.MEDIUM,
               assignee_id: int | None = None) -> "Task":
        now = datetime.now(timezone.utc)
        task = cls(id=uuid4(),
                   title=title,
                   description=description,
                   priority=priority,
                   assignee_id=assignee_id,
                   created_at=now,
                   updated_at=now, )
        task._events.append(TaskCreated(task_id=task.id, title=title.value, priority=priority))
        return task

    def change_status(self, new_status: TaskStatus) -> None:
        if new_status == self.status:
            return
        if new_status not in ALLOWED_TRANSITIONS[self.status]:
            raise InvalidStatusError(f"Cannot transition task from {self.status} to {new_status}")
        old_status = self.status
        self._events.append(TaskStatusChanged(task_id=self.id, old_status=old_status, new_status=new_status))
        self.status = new_status
        self.updated_at = datetime.now(timezone.utc)

    def assign(self, user_id: int) -> None:
        if self.status in {TaskStatus.DONE, TaskStatus.CANCELED}:
            raise DomainValidationError("Cannot assign a user to a closed task.")
        self.assignee_id = user_id
        self._events.append(TaskAssigned(task_id=self.id, assignee_id=self.assignee_id))
        self.updated_at = datetime.now(timezone.utc)

    def rename(self, new_title: TaskTitle) -> None:
        self.title = new_title
        self.updated_at = datetime.now(timezone.utc)

    def pull_events(self) -> list[DomainEvent]:
        events = list(self._events)
        self._events.clear()
        return events
