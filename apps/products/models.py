from django.db import models
from django.utils.translation import gettext_lazy as _
from django.utils.text import slugify
from apps.core.models import TimeStampedModel, PublishableModel, OrderableModel, TranslatableMixin
from apps.core.seo import SEOMixin


# Cyrillic → Latin transliteration table for slug generation
_CYR_TO_LAT = str.maketrans({
    'а':'a','б':'b','в':'v','г':'g','д':'d','е':'e','ё':'yo','ж':'zh',
    'з':'z','и':'i','й':'y','к':'k','л':'l','м':'m','н':'n','о':'o',
    'п':'p','р':'r','с':'s','т':'t','у':'u','ф':'f','х':'kh','ц':'ts',
    'ч':'ch','ш':'sh','щ':'sch','ъ':'','ы':'y','ь':'','э':'e','ю':'yu',
    'я':'ya',
    'А':'A','Б':'B','В':'V','Г':'G','Д':'D','Е':'E','Ё':'Yo','Ж':'Zh',
    'З':'Z','И':'I','Й':'Y','К':'K','Л':'L','М':'M','Н':'N','О':'O',
    'П':'P','Р':'R','С':'S','Т':'T','У':'U','Ф':'F','Х':'Kh','Ц':'Ts',
    'Ч':'Ch','Ш':'Sh','Щ':'Sch','Ъ':'','Ы':'Y','Ь':'','Э':'E','Ю':'Yu',
    'Я':'Ya',
})


def _transliterate_ru(text: str) -> str:
    """Transliterate a Russian string to Latin characters suitable for a slug."""
    return text.translate(_CYR_TO_LAT)


class Category(TranslatableMixin, TimeStampedModel, PublishableModel, OrderableModel):
    """
    Категория продукта.
    parent = None  → корневая категория
    parent = <obj> → подкатегория
    """

    parent = models.ForeignKey(
        "self",
        on_delete=models.SET_NULL,
        null=True, blank=True,
        related_name="children",
        verbose_name=_("Родительская категория"),
    )
    name    = models.CharField(_("Название (RU)"), max_length=150)
    name_en = models.CharField(_("Название (EN)"), max_length=150, blank=True)

    slug = models.SlugField(_("Slug"), unique=True, blank=True)
    icon = models.CharField(_("Иконка (Font Awesome класс)"), max_length=100, blank=True,
                             help_text="Например: fa-solid fa-heart-pulse")

    description    = models.TextField(_("Описание (RU)"), blank=True)
    description_en = models.TextField(_("Описание (EN)"), blank=True)

    class Meta:
        verbose_name        = _("Категория")
        verbose_name_plural = _("Категории")
        ordering            = ["order"]

    def save(self, *args, **kwargs):
        if not self.slug:
            from django.utils.text import slugify
            base = self.name_en or self.name
            self.slug = slugify(base) or f"category-{self.pk or 'new'}"
        super().save(*args, **kwargs)

    @property
    def is_root(self):
        return self.parent_id is None

    def __str__(self):
        if self.parent:
            return f"{self.parent.name} → {self.name}"
        return self.name


class Product(TranslatableMixin, SEOMixin, TimeStampedModel, PublishableModel):
    """Продукт / препарат."""

    category = models.ForeignKey(
        Category,
        on_delete=models.SET_NULL,
        null=True, blank=True,
        related_name="products",
        verbose_name=_("Категория"),
    )
    name    = models.CharField(_("Название (RU)"), max_length=200)
    name_en = models.CharField(_("Название (EN)"), max_length=200, blank=True)

    slug    = models.SlugField(_("Slug (EN)"), unique=True, blank=True)
    slug_ru = models.SlugField(_("Slug (RU)"), unique=True, blank=True,
                               help_text=_("Авто-генерируется из русского названия. Используется в URL при активном языке RU."))
    image = models.ImageField(_("Изображение"), upload_to="products/", blank=True)

    short_description    = models.TextField(_("Краткое описание (RU)"), blank=True)
    short_description_en = models.TextField(_("Краткое описание (EN)"), blank=True)

    description    = models.TextField(_("Полное описание (RU)"), blank=True)
    description_en = models.TextField(_("Полное описание (EN)"), blank=True)

    active_ingredient     = models.CharField(_("Действующее вещество"), max_length=255, blank=True)
    dosage_form           = models.CharField(_("Лекарственная форма"), max_length=100, blank=True,
                                              help_text="Например: Таблетки, Капсулы, Раствор")
    prescription_required = models.BooleanField(_("Требуется рецепт"), default=False)
    manufacturer          = models.CharField(_("Производитель"), max_length=200, blank=True)
    registration_number   = models.CharField(_("Регистрационный номер"), max_length=100, blank=True)

    class Meta:
        verbose_name        = _("Продукт")
        verbose_name_plural = _("Продукты")
        ordering            = ["name"]

    def save(self, *args, **kwargs):
        if not self.slug:
            base = self.name_en or self.name
            self.slug = slugify(base) or f"product-{self.pk or 'new'}"
        if not self.slug_ru:
            from django.utils.text import slugify as _slugify
            import unicodedata, re
            # Transliterate Cyrillic → Latin for slug_ru
            ru_translit = _transliterate_ru(self.name or self.name_en or "")
            self.slug_ru = _slugify(ru_translit) or self.slug
        super().save(*args, **kwargs)

    def get_slug_for_lang(self, lang):
        """Return the appropriate slug for the given language code."""
        if lang == "ru" and self.slug_ru:
            return self.slug_ru
        return self.slug

    def __str__(self):
        return self.name
