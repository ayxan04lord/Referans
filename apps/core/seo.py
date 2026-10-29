"""
SEO abstract modeli — DRY prinsipi.
Bütün app model-ləri bu modeldən miras alaraq
meta title, description sahələrini avtomatik əldə edir.
"""

from django.db import models
from django.utils.translation import gettext_lazy as _


class SEOMixin(models.Model):
    """
    Hər səhifəyə SEO sahələri əlavə edir.
    Abstract olduğundan öz cədvəli yaradılmır —
    miras alan model-in cədvəlinə sütunlar əlavə olunur.
    """

    meta_title = models.CharField(
        _("Meta Title"),
        max_length=70,
        blank=True,
        help_text=_("Brauzer tabında və axtarış nəticəsində görünür. Maks 70 simvol."),
    )
    meta_description = models.TextField(
        _("Meta Description"),
        max_length=160,
        blank=True,
        help_text=_("Google snippet mətni. Maks 160 simvol."),
    )
    meta_keywords = models.CharField(
        _("Meta Keywords"),
        max_length=255,
        blank=True,
        help_text=_("Vergüllə ayrılmış açar sözlər."),
    )

    class Meta:
        abstract = True
