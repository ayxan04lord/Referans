from django.contrib import admin
from unfold.admin import ModelAdmin
from .models import AboutPage, Statistic, Certificate


@admin.register(AboutPage)
class AboutPageAdmin(ModelAdmin):
    fieldsets = (
        ("🇷🇺 Русский", {
            "fields": ("title", "body"),
        }),
        ("🇬🇧 English", {
            "fields": ("title_en", "body_en"),
            "classes": ("collapse",),
        }),
        ("Миссия / Видение (RU)", {
            "fields": ("mission", "vision"),
            "classes": ("collapse",),
        }),
        ("Миссия / Видение (EN)", {
            "fields": ("mission_en", "vision_en"),
            "classes": ("collapse",),
        }),
        ("Изображение", {
            "fields": ("image", "founded_year"),
        }),
        ("SEO", {
            "fields": ("meta_title", "meta_description", "meta_keywords"),
            "classes": ("collapse",),
        }),
    )


@admin.register(Statistic)
class StatisticAdmin(ModelAdmin):
    list_display  = ("label", "value", "order", "is_active")
    list_editable = ("order", "is_active")
    fieldsets = (
        ("🇷🇺 Русский", {
            "fields": ("label",),
        }),
        ("🇬🇧 English", {
            "fields": ("label_en",),
            "classes": ("collapse",),
        }),
        ("Значение / Статус", {
            "fields": ("value", "icon", "order", "is_active"),
        }),
    )


@admin.register(Certificate)
class CertificateAdmin(ModelAdmin):
    list_display  = ("name", "issued_by", "issued_date", "order", "is_active")
    list_editable = ("order", "is_active")
    fieldsets = (
        ("Сертификат", {
            "fields": ("name", "image", "issued_by", "issued_date"),
        }),
        ("Статус", {
            "fields": ("order", "is_active"),
        }),
    )
