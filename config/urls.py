"""
Mərkəzi URL konfiqurasiyası — Referans Dərman Şirkəti.

Her sehife uc dil variantinda erisilebilder:
  AZ (original)  RU                 EN
  /              /                  /
  haqqimizda/    o-nas/             about-us/
  mehsullar/     produkty/          products/
  ishciler/      komanda/           team/
  elaqe/         kontakty/          contact/

Butun variantlar eyni view-a ve namespace-e baxir.
Dil kecidi set_language view-nda URL cevirisini aparir.
"""

from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.contrib.sitemaps.views import sitemap

from apps.core.views import set_language, RobotsView
from apps.core.sitemaps import sitemaps

# ── shared include() calls (created once, reused for each prefix) ──
# Django requires a fresh include() per path(), so we use string references.

urlpatterns = [
    path("admin/", admin.site.urls),

    # CKEditor
    path("ckeditor/", include("ckeditor_uploader.urls")),

    # Language switcher
    path("set-lang/", set_language, name="set_language"),

    # SEO — robots.txt & sitemap.xml
    path("robots.txt", RobotsView.as_view(), name="robots_txt"),
    path(
        "sitemap.xml",
        sitemap,
        {"sitemaps": sitemaps},
        name="django.contrib.sitemaps.views.sitemap",
    ),

    # ── Home (same URL for all languages) ──
    path("", include("apps.home.urls", namespace="home")),

    # ── About ──
    path("haqqimizda/", include("apps.about.urls",    namespace="about")),      # AZ original
    path("o-nas/",       include(("apps.about.urls",    "about"),    namespace="about_ru")),  # RU
    path("about-us/",    include(("apps.about.urls",    "about"),    namespace="about_en")),  # EN

    # ── Products ──
    path("mehsullar/",   include("apps.products.urls", namespace="products")),  # AZ original
    path("produkty/",    include(("apps.products.urls", "products"), namespace="products_ru")),  # RU
    path("products/",    include(("apps.products.urls", "products"), namespace="products_en")),  # EN

    # ── Team ──
    path("ishciler/",    include("apps.team.urls",     namespace="team")),      # AZ original
    path("komanda/",     include(("apps.team.urls",     "team"),     namespace="team_ru")),  # RU
    path("team/",        include(("apps.team.urls",     "team"),     namespace="team_en")),  # EN

    # ── Contact ──
    path("elaqe/",       include("apps.contact.urls",  namespace="contact")),  # AZ original
    path("kontakty/",    include(("apps.contact.urls",  "contact"),  namespace="contact_ru")),  # RU
    path("contact/",     include(("apps.contact.urls",  "contact"),  namespace="contact_en")),  # EN

    # ── Career ──
    path("karyera/",     include("apps.career.urls",   namespace="career")),       # AZ original
    path("karera/",      include(("apps.career.urls",  "career"),   namespace="career_ru")),   # RU
    path("career/",      include(("apps.career.urls",  "career"),   namespace="career_en")),   # EN
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)

# ── Custom error handlers ──
handler404 = "apps.core.error_views.handler404"
handler500 = "apps.core.error_views.handler500"
handler403 = "apps.core.error_views.handler403"
