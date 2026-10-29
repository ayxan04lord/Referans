from django.db import models
from django.utils.translation import gettext_lazy as _
from apps.core.models import TimeStampedModel, PublishableModel, OrderableModel, TranslatableMixin


class Department(TranslatableMixin, TimeStampedModel, PublishableModel, OrderableModel):
    """Отдел / департамент."""

    name    = models.CharField(_("Название (RU)"), max_length=150)
    name_en = models.CharField(_("Название (EN)"), max_length=150, blank=True)

    class Meta:
        verbose_name        = _("Отдел")
        verbose_name_plural = _("Отделы")
        ordering = ["order"]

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
