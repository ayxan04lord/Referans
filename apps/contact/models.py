from django.db import models
from django.utils.translation import gettext_lazy as _
from apps.core.models import TimeStampedModel, TranslatableMixin


class ContactInfo(TranslatableMixin, TimeStampedModel):
    """Контактная информация компании — singleton."""

    address    = models.TextField(_("Адрес (RU)"))
    address_en = models.TextField(_("Адрес (EN)"), blank=True)

    phone           = models.CharField(_("Основной телефон"), max_length=30)
    phone_secondary = models.CharField(_("Дополнительный телефон"), max_length=30, blank=True)
    email           = models.EmailField(_("E-mail"))

    working_hours    = models.CharField(_("Рабочие часы (RU)"), max_length=100, blank=True)
    working_hours_en = models.CharField(_("Рабочие часы (EN)"), max_length=100, blank=True)

    google_maps_embed = models.TextField(_("Google Maps embed код"), blank=True,
                                          help_text="Вставьте <iframe> код из Google Maps.")

    class Meta:
        verbose_name        = _("Контактная информация")
        verbose_name_plural = _("Контактная информация")

    def __str__(self):
        return self.email


class ContactMessage(TimeStampedModel):
    """Сообщения с контактной формы."""

    full_name = models.CharField(_("Имя Фамилия"), max_length=200)
    email     = models.EmailField(_("E-mail"))
    phone     = models.CharField(_("Телефон"), max_length=30, blank=True)
    subject   = models.CharField(_("Тема"), max_length=255)
    message   = models.TextField(_("Сообщение"))
    is_read   = models.BooleanField(_("Прочитано"), default=False)

    class Meta:
        verbose_name        = _("Сообщение")
        verbose_name_plural = _("Сообщения")
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.full_name} — {self.subject}"
