"""
Referans saytının XML Sitemap konfiqurasiyası.

Hər səhifə həm RU, həm EN URL-i ilə göstərilir.
Google üçün çoxdilli saytlarda iki ayrı URL entry lazımdır —
hreflang annotasiyası isə base.html-dəki template bloklarda həll olunub.
"""

from django.contrib.sitemaps import Sitemap
from django.urls import reverse

from apps.products.models import Product


# ─────────────────────────────────────────────────────────────
# Static page sitemaps — sabit URL-lər
# ─────────────────────────────────────────────────────────────

class StaticRUSitemap(Sitemap):
    """Bütün sabit RU səhifələri."""
    protocol   = "https"
    changefreq = "weekly"
    priority   = 0.8

    def items(self):
        return [
            ("home_ru",    "/"),
            ("about_ru",   "/o-nas/"),
            ("products_ru","/produkty/"),
            ("team_ru",    "/komanda/"),
            ("career_ru",  "/karera/"),
            ("contact_ru", "/kontakty/"),
        ]

    def location(self, item):
        return item[1]

    def priority(self, item):
        name = item[0]
        if name == "home_ru":
            return 1.0
        if name in ("about_ru", "products_ru"):
            return 0.9
        return 0.7


class StaticENSitemap(Sitemap):
    """Bütün sabit EN səhifələri."""
    protocol   = "https"
    changefreq = "weekly"

    def items(self):
        return [
            ("home_en",    "/"),
            ("about_en",   "/about-us/"),
            ("products_en","/products/"),
            ("team_en",    "/team/"),
            ("career_en",  "/career/"),
            ("contact_en", "/contact/"),
        ]

    def location(self, item):
        return item[1]

    def priority(self, item):
        name = item[0]
        if name == "home_en":
            return 1.0
        if name in ("about_en", "products_en"):
            return 0.9
        return 0.7


# ─────────────────────────────────────────────────────────────
# Product sitemaps — dinamik URL-lər
# ─────────────────────────────────────────────────────────────

class ProductRUSitemap(Sitemap):
    """Aktiv məhsulların RU URL-ləri (/produkty/<slug_ru>/)."""
    protocol   = "https"
    changefreq = "weekly"
    priority   = 0.8

    def items(self):
        return Product.objects.filter(is_active=True).only(
            "slug", "slug_ru", "updated_at"
        )

    def location(self, product):
        slug = product.slug_ru or product.slug
        return f"/produkty/{slug}/"

    def lastmod(self, product):
        return product.updated_at


class ProductENSitemap(Sitemap):
    """Aktiv məhsulların EN URL-ləri (/products/<slug>/)."""
    protocol   = "https"
    changefreq = "weekly"
    priority   = 0.8

    def items(self):
        return Product.objects.filter(is_active=True).only(
            "slug", "slug_ru", "updated_at"
        )

    def location(self, product):
        return f"/products/{product.slug}/"

    def lastmod(self, product):
        return product.updated_at


# ─────────────────────────────────────────────────────────────
# Export dict — urls.py-ə verilir
# ─────────────────────────────────────────────────────────────

sitemaps = {
    "static-ru":   StaticRUSitemap,
    "static-en":   StaticENSitemap,
    "products-ru": ProductRUSitemap,
    "products-en": ProductENSitemap,
}
