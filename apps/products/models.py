from django.db import models
from django.utils.translation import gettext_lazy as _
from django.utils.text import slugify
from ckeditor.fields import RichTextField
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
    return text.translate(_CYR_TO_LAT)


class ProductDepartment(TranslatableMixin, TimeStampedModel, PublishableModel, OrderableModel):
    """
    Tibb bölməsi — dərmanlar üçün.
    Nevrologiya, Kardiologiya, Pediatriya, Oftalmologiya...
    Admin paneldən idarə olunur.
    """

    name    = models.CharField(_("Название (RU)"), max_length=150)
    name_en = models.CharField(_("Название (EN)"), max_length=150, blank=True)

    slug = models.SlugField(_("Slug"), unique=True, blank=True)
    icon = models.CharField(
        _("Иконка (Font Awesome)"), max_length=100, blank=True,
        help_text="Например: fa-solid fa-brain"
    )

    description    = models.TextField(_("Описание (RU)"), blank=True)
    description_en = models.TextField(_("Описание (EN)"), blank=True)

    class Meta:
        verbose_name        = _("Отдел (продукты)")
        verbose_name_plural = _("Отделы (продукты)")
        ordering            = ["order"]

    def save(self, *args, **kwargs):
        if not self.slug:
            base = self.name_en or self.name
            self.slug = slugify(base) or f"pdept-{self.pk or 'new'}"
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name


class Category(TranslatableMixin, TimeStampedModel, PublishableModel, OrderableModel):
    """
    Kategori — dərmanın növü/forması üzrə ikinci səviyyəli bölgü.
    parent = None  → kök kateqoriya
    parent = <obj> → alt kateqoriya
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

    department = models.ForeignKey(
        ProductDepartment,
        on_delete=models.SET_NULL,
        null=True, blank=True,
        related_name="products",
        verbose_name=_("Отдел"),
    )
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
                               help_text=_("Авто-генерируется из русского названия."))
    image = models.ImageField(_("Изображение"), upload_to="products/", blank=True)

    short_description    = RichTextField(_("Краткое описание (RU)"), blank=True, config_name="basic")
    short_description_en = RichTextField(_("Краткое описание (EN)"), blank=True, config_name="basic")

    description    = RichTextField(_("Полное описание (RU)"), blank=True, config_name="default")
    description_en = RichTextField(_("Полное описание (EN)"), blank=True, config_name="default")

    active_ingredient     = models.CharField(_("Действующее вещество (RU)"), max_length=255, blank=True)
    active_ingredient_en  = models.CharField(_("Active Ingredient (EN)"), max_length=255, blank=True)
    dosage_form           = models.CharField(_("Лекарственная форма (RU)"), max_length=100, blank=True,
                                              help_text="Например: Таблетки, Капсулы, Раствор")
    dosage_form_en        = models.CharField(_("Dosage Form (EN)"), max_length=100, blank=True,
                                              help_text="E.g.: Tablets, Capsules, Solution")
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
            ru_translit = _transliterate_ru(self.name or self.name_en or "")
            self.slug_ru = slugify(ru_translit) or self.slug
        super().save(*args, **kwargs)

    def get_slug_for_lang(self, lang):
        if lang == "ru" and self.slug_ru:
            return self.slug_ru
        return self.slug

    def __str__(self):
        return self.name
