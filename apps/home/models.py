from django.db import models
from django.utils.translation import gettext_lazy as _
from ckeditor.fields import RichTextField
from apps.core.models import TimeStampedModel, PublishableModel, OrderableModel, TranslatableMixin


class HeroSlide(TranslatableMixin, TimeStampedModel, PublishableModel, OrderableModel):
    """Hero slider — каждый слайд отдельная запись."""

    title    = models.CharField(_("Заголовок (RU)"), max_length=200)
    title_en = models.CharField(_("Заголовок (EN)"), max_length=200, blank=True)

    subtitle    = models.TextField(_("Подзаголовок (RU)"), blank=True)
    subtitle_en = models.TextField(_("Подзаголовок (EN)"), blank=True)

    description    = models.TextField(_("Описание (RU)"), blank=True)
    description_en = models.TextField(_("Описание (EN)"), blank=True)

    background_image = models.ImageField(_("Фоновое изображение"), upload_to="home/hero/")
    button_text  = models.CharField(_("Текст кнопки"), max_length=50, blank=True)
    button_url   = models.CharField(_("Ссылка кнопки"), max_length=200, blank=True)
    button2_text = models.CharField(_("Текст 2-й кнопки"), max_length=50, blank=True)
    button2_url  = models.CharField(_("Ссылка 2-й кнопки"), max_length=200, blank=True)

    class Meta:
        verbose_name        = _("Hero слайд")
        verbose_name_plural = _("Hero слайды")
        ordering = ["order"]

    def __str__(self):
        return self.title


class AboutSection(TranslatableMixin, TimeStampedModel):
    """Секция 'О нас' на главной странице (singleton)."""

    badge    = models.CharField(_("Badge (RU)"), max_length=80, blank=True)
    badge_en = models.CharField(_("Badge (EN)"), max_length=80, blank=True)

    title    = models.CharField(_("Заголовок (RU)"), max_length=200)
    title_en = models.CharField(_("Заголовок (EN)"), max_length=200, blank=True)

    body    = RichTextField(_("Текст (RU)"), config_name="default")
    body_en = RichTextField(_("Текст (EN)"), blank=True, config_name="default")

    image        = models.ImageField(_("Изображение"), upload_to="home/about/", blank=True)
    founded_year = models.PositiveIntegerField(_("Год основания"), null=True, blank=True)

    experience_label    = models.CharField(_("Подпись года (RU)"), max_length=80, blank=True)
    experience_label_en = models.CharField(_("Подпись года (EN)"), max_length=80, blank=True)

    button_text = models.CharField(_("Текст кнопки"), max_length=60, blank=True, default="Подробнее")
    button_url  = models.CharField(_("Ссылка кнопки"), max_length=200, blank=True, default="/haqqimizda/")

    class Meta:
        verbose_name        = _("Секция 'О нас'")
        verbose_name_plural = _("Секция 'О нас'")

    def __str__(self):
        return self.title


class WhyUsItem(TranslatableMixin, TimeStampedModel, PublishableModel, OrderableModel):
    """Карточки секции 'Почему мы?'."""

    icon = models.CharField(_("Font Awesome класс"), max_length=100,
                             help_text="Например: fa-solid fa-shield-halved")

    title    = models.CharField(_("Заголовок (RU)"), max_length=150)
    title_en = models.CharField(_("Заголовок (EN)"), max_length=150, blank=True)

    description    = RichTextField(_("Описание (RU)"), config_name="basic")
    description_en = RichTextField(_("Описание (EN)"), blank=True, config_name="basic")

    class Meta:
        verbose_name        = _("Преимущество")
        verbose_name_plural = _("Преимущества")
        ordering = ["order"]

    def __str__(self):
        return self.title


class Testimonial(TranslatableMixin, TimeStampedModel, PublishableModel, OrderableModel):
    """Отзывы клиентов."""

    full_name = models.CharField(_("Имя Фамилия"), max_length=200)

    position    = models.CharField(_("Должность (RU)"), max_length=200, blank=True)
    position_en = models.CharField(_("Должность (EN)"), max_length=200, blank=True)

    photo = models.ImageField(_("Фото"), upload_to="home/testimonials/", blank=True)

    content    = models.TextField(_("Текст отзыва (RU)"))
    content_en = models.TextField(_("Текст отзыва (EN)"), blank=True)

    rating = models.PositiveSmallIntegerField(
        _("Рейтинг (1-5)"), default=5,
        choices=[(i, i) for i in range(1, 6)]
    )

    class Meta:
        verbose_name        = _("Отзыв")
        verbose_name_plural = _("Отзывы")
        ordering = ["order"]

    def __str__(self):
        return f"{self.full_name} — {self.position}"


class Partner(TimeStampedModel, PublishableModel, OrderableModel):
    """Логотипы партнёров."""

    name    = models.CharField(_("Название партнёра"), max_length=200)
    logo    = models.ImageField(_("Логотип"), upload_to="home/partners/", blank=True)
    website = models.URLField(_("Сайт"), blank=True)

    class Meta:
        verbose_name        = _("Партнёр")
        verbose_name_plural = _("Партнёры")
        ordering = ["order"]

    def __str__(self):
        return self.name


class FAQItem(TranslatableMixin, TimeStampedModel, PublishableModel, OrderableModel):
    """Часто задаваемые вопросы."""

    question    = models.CharField(_("Вопрос (RU)"), max_length=300)
    question_en = models.CharField(_("Вопрос (EN)"), max_length=300, blank=True)

    answer    = RichTextField(_("Ответ (RU)"), config_name="basic")
    answer_en = RichTextField(_("Ответ (EN)"), blank=True, config_name="basic")

    class Meta:
        verbose_name        = _("FAQ")
        verbose_name_plural = _("FAQ")
        ordering = ["order"]

    def __str__(self):
        return self.question
