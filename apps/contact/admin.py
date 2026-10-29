from django.contrib import admin
from unfold.admin import ModelAdmin
from .models import ContactInfo, ContactMessage


@admin.register(ContactInfo)
class ContactInfoAdmin(ModelAdmin):
    fieldsets = (
        ("🇷🇺 Русский", {
            "fields": ("address", "working_hours"),
        }),
        ("🇬🇧 English", {
            "fields": ("address_en", "working_hours_en"),
            "classes": ("collapse",),
        }),
        ("Контакты", {
            "fields": ("phone", "phone_secondary", "email"),
        }),
        ("Карта", {
            "fields": ("google_maps_embed",),
            "classes": ("collapse",),
        }),
    )


@admin.register(ContactMessage)
class ContactMessageAdmin(ModelAdmin):
    list_display   = ("full_name", "email", "subject", "is_read", "created_at")
    list_filter    = ("is_read",)
    search_fields  = ("full_name", "email", "subject")
    list_editable  = ("is_read",)
    readonly_fields = ("full_name", "email", "phone",
                       "subject", "message", "created_at")

    def has_add_permission(self, request):
        return False
