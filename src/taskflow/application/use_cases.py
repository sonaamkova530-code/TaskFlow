from taskflow.domain.entities import Task
from taskflow.domain.exceptions import DomainValidationError
from taskflow.domain.repositories import TaskRepository
from taskflow.application.dto import TaskDTO, CreateTaskCommand
from taskflow.domain.value_objects import TaskTitle, TaskPriority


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
