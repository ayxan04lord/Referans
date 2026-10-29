#!/usr/bin/env python
"""Django-nın standart manage.py faylı."""

import os
import sys


def main():
    # Default olaraq dev ayarları istifadə olunur.
    # Production-da DJANGO_SETTINGS_MODULE=config.settings.prod təyin edin.
    os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings.dev")

    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError(
            "Django tapılmadı. Virtual mühitin aktiv olduğunu "
            "və requirements quraşdırıldığını yoxlayın."
        ) from exc

    execute_from_command_line(sys.argv)


if __name__ == "__main__":
    main()
