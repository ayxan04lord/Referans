"""
SecurityHeadersMiddleware

Production-da hər response-a əlavə HTTP security header-ları yazır.
Bu header-lar kənardan müdaxiləni, XSS, clickjacking, MIME sniffing
və digər hücumları əhəmiyyətli dərəcədə çətinləşdirir.
"""

from django.conf import settings


class SecurityHeadersMiddleware:
    """
    Hər HTTP response-a aşağıdakı header-ları əlavə edir:

    - Content-Security-Policy  : yalnız etibarlı mənbələrə icazə verir
    - X-Content-Type-Options   : MIME sniffing-i bağlayır
    - Referrer-Policy          : referrer məlumatını məhdudlaşdırır
    - Permissions-Policy       : brauzer API-larına girişi bağlayır
    - X-Frame-Options          : clickjacking qarşısı (Django da edir, biz confirm edirik)
    - Cross-Origin-Opener-Policy
    - Cross-Origin-Resource-Policy
    """

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        response = self.get_response(request)
        self._apply_headers(response)
        return response

    def _apply_headers(self, response):
        # ── Content-Security-Policy ─────────────────────────────────────
        # CDN-lər (Bootstrap, FontAwesome, Google Fonts, Swiper) + özümüzün origin
        # 'unsafe-inline' stilləri Bootstrap və custom CSS üçün lazımdır.
        # script-src-də 'unsafe-inline' yoxdur — inline JS yazılmamalıdır.
        csp = (
            "default-src 'self'; "
            "script-src 'self' "
                "https://cdn.jsdelivr.net "
                "https://cdnjs.cloudflare.com "
                "https://www.googletagmanager.com "
                "https://www.google-analytics.com; "
            "style-src 'self' 'unsafe-inline' "
                "https://cdn.jsdelivr.net "
                "https://cdnjs.cloudflare.com "
                "https://fonts.googleapis.com; "
            "font-src 'self' "
                "https://fonts.gstatic.com "
                "https://cdnjs.cloudflare.com "
                "https://cdn.jsdelivr.net; "
            "img-src 'self' data: blob: "
                "https://www.google-analytics.com "
                "https://www.googletagmanager.com; "
            "connect-src 'self' "
                "https://www.google-analytics.com "
                "https://analytics.google.com; "
            "frame-src 'none'; "
            "object-src 'none'; "
            "base-uri 'self'; "
            "form-action 'self'; "
            "upgrade-insecure-requests;"
        )
        response["Content-Security-Policy"] = csp

        # ── Digər security header-lar ───────────────────────────────────
        response.setdefault("X-Content-Type-Options", "nosniff")
        response.setdefault("X-Frame-Options", "DENY")
        response.setdefault(
            "Referrer-Policy",
            "strict-origin-when-cross-origin",
        )
        response.setdefault(
            "Permissions-Policy",
            (
                "accelerometer=(), "
                "ambient-light-sensor=(), "
                "autoplay=(), "
                "battery=(), "
                "camera=(), "
                "cross-origin-isolated=(), "
                "display-capture=(), "
                "document-domain=(), "
                "encrypted-media=(), "
                "execution-while-not-rendered=(), "
                "execution-while-out-of-viewport=(), "
                "fullscreen=(self), "
                "geolocation=(), "
                "gyroscope=(), "
                "keyboard-map=(), "
                "magnetometer=(), "
                "microphone=(), "
                "midi=(), "
                "navigation-override=(), "
                "payment=(), "
                "picture-in-picture=(), "
                "publickey-credentials-get=(), "
                "screen-wake-lock=(), "
                "sync-xhr=(), "
                "usb=(), "
                "web-share=(), "
                "xr-spatial-tracking=()"
            ),
        )
        response.setdefault(
            "Cross-Origin-Opener-Policy", "same-origin"
        )
        response.setdefault(
            "Cross-Origin-Resource-Policy", "same-origin"
        )
        # Cache-Control — admin və API cavabları üçün deyil, statik fayllar üçün deyil
        # Sadəcə HTML page-lər üçün qoyuruq
        content_type = response.get("Content-Type", "")
        if "text/html" in content_type:
            response.setdefault(
                "Cache-Control",
                "no-store, no-cache, must-revalidate, max-age=0",
            )
