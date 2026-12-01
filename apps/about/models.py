from django.db import models
from django.utils.translation import gettext_lazy as _
from ckeditor.fields import RichTextField
from apps.core.models import TimeStampedModel, PublishableModel, OrderableModel, TranslatableMixin
from apps.core.seo import SEOMixin


class AboutPage(TranslatableMixin, SEOMixin, TimeStampedModel):
    """Страница 'О нас' — singleton."""

    title    = models.CharField(_("Заголовок (RU)"), max_length=200)
    title_en = models.CharField(_("Заголовок (EN)"), max_length=200, blank=True)

    body    = RichTextField(_("Основной текст (RU)"), config_name="default")
    body_en = RichTextField(_("Основной текст (EN)"), blank=True, config_name="default")

    image        = models.ImageField(_("Изображение"), upload_to="about/", blank=True)
    founded_year = models.PositiveIntegerField(_("Год основания"), null=True, blank=True)

    mission    = RichTextField(_("Миссия (RU)"), blank=True, config_name="default")
    mission_en = RichTextField(_("Миссия (EN)"), blank=True, config_name="default")

    vision    = RichTextField(_("Видение (RU)"), blank=True, config_name="default")
    vision_en = RichTextField(_("Видение (EN)"), blank=True, config_name="default")

    class Meta:
        verbose_name        = _("Страница 'О нас'")
        verbose_name_plural = _("Страница 'О нас'")

    def __str__(self):
        return self.title


class Statistic(TranslatableMixin, TimeStampedModel, PublishableModel, OrderableModel):
    """Статистические карточки на странице 'О нас'."""

    label    = models.CharField(_("Подпись (RU)"), max_length=100)
    label_en = models.CharField(_("Подпись (EN)"), max_length=100, blank=True)

    value = models.CharField(_("Значение"), max_length=50,
                              help_text="Например: 20+, 500, 98%")
    icon  = models.CharField(_("CSS класс иконки"), max_length=100, blank=True)

    class Meta:
        verbose_name        = _("Статистика")
        verbose_name_plural = _("Статистика")
        ordering = ["order"]

    def __str__(self):
        return f"{self.label}: {self.value}"


class Certificate(TimeStampedModel, PublishableModel, OrderableModel):
    """Сертификаты и лицензии компании."""

    name        = models.CharField(_("Название сертификата"), max_length=200)
    image       = models.ImageField(_("Изображение"), upload_to="about/certificates/")
    issued_by   = models.CharField(_("Выдан"), max_length=200, blank=True)
    issued_date = models.DateField(_("Дата выдачи"), null=True, blank=True)

    class Meta:
        verbose_name        = _("Сертификат")
        verbose_name_plural = _("Сертификаты")
        ordering = ["order"]

    def __str__(self):
        return self.name
