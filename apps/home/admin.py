from django.contrib import admin
from unfold.admin import ModelAdmin
from .models import HeroSlide, AboutSection, WhyUsItem, Testimonial, Partner, FAQItem


@admin.register(HeroSlide)
class HeroSlideAdmin(ModelAdmin):
    list_display  = ("title", "order", "is_active")
    list_editable = ("order", "is_active")
    fieldsets = (
        ("🇷🇺 Русский", {
            "fields": ("title", "subtitle", "description"),
        }),
        ("🇬🇧 English", {
            "fields": ("title_en", "subtitle_en", "description_en"),
            "classes": ("collapse",),
        }),
        ("Изображение", {
            "fields": ("background_image",),
        }),
        ("Кнопки", {
            "fields": ("button_text", "button_url", "button2_text", "button2_url"),
            "classes": ("collapse",),
        }),
        ("Статус", {
            "fields": ("order", "is_active"),
        }),
    )


@admin.register(AboutSection)
class AboutSectionAdmin(ModelAdmin):
    fieldsets = (
        ("🇷🇺 Русский", {
            "fields": ("badge", "title", "body"),
        }),
        ("🇬🇧 English", {
            "fields": ("badge_en", "title_en", "body_en"),
            "classes": ("collapse",),
        }),
        ("Изображение / Статистика", {
            "fields": ("image", "founded_year", "experience_label", "experience_label_en"),
        }),
        ("Кнопка", {
            "fields": ("button_text", "button_url"),
        }),
    )


@admin.register(WhyUsItem)
class WhyUsItemAdmin(ModelAdmin):
    list_display  = ("title", "icon", "order", "is_active")
    list_editable = ("order", "is_active")
    fieldsets = (
        ("🇷🇺 Русский", {
            "fields": ("icon", "title", "description"),
        }),
        ("🇬🇧 English", {
            "fields": ("title_en", "description_en"),
            "classes": ("collapse",),
        }),
        ("Статус", {
            "fields": ("order", "is_active"),
        }),
    )


@admin.register(Testimonial)
class TestimonialAdmin(ModelAdmin):
    list_display  = ("full_name", "position", "rating", "order", "is_active")
    list_editable = ("order", "is_active")
    fieldsets = (
        ("Персона", {
            "fields": ("full_name", "photo", "rating"),
        }),
        ("🇷🇺 Русский", {
            "fields": ("position", "content"),
        }),
        ("🇬🇧 English", {
            "fields": ("position_en", "content_en"),
            "classes": ("collapse",),
        }),
        ("Статус", {
            "fields": ("order", "is_active"),
        }),
    )


@admin.register(Partner)
class PartnerAdmin(ModelAdmin):
    list_display  = ("name", "website", "order", "is_active")
    list_editable = ("order", "is_active")
    fieldsets = (
        ("Партнёр", {
            "fields": ("name", "logo", "website"),
        }),
        ("Статус", {
            "fields": ("order", "is_active"),
        }),
    )


@admin.register(FAQItem)
class FAQItemAdmin(ModelAdmin):
    list_display  = ("question", "order", "is_active")
    list_editable = ("order", "is_active")
    fieldsets = (
        ("🇷🇺 Русский", {
            "fields": ("question", "answer"),
        }),
        ("🇬🇧 English", {
            "fields": ("question_en", "answer_en"),
            "classes": ("collapse",),
        }),
        ("Статус", {
            "fields": ("order", "is_active"),
        }),
    )
