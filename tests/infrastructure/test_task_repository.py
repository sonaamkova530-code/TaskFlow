import pytest
from uuid import uuid4
from taskflow.infrastructure.repositories import DjangoTaskRepository
from taskflow.domain.entities import Task
from taskflow.domain.value_objects import TaskTitle, TaskStatus, TaskPriority

pytestmark = pytest.mark.django_db


@pytest.fixture
def repo() -> DjangoTaskRepository:
    return DjangoTaskRepository()


def test_save_and_get_by_id(repo):
    task = Task.create(title=TaskTitle('test_save_and_get_by_id'), priority=TaskPriority.LOW)
    repo.save(task)
    loaded = repo.get_by_id(task.id)
    assert loaded is not None
    assert loaded.id == task.id
    assert loaded.title == task.title
    assert loaded.priority == task.priority
    assert loaded.status == task.status
    assert repo.get_by_id(uuid4()) is None


def test_save_updates_existing_tasks(repo):
    task = Task.create(title=TaskTitle('test_save_updates_existing_tasks'), priority=TaskPriority.MEDIUM)
    repo.save(task)
    task.change_status(TaskStatus.IN_PROGRESS)
    task.assign(42)
    repo.save(task)
    loaded = repo.get_by_id(task.id)
    assert loaded.status == TaskStatus.IN_PROGRESS
    assert loaded.assignee_id == 42
    assert len(repo.list_all()) == 1


def test_list_all_with_filters(repo):
    task1 = Task.create(title=TaskTitle('test_list_all_with_filters'))
    task2 = Task.create(title=TaskTitle('test_list_all_with_filters'), assignee_id=1)
    task3 = Task.create(title=TaskTitle('test_list_all_with_filters'), assignee_id=2)
    for t in (task2, task3): t.change_status(TaskStatus.IN_PROGRESS)
    for t in (task1, task2, task3): repo.save(t)
    in_progress = repo.list_all(status=TaskStatus.IN_PROGRESS)
    filtered = repo.list_all(status=TaskStatus.IN_PROGRESS, assignee_id=1)
    assert len(repo.list_all()) == 3
    assert {t.id for t in in_progress} == {task2.id, task3.id}
    assert len(filtered) == 1
    assert filtered[0].id == task2.id


def test_delete_task(repo):
    task = Task.create(title=TaskTitle('test_delete_repository'), priority=TaskPriority.MEDIUM)
    repo.save(task)
    repo.delete(task.id)
    loaded = repo.get_by_id(task.id)
    assert loaded is None
