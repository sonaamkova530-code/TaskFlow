from abc import ABC, abstractmethod
from uuid import UUID

from taskflow.domain.entities import Task
from taskflow.domain.value_objects import TaskStatus


class TaskRepository(ABC):
    @abstractmethod
    def save(self, task: Task) -> None:
        pass

    @abstractmethod
    def get_by_id(self, task_id: UUID) -> Task | None:
        pass

    @abstractmethod
    def list_all(self, status: TaskStatus | None = None, assignee_id: int | None = None) -> list[Task]:
        pass

    @abstractmethod
    def delete(self, task_id: UUID) -> None:
        pass
