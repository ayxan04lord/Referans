from django.contrib import admin
from django.utils.html import format_html
from unfold.admin import ModelAdmin
from .models import Vacancy, JobApplication


@admin.register(Vacancy)
class VacancyAdmin(ModelAdmin):
    list_display  = ("title", "location", "employment_type", "order", "is_active")
    list_editable = ("order", "is_active")
    search_fields = ("title", "title_en")
    fieldsets = (
        ("🇷🇺 Русский", {
            "fields": ("title", "location", "employment_type", "description", "requirements"),
        }),
        ("🇬🇧 English", {
            "fields": ("title_en", "location_en", "employment_type_en", "description_en", "requirements_en"),
            "classes": ("collapse",),
        }),
        ("Статус", {
            "fields": ("order", "is_active"),
        }),
    )


@admin.register(JobApplication)
class JobApplicationAdmin(ModelAdmin):
    list_display  = ("full_name_display", "email", "phone", "vacancy", "created_at", "is_reviewed")
    list_filter   = ("is_reviewed", "vacancy")
    search_fields = ("first_name", "last_name", "email", "phone")
    list_editable = ("is_reviewed",)
    readonly_fields = (
        "vacancy", "first_name", "last_name", "email", "phone",
        "city", "education", "cover_letter", "cv_file_link", "created_at",
    )
    fieldsets = (
        ("Кандидат", {
            "fields": (
                "vacancy", "first_name", "last_name",
                "email", "phone", "city", "education",
            ),
        }),
        ("Материалы", {
            "fields": ("cover_letter", "cv_file_link"),
        }),
        ("Статус", {
            "fields": ("is_reviewed", "created_at"),
        }),
    )

    def has_add_permission(self, request):
        return False

    @admin.display(description="Имя Фамилия")
    def full_name_display(self, obj):
        return f"{obj.first_name} {obj.last_name}"

    @admin.display(description="Резюме (CV)")
    def cv_file_link(self, obj):
        if obj.cv_file:
            return format_html(
                '<a href="{}" target="_blank" download>📄 Скачать резюме</a>',
                obj.cv_file.url,
            )
        return "—"
