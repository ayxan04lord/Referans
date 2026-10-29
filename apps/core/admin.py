from django.contrib import admin
from unfold.admin import ModelAdmin
from unfold.decorators import display
from .models import SiteSettings


@admin.register(SiteSettings)
class SiteSettingsAdmin(ModelAdmin):
    """
    Админка для настроек сайта с Unfold дизайном
    """
    
    # Отключаем возможность добавления/удаления (singleton)
    def has_add_permission(self, request):
        # Разрешаем добавление только если записи еще нет
        return not SiteSettings.objects.exists()
    
    def has_delete_permission(self, request, obj=None):
        # Запрещаем удаление
        return False
    
    # Организация полей в секции
    fieldsets = (
        ("Логотипы и иконки", {
            "fields": ("logo", "logo_dark", "favicon"),
            "description": "Загрузите логотипы для светлой и темной темы, а также favicon"
        }),
        ("Информация о компании", {
            "fields": ("site_name", "site_description", "site_description_en"),
        }),
        ("Контактная информация", {
            "fields": ("phone", "email", "address"),
            "classes": ["collapse"],
        }),
        ("Социальные сети", {
            "fields": ("facebook_url", "instagram_url", "linkedin_url", "youtube_url"),
            "classes": ["collapse"],
        }),
        ("SEO настройки", {
            "fields": ("meta_keywords", "google_analytics"),
            "classes": ["collapse"],
        }),
        ("Служебная информация", {
            "fields": ("created_at", "updated_at"),
            "classes": ["collapse"],
        }),
    )
    
    readonly_fields = ("created_at", "updated_at")
    
    # Кастомный дисплей для логотипов
    @display(description="Логотип (превью)", label=True)
    def logo_preview(self, obj):
        if obj.logo:
            return f'<img src="{obj.logo.url}" style="max-height: 50px;" />'
        return "Не загружено"
    
    # Unfold настройки
    list_display = ["site_name", "phone", "email", "updated_at"]
    search_fields = ["site_name", "phone", "email"]
    
    # Улучшенные виджеты для URL полей
    class Media:
        css = {
            'all': ('admin/css/widgets.css',)
        }
