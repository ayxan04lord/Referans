from apps.contact.models import ContactInfo

# Language-correct URL prefixes — must match config/urls.py and i18n_extras._PAGE_URLS
_PREFIXES = {
    "ru": {
        "home":     "/",
        "about":    "/o-nas/",
        "products": "/produkty/",
        "team":     "/komanda/",
        "career":   "/karera/",
        "contact":  "/kontakty/",
    },
    "en": {
        "home":     "/",
        "about":    "/about-us/",
        "products": "/products/",
        "team":     "/team/",
        "career":   "/career/",
        "contact":  "/contact/",
    },
}


def _p(lang, key):
    """Return the URL prefix for a page key in the given language."""
    return _PREFIXES.get(lang, _PREFIXES["ru"]).get(key, "/")


def footer_contact(request):
    """Passes contact info to all templates (for footer)."""
    return {
        "footer_contact": ContactInfo.objects.first()
    }


def breadcrumbs(request):
    """
    Breadcrumbs for every page.
    Prefixes are language-aware using the same table as config/urls.py.
    """
    lang = getattr(request, "LANGUAGE_CODE", "ru")

    if lang == "en":
        home_label     = "Home"
        about_label    = "About Us"
        contact_label  = "Contact"
        products_label = "Products"
        team_label     = "Team"
        career_label   = "Career"
    else:
        home_label     = "Главная"
        about_label    = "О компании"
        contact_label  = "Контакты"
        products_label = "Продукты"
        team_label     = "Команда"
        career_label   = "Карьера"

    home = {"label": home_label, "url": "/"}

    slug = ""
    if hasattr(request, "resolver_match") and request.resolver_match:
        slug = request.resolver_match.kwargs.get("slug", "")

    return {
        "breadcrumbs_about":    [home, {"label": about_label}],
        "breadcrumbs_contact":  [home, {"label": contact_label}],
        "breadcrumbs_products": [home, {"label": products_label}],
        "breadcrumbs_team":     [home, {"label": team_label}],
        "breadcrumbs_career":   [home, {"label": career_label}],
        # Product detail breadcrumb — last item label is overridden by the view
        # with the translated product name; URL here is for the "Products" crumb.
        "breadcrumbs_product": [
            home,
            {"label": products_label, "url": _p(lang, "products")},
            {"label": slug},
        ],
        # Expose per-language URLs for templates that need them directly
        "url_about":    _p(lang, "about"),
        "url_products": _p(lang, "products"),
        "url_team":     _p(lang, "team"),
        "url_career":   _p(lang, "career"),
        "url_contact":  _p(lang, "contact"),
    }


def site_settings(request):
    """Site settings (logo, etc.)."""
    from .models import SiteSettings
    try:
        settings_obj = SiteSettings.load()
    except Exception:
        settings_obj = None
    return {"site_settings": settings_obj}
