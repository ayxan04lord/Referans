from django.db import models
from django.utils.text import slugify
from django.utils.translation import gettext_lazy as _
from apps.core.models import TimeStampedModel, PublishableModel, OrderableModel, TranslatableMixin


class Department(TranslatableMixin, TimeStampedModel, PublishableModel, OrderableModel):
    """
    Tibb bölməsi — Nevrologiya, Kardiologiya, Pediatriya və s.
    Həm komanda işçiləri, həm də məhsullar bu bölməyə aid edilir.
    """

    name    = models.CharField(_("Название (RU)"), max_length=150)
    name_en = models.CharField(_("Название (EN)"), max_length=150, blank=True)

    slug = models.SlugField(_("Slug"), unique=True, blank=True,
                            help_text="URL üçün avtomatik yaradılır")
    icon = models.CharField(_("Иконка (Font Awesome)"), max_length=100, blank=True,
                            help_text="Например: fa-solid fa-brain")

    description    = models.TextField(_("Описание (RU)"), blank=True)
    description_en = models.TextField(_("Описание (EN)"), blank=True)

    class Meta:
        verbose_name        = _("Отдел")
        verbose_name_plural = _("Отделы")
        ordering = ["order"]

    def save(self, *args, **kwargs):
        if not self.slug:
            base = self.name_en or self.name
            self.slug = slugify(base) or f"dept-{self.pk or 'new'}"
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name


class TeamMember(TranslatableMixin, TimeStampedModel, PublishableModel, OrderableModel):
    """Сотрудник."""

    department = models.ForeignKey(
        Department,
        on_delete=models.SET_NULL,
        null=True, blank=True,
        related_name="members",
        verbose_name=_("Отдел"),
    )
    full_name    = models.CharField(_("Имя Фамилия (RU)"), max_length=200)
    full_name_en = models.CharField(_("Full Name (EN)"), max_length=200, blank=True)

    position    = models.CharField(_("Должность (RU)"), max_length=200)
    position_en = models.CharField(_("Должность (EN)"), max_length=200, blank=True)

    photo = models.ImageField(_("Фото"), upload_to="team/", blank=True)

    bio    = models.TextField(_("Краткая биография (RU)"), blank=True)
    bio_en = models.TextField(_("Краткая биография (EN)"), blank=True)

    email    = models.EmailField(_("E-mail"), blank=True)
    phone    = models.CharField(_("Телефон"), max_length=30, blank=True)
    linkedin = models.URLField(_("LinkedIn"), blank=True)
    facebook = models.URLField(_("Facebook"), blank=True)

    class Meta:
        verbose_name        = _("Сотрудник")
        verbose_name_plural = _("Сотрудники")
        ordering = ["order"]

    def __str__(self):
        return f"{self.full_name} — {self.position}"


class GalleryPhoto(TranslatableMixin, TimeStampedModel, PublishableModel, OrderableModel):
    """Фотографии галереи компании на странице команды."""

    image = models.ImageField(_("Фото"), upload_to="team/gallery/")

    caption    = models.CharField(_("Подпись (RU)"), max_length=200, blank=True)
    caption_en = models.CharField(_("Подпись (EN)"), max_length=200, blank=True)

    class Meta:
        verbose_name        = _("Фото галереи")
        verbose_name_plural = _("Галерея")
        ordering = ["order"]

    def __str__(self):
        return self.caption or f"Photo #{self.pk}"
