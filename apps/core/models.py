"""
Core abstract modellər — bütün app-larda ortaq sahələr.
Heç bir concrete (cədvəl yaradan) model buraya yazılmır.
"""

from django.db import models
from django.utils.translation import gettext_lazy as _


class TranslatableMixin:
    """
    Миксин для моделей с переводимыми полями.
    Соглашение: переводимые поля хранятся как <field>_ru и <field>_en.
    Метод t(field) возвращает нужную языковую версию в зависимости от
    текущего активного языка Django (get_language()).
    """

    def t(self, field: str, lang: str = None) -> str:
        """
        Вернуть перевод поля для указанного языка.
        Если перевод пустой — fallback на другой язык.
        """
        from django.utils.translation import get_language
        if lang is None:
            lang = (get_language() or "ru")[:2]

        primary = getattr(self, f"{field}_{lang}", None)
        if primary:
            return primary

        # fallback: перебираем доступные языки
        for fallback in ("ru", "en"):
            if fallback == lang:
                continue
            val = getattr(self, f"{field}_{fallback}", None)
            if val:
                return val

        # последний fallback — оригинальное поле (если есть)
        return getattr(self, field, "")


class TimeStampedModel(models.Model):
    """Yaradılma və yenilənmə tarixini avtomatik saxlayır."""

    created_at = models.DateTimeField(_("Yaradılma tarixi"), auto_now_add=True)
    updated_at = models.DateTimeField(_("Yenilənmə tarixi"), auto_now=True)

    class Meta:
        abstract = True


class PublishableModel(models.Model):
    """Yayımlanma statusunu idarə edir."""

    is_active = models.BooleanField(_("Aktiv"), default=True)

    class Meta:
        abstract = True


class OrderableModel(models.Model):
    """Admindən sürükle-bırak sıralama üçün order sahəsi."""

    order = models.PositiveIntegerField(_("Sıra"), default=0)

    class Meta:
        abstract = True
        ordering = ["order"]


class SiteSettings(models.Model):
    """
    Singleton model для настроек сайта (лого, контакты и т.д.)
    Должна быть только одна запись в базе данных
    """
    
    # Лого
    logo = models.ImageField(
        _("Лого (светлая тема)"),
        upload_to="site/",
        blank=True,
        help_text=_("Рекомендуемый размер: 180x50px. Формат: SVG, PNG")
    )
    logo_dark = models.ImageField(
        _("Лого (темная тема)"),
        upload_to="site/",
        blank=True,
        help_text=_("Лого для темной темы и футера. Рекомендуемый размер: 180x50px")
    )
    
    # Favicon
    favicon = models.ImageField(
        _("Favicon"),
        upload_to="site/",
        blank=True,
        help_text=_("Иконка сайта. Рекомендуемый размер: 32x32px или 64x64px")
    )
    
    # Информация о компании
    site_name = models.CharField(
        _("Название сайта"),
        max_length=200,
        default="Referans"
    )
    site_description = models.TextField(
        _("Описание сайта (RU)"),
        blank=True,
        help_text=_("Короткое описание для SEO и footer (русский)")
    )
    site_description_en = models.TextField(
        _("Описание сайта (EN)"),
        blank=True,
        help_text=_("Short description for SEO and footer (English)")
    )
    
    # Контакты (дублирование с Contact для быстрого доступа)
    phone = models.CharField(_("Телефон"), max_length=30, blank=True)
    email = models.EmailField(_("Email"), blank=True)
    address = models.TextField(_("Адрес"), blank=True)
    
    # Социальные сети
    facebook_url = models.URLField(_("Facebook"), blank=True)
    instagram_url = models.URLField(_("Instagram"), blank=True)
    linkedin_url = models.URLField(_("LinkedIn"), blank=True)
    youtube_url = models.URLField(_("YouTube"), blank=True)
    
    # SEO / Open Graph
    og_image = models.ImageField(
        _("OG Image (Open Graph)"),
        upload_to="site/",
        blank=True,
        help_text=_("Social media paylaşım şəkli. Tövsiyə: 1200×630px. PNG/JPG.")
    )
    meta_keywords = models.TextField(
        _("META Keywords"),
        blank=True,
        help_text=_("Ключевые слова через запятую")
    )
    google_analytics = models.CharField(
        _("Google Analytics ID"),
        max_length=50,
        blank=True,
        help_text=_("Например: G-XXXXXXXXXX")
    )
    
    # Timestamps
    created_at = models.DateTimeField(_("Создано"), auto_now_add=True)
    updated_at = models.DateTimeField(_("Обновлено"), auto_now=True)
    
    class Meta:
        verbose_name = _("Настройки сайта")
        verbose_name_plural = _("Настройки сайта")
    
    def __str__(self):
        return self.site_name
    
    def save(self, *args, **kwargs):
        """Гарантируем, что существует только одна запись"""
        self.pk = 1
        super().save(*args, **kwargs)
    
    def delete(self, *args, **kwargs):
        """Запрещаем удаление настроек"""
        pass
    
    @classmethod
    def load(cls):
        """Получить настройки сайта (или создать если не существует)"""
        obj, created = cls.objects.get_or_create(pk=1)
        return obj
