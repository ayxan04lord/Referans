"""
Custom template tags for multilingual content.

Field naming convention:
  - Primary (RU): <field>        e.g. title
  - English:      <field>_en     e.g. title_en

Usage:
    {% load i18n_extras %}
    {% tf object "field" %}               {# renders inline #}
    {% tf object "field" as var %}        {# stores in variable #}
    {% current_lang as lang %}            {# 'ru' or 'en' #}
    {% page_url "about" %}                {# language-correct URL for page #}
    {% page_url "products" product.slug %} {# product detail URL #}
"""

from django import template
from django.utils.translation import get_language

register = template.Library()

# ---------------------------------------------------------------------------
# Static-page URL map: page_key → (ru_prefix, en_prefix)
# Matches the prefixes registered in config/urls.py
# ---------------------------------------------------------------------------
_PAGE_URLS = {
    "home":     ("/",          "/"),
    "about":    ("/o-nas/",    "/about-us/"),
    "products": ("/produkty/", "/products/"),
    "team":     ("/komanda/",  "/team/"),
    "career":   ("/karera/",   "/career/"),
    "contact":  ("/kontakty/", "/contact/"),
}


@register.simple_tag
def page_url(page_key, extra=""):
    """
    Return the language-correct URL for a named static page.

    Usage:
        {% page_url "about" %}          → /o-nas/  (RU)  or  /about-us/  (EN)
        {% page_url "products" %}       → /produkty/      or  /products/
        {% page_url "products" slug %}  → /produkty/<slug>/  (uses product_url tag instead for detail)

    Falls back to the RU URL for unknown keys.
    """
    lang = (get_language() or "ru")[:2]
    ru_url, en_url = _PAGE_URLS.get(page_key, ("/", "/"))
    base = en_url if lang == "en" else ru_url
    if extra:
        return f"{base}{extra}/"
    return base


@register.simple_tag(takes_context=True)
def tf(context, obj, field):
    """
    Return the translated value of a model field for the current language.

    Priority:
      ru → <field>           (primary, no suffix)
      en → <field>_en
    Fallback: if the translated value is empty, try the other language.
    Last resort: empty string.
    """
    if obj is None:
        return ""

    lang = (get_language() or "ru")[:2]

    if lang == "ru":
        value = getattr(obj, field, "") or ""
        if not value:
            value = getattr(obj, f"{field}_en", "") or ""
    else:  # "en" or any other
        value = getattr(obj, f"{field}_en", "") or ""
        if not value:
            value = getattr(obj, field, "") or ""

    return value


@register.simple_tag
def current_lang():
    """Return the active 2-letter language code ('ru' or 'en')."""
    lang = (get_language() or "ru")[:2]
    return lang if lang in ("ru", "en") else "ru"
