"""
product_tags.py — Template tags for the products app.

Usage:
    {% load product_tags %}
    {% product_url product %}          → returns the URL string for current language
    {% product_url product as url %}   → stores URL in variable
"""

from django import template
from django.utils.translation import get_language

register = template.Library()


@register.simple_tag
def product_url(product):
    """
    Return the language-appropriate detail URL for a product.

    RU → /mehsullar/<slug_ru>/
    EN → /mehsullar/<slug>/      (the EN slug)

    Falls back to the EN slug when slug_ru is not set.
    """
    lang = (get_language() or "ru")[:2]
    slug = product.get_slug_for_lang(lang)
    return f"/mehsullar/{slug}/"
