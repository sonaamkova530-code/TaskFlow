from taskflow.domain.entities import Task
from taskflow.domain.value_objects import TaskStatus, TaskPriority, TaskTitle
from taskflow.infrastructure.db.models import TaskModel


class TaskMapper:
    @staticmethod
    def to_domain(model: TaskModel) -> Task:
        return Task(
        id=model.id,
        title=TaskTitle(model.title),
        description=model.description,
        status=TaskStatus(model.status),
        priority=TaskPriority(model.priority),
        assignee_id=model.assignee_id,
        created_at=model.created_at,
        updated_at=model.updated_at,
        )

    @staticmethod
    def to_orm(entity: Task) -> TaskModel:
        return TaskModel(
        id=entity.id,
        title=entity.title.value,
        description=entity.description,
        status=entity.status.value,
        priority=entity.priority.value,
        assignee_id=entity.assignee_id,
        created_at=entity.created_at,
        updated_at=entity.updated_at,
        )
