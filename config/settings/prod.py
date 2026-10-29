"""
Production ayarları — server mühiti üçün.
"""

from .base import *  # noqa

DEBUG = False

ALLOWED_HOSTS = env.list("ALLOWED_HOSTS")  # noqa

# PostgreSQL
DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.postgresql",
        "NAME": env("DB_NAME"),       # noqa
        "USER": env("DB_USER"),       # noqa
        "PASSWORD": env("DB_PASSWORD"),  # noqa
        "HOST": env("DB_HOST", default="localhost"),  # noqa
        "PORT": env("DB_PORT", default="5432"),       # noqa
    }
}

# Güvenlik ayarları
SECURE_HSTS_SECONDS = 31536000
SECURE_HSTS_INCLUDE_SUBDOMAINS = True
SECURE_SSL_REDIRECT = True
SESSION_COOKIE_SECURE = True
CSRF_COOKIE_SECURE = True

# E-poçt — SMTP
EMAIL_BACKEND = "django.core.mail.backends.smtp.EmailBackend"
EMAIL_HOST = env("EMAIL_HOST")         # noqa
EMAIL_PORT = env.int("EMAIL_PORT", default=587)  # noqa
EMAIL_USE_TLS = True
EMAIL_HOST_USER = env("EMAIL_HOST_USER")      # noqa
EMAIL_HOST_PASSWORD = env("EMAIL_HOST_PASSWORD")  # noqa

# Statik fayllar (WhiteNoise və ya S3)
# STATICFILES_STORAGE = "whitenoise.storage.CompressedManifestStaticFilesStorage"
