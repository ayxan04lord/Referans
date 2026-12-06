"""
Production ayarları — server mühiti üçün.
"""

from .base import *  # noqa

DEBUG = False

ALLOWED_HOSTS = env.list("ALLOWED_HOSTS")  # noqa

# ══════════════════════════════════════════════════════════════
# DATABASE — PostgreSQL
# ══════════════════════════════════════════════════════════════

DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.postgresql",
        "NAME":     env("DB_NAME"),                       # noqa
        "USER":     env("DB_USER"),                       # noqa
        "PASSWORD": env("DB_PASSWORD"),                   # noqa
        "HOST":     env("DB_HOST", default="localhost"),  # noqa
        "PORT":     env("DB_PORT", default="5432"),       # noqa
        "CONN_MAX_AGE": 60,  # connection pooling
        "OPTIONS": {
            "connect_timeout": 10,
        },
    }
}

# ══════════════════════════════════════════════════════════════
# SECURITY HEADERS (Django built-in)
# ══════════════════════════════════════════════════════════════

# HTTPS məcburi yönləndirmə
SECURE_SSL_REDIRECT = True

# HSTS — 1 il, subdomain-lər daxil, preload siyahısına hazır
SECURE_HSTS_SECONDS            = 31536000   # 1 il
SECURE_HSTS_INCLUDE_SUBDOMAINS = True
SECURE_HSTS_PRELOAD            = True       # Chrome HSTS preload list üçün

# Cookie-lər yalnız HTTPS-dən göndərilsin
SESSION_COOKIE_SECURE   = True
CSRF_COOKIE_SECURE      = True

# Cookie-ləri JS-dən oxumaqdan qoru
SESSION_COOKIE_HTTPONLY = True
CSRF_COOKIE_HTTPONLY    = True

# SameSite — CSRF hücumlarını azaldır
SESSION_COOKIE_SAMESITE = "Lax"
CSRF_COOKIE_SAMESITE    = "Lax"

# Session ömrü — 2 həftə (browser bağlananda silinir deyil)
SESSION_COOKIE_AGE     = 60 * 60 * 24 * 14
SESSION_EXPIRE_AT_BROWSER_CLOSE = False

# Proxy arxasında (Nginx) real IP üçün
USE_X_FORWARDED_HOST  = True
SECURE_PROXY_SSL_HEADER = ("HTTP_X_FORWARDED_PROTO", "https")

# Content-Type sniffing qarşısı
SECURE_CONTENT_TYPE_NOSNIFF = True

# XSS filter (köhnə brauzerlər üçün)
SECURE_BROWSER_XSS_FILTER = True

# Admin URL-i gizlət — .env-dən oxu, default deyil
ADMIN_URL = env("ADMIN_URL", default="admin/")  # noqa

# ══════════════════════════════════════════════════════════════
# MIDDLEWARE — SecurityHeadersMiddleware əlavə et
# ══════════════════════════════════════════════════════════════

MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "whitenoise.middleware.WhiteNoiseMiddleware",          # static fayllar Nginx olmadan
    "django.contrib.sessions.middleware.SessionMiddleware",
    "apps.core.middleware.SimpleLanguageMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
    "apps.core.security_middleware.SecurityHeadersMiddleware",  # custom CSP/headers
]

# ══════════════════════════════════════════════════════════════
# STATIC FILES — WhiteNoise (Nginx olmayan hallarda)
# ══════════════════════════════════════════════════════════════

STORAGES = {
    "staticfiles": {
        "BACKEND": "whitenoise.storage.CompressedManifestStaticFilesStorage",
    },
    "default": {
        "BACKEND": "django.core.files.storage.FileSystemStorage",
    },
}

# ══════════════════════════════════════════════════════════════
# EMAIL — SMTP
# ══════════════════════════════════════════════════════════════

EMAIL_BACKEND       = "django.core.mail.backends.smtp.EmailBackend"
EMAIL_HOST          = env("EMAIL_HOST")                        # noqa
EMAIL_PORT          = env.int("EMAIL_PORT", default=587)       # noqa
EMAIL_USE_TLS       = True
EMAIL_HOST_USER     = env("EMAIL_HOST_USER")                   # noqa
EMAIL_HOST_PASSWORD = env("EMAIL_HOST_PASSWORD")               # noqa

# Server xətaları üçün admin-ə email
ADMINS = [
    ("Referans Admin", env("ADMIN_EMAIL", default="admin@referans.tj")),  # noqa
]
SERVER_EMAIL = env("DEFAULT_FROM_EMAIL", default="noreply@referans.tj")   # noqa

# ══════════════════════════════════════════════════════════════
# LOGGING — production log faylı
# ══════════════════════════════════════════════════════════════

LOGGING = {
    "version": 1,
    "disable_existing_loggers": False,
    "formatters": {
        "verbose": {
            "format": "{levelname} {asctime} {module} {process:d} {thread:d} {message}",
            "style": "{",
        },
    },
    "handlers": {
        "file": {
            "level": "ERROR",
            "class": "logging.FileHandler",
            "filename": BASE_DIR / "logs" / "django_errors.log",  # noqa
            "formatter": "verbose",
        },
        "mail_admins": {
            "level": "ERROR",
            "class": "django.utils.log.AdminEmailHandler",
        },
    },
    "loggers": {
        "django": {
            "handlers": ["file", "mail_admins"],
            "level": "ERROR",
            "propagate": True,
        },
    },
}

# ══════════════════════════════════════════════════════════════
# CACHE — production-da Redis tövsiyə olunur
# ══════════════════════════════════════════════════════════════

CACHES = {
    "default": {
        "BACKEND": "django.core.cache.backends.locmem.LocMemCache",
        "LOCATION": "referans-cache",
    }
}
# Redis varsa .env-dən REDIS_URL əlavə edin və aşağıdakı bloku aktivləşdirin:
# CACHES = {
#     "default": {
#         "BACKEND": "django.core.cache.backends.redis.RedisCache",
#         "LOCATION": env("REDIS_URL", default="redis://127.0.0.1:6379/1"),
#     }
# }
