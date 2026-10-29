from django.contrib import admin
from unfold.admin import ModelAdmin
from .models import Department, TeamMember


@admin.register(Department)
class DepartmentAdmin(ModelAdmin):
    list_display  = ("name", "order", "is_active")
    list_editable = ("order", "is_active")
    fieldsets = (
        ("🇷🇺 Русский", {"fields": ("name",)}),
        ("🇬🇧 English", {"fields": ("name_en",), "classes": ("collapse",)}),
        ("Статус",       {"fields": ("order", "is_active")}),
    )


@admin.register(TeamMember)
class TeamMemberAdmin(ModelAdmin):
    list_display  = ("full_name", "position", "department", "order", "is_active")
    list_filter   = ("department", "is_active")
    search_fields = ("full_name", "position")
    list_editable = ("order", "is_active")
    fieldsets = (
        ("Личные данные", {
            "fields": ("full_name", "full_name_en", "department", "photo"),
        }),
        ("🇷🇺 Русский", {
            "fields": ("position", "bio"),
        }),
        ("🇬🇧 English", {
            "fields": ("position_en", "bio_en"),
            "classes": ("collapse",),
        }),
        ("Контакты", {
            "fields": ("email", "phone"),
        }),
        ("Социальные сети", {
            "fields": ("linkedin", "facebook"),
            "classes": ("collapse",),
        }),
        ("Статус", {
            "fields": ("order", "is_active"),
        }),
    )
