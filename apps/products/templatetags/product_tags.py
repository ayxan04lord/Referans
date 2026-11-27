"""
product_tags.py — Template tags for the products app.

Usage:
    {% load product_tags %}
    {% product_url product %}          → language-correct URL string
    {% product_url product as url %}   → stores in variable
"""

from django import template
from django.utils.translation import get_language

register = template.Library()

# Must match config/urls.py prefixes
_PRODUCT_PREFIX = {
    "ru": "/produkty/",
    "en": "/products/",
}


@register.simple_tag
def product_url(product):
    """
    Return the language-appropriate detail URL for a product.

    RU → /produkty/<slug_ru>/
    EN → /products/<slug>/
    """
    lang = (get_language() or "ru")[:2]
    prefix = _PRODUCT_PREFIX.get(lang, "/produkty/")
    slug = product.get_slug_for_lang(lang)
    return f"{prefix}{slug}/"
