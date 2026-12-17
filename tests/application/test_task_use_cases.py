from uuid import uuid4

import pytest
from taskflow.application.use_cases import (
    CreateTaskUseCase,
    GetTaskUseCase,
    ChangeTaskStatusUseCase, AssignTaskUseCase, ListTasksUseCase,
)
from taskflow.application.dto import (
    CreateTaskCommand,
    ListTasksQuery,
    AssignTaskCommand,
    ChangeTaskStatusCommand,
)
from taskflow.domain.exceptions import (
    NotFoundError,
    DomainValidationError,
    InvalidStatusError,
)
from tests.fakes import InMemoryTaskRepository


@pytest.fixture
def repo() -> InMemoryTaskRepository:
    return InMemoryTaskRepository()


def test_get_task_success(repo):
    created = CreateTaskUseCase(repo).execute(CreateTaskCommand(title='Write tests'))
    fetched = GetTaskUseCase(repo).execute(created.id)
    assert fetched.id == created.id
    assert fetched.title == 'Write tests'


def test_get_task_not_found(repo):
    with pytest.raises(NotFoundError):
        GetTaskUseCase(repo).execute(uuid4())


def test_list_tasks_filters_and_invalid_status(repo):
    task1 = CreateTaskUseCase(repo).execute(CreateTaskCommand(title='Write test 1'))
    task2 = CreateTaskUseCase(repo).execute(
        command=CreateTaskCommand(
            title='Write test 2',
            assignee_id=1,
        ),
    )
    task2 = ChangeTaskStatusUseCase(repo).execute(
        ChangeTaskStatusCommand(task_id=task2.id, new_status="in_progress"),
    )
    assert ListTasksUseCase(repo).execute(ListTasksQuery()) == [task1, task2]
    assert ListTasksUseCase(repo).execute(
        ListTasksQuery(status='in_progress', assignee_id=1),
    ) == [task2]
    with pytest.raises(DomainValidationError):
        ListTasksUseCase(repo).execute(ListTasksQuery(status='unknown'))


def test_change_status_valid_and_invalid_transition(repo):
    task1 = CreateTaskUseCase(repo).execute(CreateTaskCommand(title='Write test 1'))
    task2 = CreateTaskUseCase(repo).execute(CreateTaskCommand(title='Write test 2'))
    task1 = ChangeTaskStatusUseCase(repo).execute(
        ChangeTaskStatusCommand(task_id=task1.id, new_status='in_progress'),
    )
    assert task1.status == 'in_progress'
    saved = repo.get_by_id(task1.id)
    assert saved is not None
    assert saved.status.value == 'in_progress'
    with pytest.raises(DomainValidationError):
        ChangeTaskStatusUseCase(repo).execute(
            ChangeTaskStatusCommand(task_id=task1.id, new_status='archived'),
        )
    with pytest.raises(InvalidStatusError):
        ChangeTaskStatusUseCase(repo).execute(
            ChangeTaskStatusCommand(task_id=task2.id, new_status='done'),
        )


def test_change_status_not_found(repo):
    with pytest.raises(NotFoundError):
        ChangeTaskStatusUseCase(repo).execute(
            ChangeTaskStatusCommand(task_id=uuid4(), new_status='in_progress'),
        )


def test_assign_task_success_and_not_found(repo):
    created = CreateTaskUseCase(repo).execute(CreateTaskCommand(title='Write tests'))
    updated = AssignTaskUseCase(repo).execute(
        AssignTaskCommand(task_id=created.id, assignee_id=99),
    )
    assert updated.assignee_id == 99
    assert repo.get_by_id(created.id).assignee_id == 99
    with pytest.raises(NotFoundError):
        AssignTaskUseCase(repo).execute(
            AssignTaskCommand(task_id=uuid4(), assignee_id=99),
        )
