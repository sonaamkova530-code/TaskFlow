from uuid import UUID

from taskflow.domain.entities import Task
from taskflow.domain.repositories import TaskRepository
from taskflow.domain.value_objects import TaskStatus
from taskflow.infrastructure.db.models import TaskModel
from taskflow.infrastructure.db.mappers import TaskMapper


class DjangoTaskRepository(TaskRepository):
    def save(self, task: Task) -> None:
        model = TaskMapper.to_orm(task)
        model.save()

    def get_by_id(self, task_id: UUID) -> Task | None:
        model = TaskModel.objects.filter(id=task_id).first()
        if model is None:
            return None
        return TaskMapper.to_domain(model)

    def list_all(self, status: TaskStatus | None = None, assignee_id: int | None = None) -> list[Task]:
        queryset = TaskModel.objects.all()
        if status is not None:
            queryset = queryset.filter(status=status.value)
        if assignee_id is not None:
            queryset = queryset.filter(assignee_id=assignee_id)
        return [TaskMapper.to_domain(task) for task in queryset]

    def delete(self, task_id: UUID) -> None:
        TaskModel.objects.filter(id=task_id).delete()
