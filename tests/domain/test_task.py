import pytest
from taskflow.domain.exceptions import DomainValidationError, InvalidStatusError
from taskflow.domain.entities import Task
from taskflow.domain.value_objects import TaskTitle, TaskStatus, TaskPriority
from taskflow.domain.events import TaskCreated, TaskAssigned, TaskStatusChanged


@pytest.fixture
def task() -> Task:
    return Task.create(title=TaskTitle("Test task"))


def test_task_title_strip_whitespace() -> None:
    task = TaskTitle("    Fix bug   ")
    assert task.value == "Fix bug"


def test_task_title_too_short_raises_error() -> None:
    with pytest.raises(DomainValidationError):
        TaskTitle("Fb")


def test_task_create_sets_defaults_and_collects_events() -> None:
    task = Task.create(title=TaskTitle("Build API"))
    events = task.pull_events()
    assert task.status == TaskStatus.TODO
    assert isinstance(events[0], TaskCreated)
    assert task.pull_events() == []


def test_task_valid_and_invalid_status_transitions(task) -> None:
    task.change_status(TaskStatus.IN_PROGRESS)
    events = task.pull_events()
    assert task.status == TaskStatus.IN_PROGRESS
    assert isinstance(events[1], TaskStatusChanged)
    with pytest.raises(InvalidStatusError):
        task.change_status(TaskStatus.DONE)


def test_cannot_assign_closed_task(task) -> None:
    task.change_status(TaskStatus.CANCELED)
    with pytest.raises(DomainValidationError):
        task.assign(1)
