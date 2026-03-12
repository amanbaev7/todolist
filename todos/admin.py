from django.contrib import admin
from .models import Todo

@admin.register(Todo)
class TodoAdmin(admin.ModelAdmin):
    """
    Настройка административной панели для модели задач.
    Делаем интерфейс информативным и удобным.
    """
    
    # Список полей, отображаемых в таблице
    list_display = (
        "title", 
        "owner", 
        "status", 
        "is_public", 
        "created_at"
    )
    
    # Кликабельные ссылки для перехода к редактированию
    list_display_links = ("title",)
    
    # Боковой фильтр для быстрой сортировки
    list_filter = ("status", "is_public", "created_at", "owner")
    
    # Поля, по которым работает поиск (поддерживает связанные поля через __)
    search_fields = ("title", "description", "owner__username")
    
    # Возможность редактировать статус прямо из списка, не заходя внутрь
    list_editable = ("status", "is_public")
    
    # Автоматическое разделение интерфейса на логические блоки
    fieldsets = (
        ("Основная информация", {
            "fields": ("title", "description", "owner")
        }),
        ("Настройки доступа и статус", {
            "fields": ("status", "is_public"),
            "classes": ("collapse",), # Блок можно свернуть
        }),
        ("Даты", {
            "fields": ("created_at", "updated_at"),
        }),
    )

    # Поля только для чтения (автоматические даты нельзя менять вручную)
    readonly_fields = ("created_at", "updated_at")

    # Количество объектов на одной странице
    list_per_page = 20