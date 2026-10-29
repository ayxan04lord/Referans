"""
SimpleLanguageMiddleware

Activates the site language based purely on the user's explicit choice,
stored as a cookie (set by Django's built-in set_language view).

Priority:
  1. Cookie  'django_language'
  2. Session key  '_language'
  3. settings.LANGUAGE_CODE  (default: 'ru')

Browser Accept-Language is intentionally ignored so the switcher always wins.
"""

from django.conf import settings
from django.utils import translation

SUPPORTED = {"ru", "en"}
DEFAULT   = "ru"
COOKIE    = getattr(settings, "LANGUAGE_COOKIE_NAME", "django_language")


class SimpleLanguageMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        # 1. Cookie
        lang = request.COOKIES.get(COOKIE, "")

        # 2. Session
        if lang not in SUPPORTED:
            lang = request.session.get("_language", "")

        # 3. Default
        if lang not in SUPPORTED:
            lang = DEFAULT

        translation.activate(lang)
        request.LANGUAGE_CODE = lang

        response = self.get_response(request)

        # Persist cookie so it survives browser restarts
        if request.COOKIES.get(COOKIE) != lang:
            response.set_cookie(
                COOKIE,
                lang,
                max_age=365 * 24 * 60 * 60,
                path="/",
                httponly=False,
                samesite="Lax",
            )

        return response
