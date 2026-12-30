from uuid import UUID

from rest_framework.views import APIView

from rest_framework import status
from rest_framework.response import Response

from taskflow.application.dto import (
    ListTasksQuery,
    CreateTaskCommand,
    AssignTaskCommand,
    ChangeTaskStatusCommand,
)
from taskflow.application.use_cases import (
    GetTaskUseCase,
    ListTasksUseCase,
    ChangeTaskStatusUseCase,
    AssignTaskUseCase, CreateTaskUseCase,
)
from taskflow.interfaces.api.serializers import (
    TaskResponseSerializer,
    TaskCreateSerializer,
    TaskStatusSerializer,
    TaskAssignSerializer,
)
from taskflow.domain.exceptions import (
    DomainValidationError, InvalidStatusError, NotFoundError,
)
from taskflow.infrastructure.repositories import DjangoTaskRepository

DOMAIN_ERRORS = (
    DomainValidationError,
    InvalidStatusError,
    NotFoundError,
)


def get_task_repo() -> DjangoTaskRepository:
    return DjangoTaskRepository()


def handle_domain_error(exc: Exception) -> Response:
    if isinstance(exc, DomainValidationError):
        return Response({"detail": str(exc)}, status=status.HTTP_400_BAD_REQUEST)
    if isinstance(exc, InvalidStatusError):
        return Response({"detail": str(exc)}, status=status.HTTP_409_CONFLICT)
    if isinstance(exc, NotFoundError):
        return Response({"detail": str(exc)}, status=status.HTTP_404_NOT_FOUND)
    raise exc


class TaskDetailView(APIView):
    def get(self, request, task_id: UUID) -> Response:
        try:
            dto = GetTaskUseCase(get_task_repo()).execute(task_id)
        except DOMAIN_ERRORS as exc:
            return handle_domain_error(exc)
        return Response(TaskResponseSerializer(dto).data, status=status.HTTP_200_OK)


class TaskListCreateView(APIView):
    def get(self, request) -> Response:
        task_status = request.query_params.get("status")
        raw_assignee_id = request.query_params.get("assignee_id")
        assignee_id: int | None = None
        if raw_assignee_id is not None:
            try:
                assignee_id = int(raw_assignee_id)
            except ValueError:
                return Response(
                    {"detail": f"Assignee id {raw_assignee_id} must be an integer"},
                    status=status.HTTP_400_BAD_REQUEST,
                )
        query = ListTasksQuery(status=task_status, assignee_id=assignee_id)
        try:
            dtos = ListTasksUseCase(get_task_repo()).execute(query)
        except DOMAIN_ERRORS as exc:
            return handle_domain_error(exc)
        return Response(
            TaskResponseSerializer(dtos, many=True).data,
            status=status.HTTP_200_OK, )

    def post(self, request) -> Response:
        serializer = TaskCreateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        command = CreateTaskCommand(**serializer.validated_data)
        try:
            dto = CreateTaskUseCase(get_task_repo()).execute(command)
        except DOMAIN_ERRORS as exc:
            return handle_domain_error(exc)
        return Response(
            TaskResponseSerializer(dto).data,
            status=status.HTTP_201_CREATED,
        )


class TaskStatusView(APIView):
    def patch(self, request, task_id: UUID):
        serializer = TaskStatusSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        command = ChangeTaskStatusCommand(
            task_id=task_id,
            new_status=serializer.validated_data["status"], )
        try:
            dto = ChangeTaskStatusUseCase(get_task_repo()).execute(command)
        except DOMAIN_ERRORS as exc:
            return handle_domain_error(exc)
        return Response(TaskResponseSerializer(dto).data, status=status.HTTP_200_OK)


class TaskAssigneeView(APIView):
    def patch(self, request, task_id: UUID):
        serializer = TaskAssignSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        command = AssignTaskCommand(
            task_id=task_id,
            assignee_id=serializer.validated_data["assignee_id"], )
        try:
            dto = AssignTaskUseCase(get_task_repo()).execute(command)
        except DOMAIN_ERRORS as exc:
            return handle_domain_error(exc)
        return Response(TaskResponseSerializer(dto).data, status=status.HTTP_200_OK)
