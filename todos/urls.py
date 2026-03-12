from django.urls import path
from .views import (
    TodoListView,
    TodoDetailView,
    TodoCreateView,
    TodoUpdateView,
    TodoDeleteView
)

# Пространство имен приложения (опционально, но крайне полезно для больших проектов)
# app_name = "todos"

urlpatterns = [
    # Главная страница: Список всех доступных задач
    path("", TodoListView.as_view(), name="todo_list"),

    # Создание новой задачи (требует авторизации через LoginRequiredMixin в view)
    path("create/", TodoCreateView.as_view(), name="todo_create"),

    # Детальный просмотр конкретной задачи по её первичному ключу (ID)
    path("<int:pk>/", TodoDetailView.as_view(), name="todo_detail"),

    # Редактирование задачи (защищено проверкой владельца в TodoUpdateView)
    path("<int:pk>/update/", TodoUpdateView.as_view(), name="todo_update"),

    # Удаление задачи (с подтверждением через отдельный шаблон)
    path("<int:pk>/delete/", TodoDeleteView.as_view(), name="todo_delete"),
]