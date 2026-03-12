from django.db import models
from django.contrib.auth import get_user_model

# Динамическое получение модели пользователя. 
# Гарантирует работу кода, даже если в проекте переопределен AUTH_USER_MODEL.
User = get_user_model()

class Todo(models.Model):
    """
    Модель задачи (ToDo).
    Инкапсулирует бизнес-логику хранения и состояния задач.
    """

    class Status(models.TextChoices):
        """
        Перечисление статусов. 
        Использование TextChoices обеспечивает типобезопасность и читаемость в БД.
        """
        PENDING = "pending", "Ожидает"
        IN_PROGRESS = "in_progress", "В процессе"
        DONE = "done", "Завершена"

    title = models.CharField(
        max_length=255, 
        verbose_name="Заголовок",
        help_text="Краткое описание сути задачи."
    )
    description = models.TextField(
        blank=True, 
        verbose_name="Подробное описание",
        help_text="Дополнительные детали (опционально)."
    )
    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.PENDING,
        verbose_name="Текущий статус"
    )
    owner = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="todos",
        verbose_name="Владелец",
        help_text="Пользователь, за которым закреплена задача."
    )
    is_public = models.BooleanField(
        default=False,
        verbose_name="Публичный доступ",
        help_text="Если флаг установлен, задачу увидят другие пользователи."
    )
    created_at = models.DateTimeField(
        auto_now_add=True, 
        verbose_name="Создано"
    )
    updated_at = models.DateTimeField(
        auto_now=True, 
        verbose_name="Обновлено"
    )

    class Meta:
        verbose_name = "Задача"
        verbose_name_plural = "Задачи"
        # Сортировка по умолчанию: сначала новые задачи
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.title} (Владелец: {self.owner.username})"