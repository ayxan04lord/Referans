from django.http import HttpResponseRedirect
from django.conf import settings

SUPPORTED = {"ru", "en"}
COOKIE    = getattr(settings, "LANGUAGE_COOKIE_NAME", "django_language")

# ---------------------------------------------------------------------------
# URL translation table for static pages.
# Maps every known prefix → its RU and EN equivalents.
# Product detail slugs are handled separately by the products view which
# injects product_url_ru / product_url_en into the template context.
# ---------------------------------------------------------------------------
#  key              : (ru_prefix,     en_prefix)
_PAGE_PREFIXES = {
    # About
    "haqqimizda":    ("o-nas",        "about-us"),
    "o-nas":         ("o-nas",        "about-us"),
    "about-us":      ("o-nas",        "about-us"),
    # Products list  (detail slug handled separately)
    "mehsullar":     ("produkty",     "products"),
    "produkty":      ("produkty",     "products"),
    "products":      ("produkty",     "products"),
    # Team
    "ishciler":      ("komanda",      "team"),
    "komanda":       ("komanda",      "team"),
    "team":          ("komanda",      "team"),
    # Contact
    "elaqe":         ("kontakty",     "contact"),
    "kontakty":      ("kontakty",     "contact"),
    "contact":       ("kontakty",     "contact"),
}


def _translate_url(url: str, target_lang: str) -> str:
    """
    Translate a URL path to the target language prefix.

    Examples:
        _translate_url("/haqqimizda/", "en")  → "/about-us/"
        _translate_url("/o-nas/",      "en")  → "/about-us/"
        _translate_url("/about-us/",   "ru")  → "/o-nas/"
        _translate_url("/mehsullar/azithromycin-250mg-tablets/", "ru")
            → "/produkty/azithromycin-250mg-tablets/"
        _translate_url("/", "en")             → "/"  (home, unchanged)

    Product detail slug translation (RU ↔ EN) is handled by the
    product_url_ru / product_url_en context variables injected by
    ProductDetailView — the header switcher uses those directly.
    This function only translates the page prefix segment.
    """
    if not url or url == "/":
        return "/"

    # Strip leading slash, split on first segment
    parts = url.lstrip("/").split("/", 1)
    prefix = parts[0]
    rest = "/" + parts[1] if len(parts) > 1 and parts[1] else ""

    if prefix not in _PAGE_PREFIXES:
        return url  # unknown prefix — return unchanged

    ru_prefix, en_prefix = _PAGE_PREFIXES[prefix]
    new_prefix = en_prefix if target_lang == "en" else ru_prefix
    return f"/{new_prefix}{rest}"


def set_language(request):
    """
    Switch language via GET: /set-lang/?lang=en&next=/some/path/
    Writes the language cookie and redirects to the equivalent page
    in the target language.
    """
    lang = request.GET.get("lang", "ru")
    if lang not in SUPPORTED:
        lang = "ru"

    next_url = request.GET.get("next", request.META.get("HTTP_REFERER", "/"))
    if not next_url or not next_url.startswith("/"):
        next_url = "/"

    # Translate the URL prefix to the target language
    translated = _translate_url(next_url, lang)

    response = HttpResponseRedirect(translated)
    response.set_cookie(
        COOKIE,
        lang,
        max_age=365 * 24 * 60 * 60,
        path="/",
        httponly=False,
        samesite="Lax",
    )
    return response
