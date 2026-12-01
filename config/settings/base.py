"""
Base settings — bütün mühitlər üçün ortaq konfiqurasiya.
"""

from pathlib import Path
from django.utils.translation import gettext_lazy as _
from django.templatetags.static import static

try:
    import environ
    env = environ.Env()
    environ.Env.read_env()
except ImportError:
    from decouple import config as env

BASE_DIR = Path(__file__).resolve().parent.parent.parent

SECRET_KEY = env("SECRET_KEY")
ALLOWED_HOSTS = []

DJANGO_APPS = [
    "unfold",  # Unfold должен быть перед django.contrib.admin
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    "django.contrib.sitemaps",
]

THIRD_PARTY_APPS = [
    "ckeditor",
    "ckeditor_uploader",
]

LOCAL_APPS = [
    "apps.core",
    "apps.home",
    "apps.about",
    "apps.products",
    "apps.team",
    "apps.career",
    "apps.contact",
]

INSTALLED_APPS = DJANGO_APPS + THIRD_PARTY_APPS + LOCAL_APPS

MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "apps.core.middleware.SimpleLanguageMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]

ROOT_URLCONF = "config.urls"

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [BASE_DIR / "templates"],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.debug",
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
                "django.template.context_processors.media",
                "apps.core.context_processors.footer_contact",
                "apps.core.context_processors.breadcrumbs",
                "apps.core.context_processors.site_settings",
            ],
        },
    },
]

WSGI_APPLICATION = "config.wsgi.application"

AUTH_PASSWORD_VALIDATORS = [
    {"NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator"},
    {"NAME": "django.contrib.auth.password_validation.MinimumLengthValidator"},
    {"NAME": "django.contrib.auth.password_validation.CommonPasswordValidator"},
    {"NAME": "django.contrib.auth.password_validation.NumericPasswordValidator"},
]

LANGUAGE_CODE = "ru"
TIME_ZONE = "Asia/Baku"
USE_I18N = True
USE_L10N = True
USE_TZ = True

LANGUAGES = [
    ("ru", _("Русский")),
    ("en", _("English")),
]

LOCALE_PATHS = [BASE_DIR / "locale"]

STATIC_URL = "/static/"
STATICFILES_DIRS = [BASE_DIR / "static"]
STATIC_ROOT = BASE_DIR / "staticfiles"

MEDIA_URL = "/media/"
MEDIA_ROOT = BASE_DIR / "media"

DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"

EMAIL_BACKEND = "django.core.mail.backends.console.EmailBackend"
DEFAULT_FROM_EMAIL = env("DEFAULT_FROM_EMAIL", default="noreply@referans.az")

# ══════════════════════════════════════════════════════════════
# CKEDITOR
# ══════════════════════════════════════════════════════════════

CKEDITOR_UPLOAD_PATH = "uploads/ckeditor/"
CKEDITOR_IMAGE_BACKEND = "pillow"

CKEDITOR_CONFIGS = {
    "default": {
        "toolbar": "Custom",
        "toolbar_Custom": [
            ["Bold", "Italic", "Underline", "Strike"],
            ["NumberedList", "BulletedList", "-", "Outdent", "Indent"],
            ["JustifyLeft", "JustifyCenter", "JustifyRight"],
            ["Link", "Unlink"],
            ["Image", "Table", "HorizontalRule"],
            ["Styles", "Format", "Font", "FontSize"],
            ["TextColor", "BGColor"],
            ["Maximize", "-", "Source"],
        ],
        "height": 300,
        "width": "100%",
        "removePlugins": "stylesheetparser",
        "allowedContent": True,
        "extraPlugins": "justify,colorbutton,font",
    },
    "basic": {
        "toolbar": "Basic",
        "toolbar_Basic": [
            ["Bold", "Italic", "Underline"],
            ["NumberedList", "BulletedList"],
            ["Link", "Unlink"],
            ["Maximize"],
        ],
        "height": 200,
        "width": "100%",
    },
}

# ══════════════════════════════════════════════════════════════
# UNFOLD ADMIN CONFIGURATION
# ══════════════════════════════════════════════════════════════

UNFOLD = {
    "SITE_TITLE": "Ravshan Pharma Admin",
    "SITE_HEADER": "Ravshan Pharma",
    "SITE_URL": "/",
    "SITE_ICON": {
        "light": lambda request: static("assets/images/logo.svg"),
        "dark": lambda request: static("assets/images/logo-white.svg"),
    },
    "SITE_LOGO": {
        "light": lambda request: static("assets/images/logo.svg"),
        "dark": lambda request: static("assets/images/logo-white.svg"),
    },
    "SITE_SYMBOL": "medical_services",  # Google Material Icon
    "SHOW_HISTORY": True,
    "SHOW_VIEW_ON_SITE": True,
    "ENVIRONMENT": "config.settings.base.environment_callback",
    "DASHBOARD_CALLBACK": "config.settings.base.dashboard_callback",
    "COLORS": {
        "primary": {
            "50": "224 242 254",
            "100": "186 230 253",
            "200": "125 211 252",
            "300": "56 189 248",
            "400": "14 165 233",
            "500": "26 111 196",  # Main primary color
            "600": "20 92 157",
            "700": "15 72 123",
            "800": "12 57 97",
            "900": "8 38 65",
            "950": "4 19 33",
        },
    },
    "STYLES": [
        lambda request: static("assets/css/unfold-custom.css"),
    ],
    "SCRIPTS": [],
    "TABS": [
        {
            "models": [
                "home.heroslide",
                "home.aboutsection",
                "home.whyusitem",
                "home.testimonial",
                "home.partner",
                "home.faqitem",
            ],
            "items": [
                {
                    "title": _("Главная страница"),
                    "icon": "home",
                    "link": lambda request: "/",
                },
                {
                    "title": _("Настройки"),
                    "icon": "settings",
                    "link": "/admin/core/sitesettings/",
                },
            ],
        },
    ],
}


def environment_callback(request):
    """Callback для отображения окружения"""
    return ["Development", "info"]


def dashboard_callback(request, context):
    """Callback для дашборда"""
    context.update({
        "navigation": [
            {
                "title": _("Главная страница"),
                "link": "/",
                "icon": "home",
            },
            {
                "title": _("Продукты"),
                "link": "/products/",
                "icon": "inventory_2",
            },
            {
                "title": _("Komanda"),
                "link": "/isciler/",
                "icon": "group",
            },
        ],
    })
    return context
