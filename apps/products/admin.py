from django.contrib import admin
from unfold.admin import ModelAdmin
from .models import Category, Product


@admin.register(Category)
class CategoryAdmin(ModelAdmin):
    list_display        = ("name", "parent", "slug", "icon", "order", "is_active")
    list_editable       = ("order", "is_active")
    list_filter         = ("parent", "is_active")
    search_fields       = ("name",)
    prepopulated_fields = {"slug": ("name",)}
    fieldsets = (
        ("🇷🇺 Русский", {
            "fields": ("name", "description"),
        }),
        ("🇬🇧 English", {
            "fields": ("name_en", "description_en"),
            "classes": ("collapse",),
        }),
        ("Настройки", {
            "fields": ("parent", "slug", "icon"),
        }),
        ("Статус", {
            "fields": ("order", "is_active"),
        }),
    )


@admin.register(Product)
class ProductAdmin(ModelAdmin):
    list_display        = ("name", "category", "dosage_form", "prescription_required", "is_active")
    list_filter         = ("category", "prescription_required", "is_active")
    search_fields       = ("name", "active_ingredient", "registration_number")
    prepopulated_fields = {"slug": ("name_en",), "slug_ru": ("name",)}
    fieldsets = (
        ("🇷🇺 Русский", {
            "fields": ("name", "short_description", "description"),
        }),
        ("🇬🇧 English", {
            "fields": ("name_en", "short_description_en", "description_en"),
            "classes": ("collapse",),
        }),
        ("Основная информация", {
            "fields": ("slug", "slug_ru", "category", "image"),
        }),
        ("Фармацевтические данные", {
            "fields": ("active_ingredient", "dosage_form",
                       "prescription_required", "manufacturer",
                       "registration_number"),
        }),
        ("SEO", {
            "fields": ("meta_title", "meta_description", "meta_keywords"),
            "classes": ("collapse",),
        }),
        ("Статус", {
            "fields": ("is_active",),
        }),
    )
