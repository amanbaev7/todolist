from django.views.generic import ListView, CreateView, UpdateView, DeleteView, DetailView
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.urls import reverse_lazy
from django.db.models import Q
from .models import Todo

class TodoAccessMixin:
    """
    Миксин для централизованного управления выборкой данных.
    Реализует логику видимости: Админ видит всё, юзер — своё + публичное.
    """
    def get_queryset(self):
        user = self.request.user
        
        # Суперпользователь имеет доступ ко всем записям
        if user.is_superuser:
            return Todo.objects.select_related("owner").all()
        
        # Базовая выборка только публичных задач
        queryset = Todo.objects.select_related("owner").filter(is_public=True)
        
        # Для авторизованных добавляем их собственные задачи через OR (Q-объекты)
        if user.is_authenticated:
            queryset = Todo.objects.select_related("owner").filter(Q(owner=user) | Q(is_public=True))
            
        return queryset.distinct()

class TodoListView(TodoAccessMixin, ListView):
    """Список задач с учетом прав доступа."""
    model = Todo
    template_name = "todos/todo_list.html"
    context_object_name = "todos"
    paginate_by = 20

class TodoDetailView(TodoAccessMixin, DetailView):
    """Детальный просмотр задачи с учетом прав доступа (через get_queryset миксина)."""
    model = Todo
    template_name = "todos/todo_detail.html"

class TodoCreateView(LoginRequiredMixin, CreateView):
    """Создание новой задачи. Владелец подставляется автоматически из request."""
    model = Todo
    fields = ["title", "description", "status", "is_public"]
    template_name = "todos/todo_form.html"
    success_url = reverse_lazy("todo_list")

    def form_valid(self, form):
        # Автоматическое назначение текущего пользователя владельцем
        form.instance.owner = self.request.user
        return super().form_valid(form)

class TodoUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    """Редактирование задачи с проверкой прав владения."""
    model = Todo
    fields = ["title", "description", "status", "is_public"]
    template_name = "todos/todo_form.html"
    success_url = reverse_lazy("todo_list")

    def test_func(self):
        """Проверка: редактировать может только владелец или админ."""
        obj = self.get_object()
        return self.request.user == obj.owner or self.request.user.is_superuser

class TodoDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    """Удаление задачи с проверкой прав владения."""
    model = Todo
    template_name = "todos/todo_confirm_delete.html"
    success_url = reverse_lazy("todo_list")

    def test_func(self):
        """Проверка: удалять может только владелец или админ."""
        obj = self.get_object()
        return self.request.user == obj.owner or self.request.user.is_superuser