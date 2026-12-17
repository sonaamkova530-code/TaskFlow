import pytest

from taskflow.application.dto import CreateTaskCommand
from taskflow.application.use_cases import CreateTaskUseCase
from taskflow.domain.exceptions import DomainValidationError
from tests.fakes import InMemoryTaskRepository


@pytest.fixture
def repo() -> InMemoryTaskRepository:
    return InMemoryTaskRepository()


def test_create_task_success(repo):
    use_case = CreateTaskUseCase(repo)
    dto = use_case.execute(
        CreateTaskCommand(
            title="  Launch MVP  ",
            description="First release",
            priority="high",
            assignee_id=7,
        ),
    )
    assert dto.title == "Launch MVP"
    assert dto.status == "todo"
    assert dto.priority == "high"
    assert dto.assignee_id == 7
    saved = repo.get_by_id(dto.id)
    assert saved is not None
    assert saved.pull_events() == []


def test_create_task_invalid_title_does_not_save(repo):
    use_case = CreateTaskUseCase(repo)
    with pytest.raises(DomainValidationError):
        use_case.execute(CreateTaskCommand(title="ab"))
    assert repo.list_all() == []


def test_create_invalid_priority_does_not_save(repo):
    use_case = CreateTaskUseCase(repo)
    with pytest.raises(DomainValidationError):
        use_case.execute(CreateTaskCommand(title="Launch MVP", priority="urgent"))
    assert repo.list_all() == []
