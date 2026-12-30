from django.urls import path

from taskflow.interfaces.api.views import (
    TaskAssigneeView, TaskDetailView, TaskListCreateView, TaskStatusView,
)

urlpatterns = [
    path("tasks/", TaskListCreateView.as_view(), name="task-list-create"),
    path("tasks/<uuid:task_id>/", TaskDetailView.as_view(), name="task-detail"),
    path("tasks/<uuid:task_id>/status/", TaskStatusView.as_view(), name="task-status"),
    path("task/<uuid:task_id>/assign/", TaskAssigneeView.as_view(), name="task-assign"),
]
