"""
Custom HTTP error handlers.

Django üçün 404, 500 və 403 handler-ları.
DEBUG=False olduqda bu funksiyalar işə düşür.
"""

from django.shortcuts import render


def handler404(request, exception=None):
    """404 — Səhifə tapılmadı."""
    return render(request, "404.html", status=404)


def handler500(request):
    """
    500 — Server xətası.
    Bu handler context processor-ları çağırmır (çünki server xətası vəziyyətindədir),
    ona görə 500.html standalone (base.html extend etməyən) templatedır.
    """
    return render(request, "500.html", status=500)


def handler403(request, exception=None):
    """403 — Giriş qadağandır."""
    return render(request, "403.html", status=403)
