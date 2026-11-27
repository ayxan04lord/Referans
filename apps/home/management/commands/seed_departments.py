"""
Management command: seed_departments
------------------------------------
1. ProductDepartment-ləri düzgün RU/EN adları ilə yeniləyir (və ya yaradır)
2. Mövcud məhsulları uyğun bölməyə aid edir

İstifadə:
    python manage.py seed_departments
"""

from django.core.management.base import BaseCommand
from apps.products.models import ProductDepartment, Product


DEPARTMENTS = [
    {"slug": "nevrologiya",        "name": "Неврология",         "name_en": "Neurology",           "icon": "fa-solid fa-brain",          "order": 1},
    {"slug": "kardiologiya",       "name": "Кардиология",        "name_en": "Cardiology",          "icon": "fa-solid fa-heart-pulse",    "order": 2},
    {"slug": "pediatriya",         "name": "Педиатрия",          "name_en": "Pediatrics",          "icon": "fa-solid fa-baby",           "order": 3},
    {"slug": "oftalmologiya",      "name": "Офтальмология",      "name_en": "Ophthalmology",       "icon": "fa-solid fa-eye",            "order": 4},
    {"slug": "ginekologiya",       "name": "Гинекология",        "name_en": "Gynecology",          "icon": "fa-solid fa-venus",          "order": 5},
    {"slug": "urologiya",          "name": "Урология",           "name_en": "Urology",             "icon": "fa-solid fa-droplet",        "order": 6},
    {"slug": "ortopediya",         "name": "Ортопедия",          "name_en": "Orthopedics",         "icon": "fa-solid fa-bone",           "order": 7},
    {"slug": "qastroenterologiya", "name": "Гастроэнтерология",  "name_en": "Gastroenterology",    "icon": "fa-solid fa-utensils",       "order": 8},
    {"slug": "dermatologiya",      "name": "Дерматология",       "name_en": "Dermatology",         "icon": "fa-solid fa-hand-dots",      "order": 9},
    {"slug": "endokrinologiya",    "name": "Эндокринология",     "name_en": "Endocrinology",       "icon": "fa-solid fa-syringe",        "order": 10},
    {"slug": "psixiatriya",        "name": "Психиатрия",         "name_en": "Psychiatry",          "icon": "fa-solid fa-head-side-virus","order": 11},
    {"slug": "infektologiya",      "name": "Инфектология",       "name_en": "Infectiology",        "icon": "fa-solid fa-virus",          "order": 12},
    {"slug": "hepatologiya",       "name": "Гепатология",        "name_en": "Hepatology",          "icon": "fa-solid fa-vials",          "order": 13},
    {"slug": "umumterapiya",       "name": "Общая терапия",      "name_en": "General Therapy",     "icon": "fa-solid fa-kit-medical",    "order": 14},
]

# Məhsul adına görə bölmə slug-u
PRODUCT_DEPT_MAP = {
    # Кардиология
    "Амлодипин 10 мг таблетки":        "kardiologiya",
    "Аторвастатин 20 мг таблетки":     "kardiologiya",
    "Бисопролол 5 мг таблетки":        "kardiologiya",
    "Варфарин 5 мг таблетки":          "kardiologiya",
    "Розувастатин 10 мг таблетки":     "kardiologiya",

    # Неврология / Психиатрия
    "Мелатонин 3 мг таблетки":         "nevrologiya",
    "Сертралин 50 мг таблетки":        "psixiatriya",
    "Флуоксетин 20 мг капсулы":        "psixiatriya",

    # Инфектология (антибиотики, противовирусные)
    "Азитромицин 250 мг таблетки":     "infektologiya",
    "Амоксициллин 500 мг капсулы":     "infektologiya",
    "Ципрофлоксацин 500 мг таблетки":  "infektologiya",
    "Ацикловир 200 мг таблетки":       "infektologiya",

    # Гинекология (противогрибковые)
    "Флуконазол 150 мг капсулы":       "ginekologiya",

    # Гастроэнтерология
    "Омепразол 20 мг капсулы":         "qastroenterologiya",
    "Пантопразол 40 мг таблетки":      "qastroenterologiya",
    "Эссенциале форте капсулы":        "hepatologiya",

    # Педиатрия
    "Амоксициллин 125 мг/5 мл суспензия": "pediatriya",
    "Парацетамол 120 мг/5 мл сироп":      "pediatriya",
    "Мультивитамины детский сироп":        "pediatriya",

    # Общая терапия / витамины
    "Витамин B-комплекс таблетки":     "umumterapiya",
    "Витамин D3 2000 МЕ":              "umumterapiya",
    "Магний B6 таблетки":              "umumterapiya",
}


class Command(BaseCommand):
    help = "Bölmə adlarını (RU/EN) yeniləyir və məhsulları bölmələrə aid edir"

    def handle(self, *args, **options):
        self.stdout.write(self.style.MIGRATE_HEADING("1. Bölmələr yenilənir..."))
        dept_objs = {}
        for d in DEPARTMENTS:
            obj, created = ProductDepartment.objects.update_or_create(
                slug=d["slug"],
                defaults={
                    "name":    d["name"],
                    "name_en": d["name_en"],
                    "icon":    d["icon"],
                    "order":   d["order"],
                    "is_active": True,
                },
            )
            dept_objs[d["slug"]] = obj
            verb = "Yaradıldı" if created else "Yeniləndi"
            self.stdout.write(f"  {verb}: {obj.name} / {obj.name_en}")

        self.stdout.write(self.style.MIGRATE_HEADING("\n2. Məhsullar bölmələrə aid edilir..."))
        assigned = 0
        skipped  = 0
        for product_name, dept_slug in PRODUCT_DEPT_MAP.items():
            try:
                product = Product.objects.get(name=product_name)
            except Product.DoesNotExist:
                self.stdout.write(self.style.WARNING(f"  TAPILMADI: {product_name}"))
                skipped += 1
                continue

            dept = dept_objs.get(dept_slug)
            if not dept:
                self.stdout.write(self.style.WARNING(f"  BÖLMƏ YOX: {dept_slug}"))
                skipped += 1
                continue

            product.department = dept
            product.save(update_fields=["department"])
            self.stdout.write(f"  ✓  {product.name}  →  {dept.name}")
            assigned += 1

        self.stdout.write(self.style.SUCCESS(
            f"\nTamamlandı: {assigned} məhsul bölməyə aid edildi, {skipped} buraxıldı."
        ))
