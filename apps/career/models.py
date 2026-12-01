from django.db import models
from django.utils.translation import gettext_lazy as _
from apps.core.models import TimeStampedModel, PublishableModel, OrderableModel, TranslatableMixin


class Vacancy(TranslatableMixin, TimeStampedModel, PublishableModel, OrderableModel):
    """Вакансия компании."""

    title    = models.CharField(_("Название вакансии (RU)"), max_length=200)
    title_en = models.CharField(_("Название вакансии (EN)"), max_length=200, blank=True)

    location    = models.CharField(_("Местоположение (RU)"), max_length=150, blank=True)
    location_en = models.CharField(_("Местоположение (EN)"), max_length=150, blank=True)

    employment_type    = models.CharField(_("Тип занятости (RU)"), max_length=100, blank=True,
                                          help_text="Например: Полная занятость, Частичная занятость")
    employment_type_en = models.CharField(_("Тип занятости (EN)"), max_length=100, blank=True,
                                          help_text="E.g.: Full-time, Part-time")

    description    = models.TextField(_("Описание (RU)"))
    description_en = models.TextField(_("Описание (EN)"), blank=True)

    requirements    = models.TextField(_("Требования (RU)"), blank=True)
    requirements_en = models.TextField(_("Требования (EN)"), blank=True)

    class Meta:
        verbose_name        = _("Вакансия")
        verbose_name_plural = _("Вакансии")
        ordering            = ["order"]

    def __str__(self):
        return self.title


class JobApplication(TimeStampedModel):
    """Заявка на вакансию."""

    vacancy = models.ForeignKey(
        Vacancy,
        on_delete=models.SET_NULL,
        null=True, blank=True,
        related_name="applications",
        verbose_name=_("Вакансия"),
    )

    first_name = models.CharField(_("Имя"), max_length=100)
    last_name  = models.CharField(_("Фамилия"), max_length=100)
    email      = models.EmailField(_("Электронная почта"))
    phone      = models.CharField(_("Номер телефона"), max_length=30)
    city       = models.CharField(_("Город проживания"), max_length=100, blank=True)
    education  = models.CharField(_("Образование"), max_length=200, blank=True)
    cover_letter = models.TextField(_("Сопроводительное письмо"), blank=True)
    cv_file    = models.FileField(_("Резюме (CV)"), upload_to="career/cv/")

    is_reviewed = models.BooleanField(_("Просмотрено"), default=False)

    class Meta:
        verbose_name        = _("Заявка")
        verbose_name_plural = _("Заявки на вакансии")
        ordering            = ["-created_at"]

    def __str__(self):
        return f"{self.first_name} {self.last_name} — {self.email}"
