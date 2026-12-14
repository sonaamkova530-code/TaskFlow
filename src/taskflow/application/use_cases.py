from uuid import UUID

from taskflow.domain.entities import Task
from taskflow.domain.exceptions import DomainValidationError, NotFoundError
from taskflow.domain.repositories import TaskRepository
from taskflow.application.dto import (
    TaskDTO,
    CreateTaskCommand,
    ListTasksQuery,
    ChangeTaskStatusCommand, AssignTaskCommand,
)
from taskflow.domain.value_objects import TaskTitle, TaskPriority, TaskStatus


class CreateTaskUseCase:
    def __init__(self, repo: TaskRepository) -> None:
        self._repo = repo

    def execute(self, command: CreateTaskCommand) -> TaskDTO:
        title = TaskTitle(command.title)
        try:
            priority = TaskPriority(command.priority)
        except ValueError as e:
            raise DomainValidationError(f"Invalid priority: {command.priority}") from e

        task = Task.create(
            title=title,
            description=command.description,
            priority=priority,
            assignee_id=command.assignee_id, )
        self._repo.save(task)
        task.pull_events()
        return TaskDTO.from_entity(task)


class GetTaskUseCase:
    def __init__(self, repo: TaskRepository) -> None:
        self._repo = repo

    def execute(self, task_id: UUID) -> TaskDTO:
        task = self._repo.get_by_id(task_id)
        if task is None:
            raise NotFoundError(f"Task with id {task_id} not found")
        return TaskDTO.from_entity(task)


class ListTasksUseCase:
    def __init__(self, repo: TaskRepository) -> None:
        self._repo = repo

    def execute(self, query: ListTasksQuery) -> list[TaskDTO]:
        status: TaskStatus | None = None
        if query.status is not None:
            try:
                status = TaskStatus(query.status)
            except ValueError as e:
                raise DomainValidationError(f"Invalid status: {query.status}") from e

        tasks = self._repo.list_all(status=status, assignee_id=query.assignee_id)
        return [TaskDTO.from_entity(task) for task in tasks]


class ChangeTaskStatusUseCase:
    def __init__(self, repo: TaskRepository) -> None:
        self._repo = repo

    def execute(self, command: ChangeTaskStatusCommand) -> TaskDTO:
        task = self._repo.get_by_id(command.task_id)
        if task is None:
            raise NotFoundError(f"Task with id {command.task_id} not found")

        try:
            new_status = TaskStatus(command.new_status)
        except ValueError as e:
            raise DomainValidationError(f"Invalid status: {command.new_status}") from e
        task.change_status(new_status)
        self._repo.save(task)
        task.pull_events()
        return TaskDTO.from_entity(task)


class AssignTaskUseCase:
    def __init__(self, repo: TaskRepository) -> None:
        self._repo = repo

    def execute(self, command: AssignTaskCommand) -> TaskDTO:
        task = self._repo.get_by_id(command.task_id)
        if task is None:
            raise NotFoundError(f"Task with id {command.task_id} not found")
        task.assign(command.assignee_id)
        self._repo.save(task)
        task.pull_events()
        return TaskDTO.from_entity(task)
