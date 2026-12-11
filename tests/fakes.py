from uuid import UUID

from taskflow.domain.repositories import TaskRepository
from taskflow.domain.entities import Task
from taskflow.domain.value_objects import TaskStatus


class InMemoryTaskRepository(TaskRepository):
    def __init__(self) -> None:
        self._tasks: dict[UUID, Task] = {}

    def save(self, task: Task) -> None:
        self._tasks[task.id] = task

    def get_by_id(self, task_id: UUID) -> Task | None:
        return self._tasks.get(task_id)

    def list_all(
        self,
        status: TaskStatus | None = None,
        assignee_id: int | None = None,
    ) -> list[Task]:
        tasks = list(self._tasks.values())
        if status is not None:
            tasks = [task for task in tasks if task.status == status]
        if assignee_id is not None:
            tasks = [task for task in tasks if task.assignee_id == assignee_id]
        return tasks

    def delete(self, task_id: UUID) -> None:
        self._tasks.pop(task_id, None)
