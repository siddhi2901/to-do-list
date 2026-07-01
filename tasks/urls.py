from django.urls import path

from .views import (
    TaskCreateView,
    TaskDeleteView,
    TaskListView,
    TaskUpdateView,
    toggle_task_status,
)

urlpatterns = [
    path("", TaskListView.as_view(), name="task_list"),
    path("tasks/add/", TaskCreateView.as_view(), name="task_add"),
    path("tasks/<int:pk>/edit/", TaskUpdateView.as_view(), name="task_edit"),
    path("tasks/<int:pk>/delete/", TaskDeleteView.as_view(), name="task_delete"),
    path("tasks/<int:pk>/toggle/", toggle_task_status, name="task_toggle"),
]
