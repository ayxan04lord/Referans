"""
Development ayarları — yalnız lokal mühitdə istifadə edilir.
"""

from .base import *  # noqa

DEBUG = True

ALLOWED_HOSTS = ["*"]

# SQLite — development üçün kifayət edir
DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": BASE_DIR / "db.sqlite3",
    }
}

# Django Debug Toolbar (pip install django-debug-toolbar)
# INSTALLED_APPS += ["debug_toolbar"]
# MIDDLEWARE.insert(0, "debug_toolbar.middleware.DebugToolbarMiddleware")
# INTERNAL_IPS = ["127.0.0.1"]

# E-poçt konsola yazılır
EMAIL_BACKEND = "django.core.mail.backends.console.EmailBackend"
