"""
Management command: seed_translations
--------------------------------------
Boş olan EN sahələrini doldurur:
  - Product.active_ingredient_en
  - Product.dosage_form_en
  - ProductDepartment.description (RU)
  - ProductDepartment.description_en

İstifadə:
    python manage.py seed_translations
"""

from django.core.management.base import BaseCommand
from apps.products.models import Product, ProductDepartment


# ── Dosage form tərcümələri ──────────────────────────────────────
DOSAGE_FORM_EN = {
    "Таблетки":   "Tablets",
    "Капсулы":    "Capsules",
    "Суспензия":  "Suspension",
    "Сироп":      "Syrup",
    "Раствор":    "Solution",
    "Мазь":       "Ointment",
    "Гель":       "Gel",
    "Крем":       "Cream",
    "Порошок":    "Powder",
    "Ампулы":     "Ampoules",
    "Спрей":      "Spray",
    "Капли":      "Drops",
    "Пластырь":   "Patch",
    "Свечи":      "Suppositories",
    "Инъекция":   "Injection",
}

# ── Active ingredient tərcümələri ───────────────────────────────
ACTIVE_INGREDIENT_EN = {
    "Азитромицина дигидрат":        "Azithromycin dihydrate",
    "Амлодипина безилат":           "Amlodipine besilate",
    "Амоксициллина тригидрат":      "Amoxicillin trihydrate",
    "Аторвастатин кальций":         "Atorvastatin calcium",
    "Ацикловир":                    "Acyclovir",
    "Бисопролола фумарат":          "Bisoprolol fumarate",
    "Варфарин натрий":              "Warfarin sodium",
    "Комплекс витаминов группы B":  "B-vitamin complex",
    "Холекальциферол":              "Cholecalciferol",
    "Магния лактат":                "Magnesium lactate",
    "Мелатонин":                    "Melatonin",
    "Мультивитаминный комплекс":    "Multivitamin complex",
    "Омепразол":                    "Omeprazole",
    "Пантопразол натрий":           "Pantoprazole sodium",
    "Парацетамол":                  "Paracetamol",
    "Розувастатин кальций":         "Rosuvastatin calcium",
    "Сертралина гидрохлорид":       "Sertraline hydrochloride",
    "Флуконазол":                   "Fluconazole",
    "Флуоксетина гидрохлорид":      "Fluoxetine hydrochloride",
    "Ципрофлоксацина гидрохлорид":  "Ciprofloxacin hydrochloride",
    "Фосфолипиды":                  "Phospholipids (Essential)",
}

# ── Bölmə təsvirləri ────────────────────────────────────────────
DEPT_DESCRIPTIONS = {
    "nevrologiya": {
        "description":    "Препараты для лечения заболеваний нервной системы: головные боли, бессонница, неврозы.",
        "description_en": "Medicines for nervous system disorders: headaches, insomnia, neuroses.",
    },
    "kardiologiya": {
        "description":    "Препараты для сердца и сосудов: гипертония, аритмия, сердечная недостаточность.",
        "description_en": "Cardiovascular medicines: hypertension, arrhythmia, heart failure.",
    },
    "pediatriya": {
        "description":    "Лекарственные средства, разработанные специально для детей.",
        "description_en": "Medicines specifically formulated for children.",
    },
    "oftalmologiya": {
        "description":    "Препараты для лечения глаз: капли, мази, средства для коррекции зрения.",
        "description_en": "Eye care medicines: drops, ointments, vision correction aids.",
    },
    "ginekologiya": {
        "description":    "Препараты для женского здоровья: противогрибковые, гормональные, антисептики.",
        "description_en": "Women's health medicines: antifungals, hormonal treatments, antiseptics.",
    },
    "urologiya": {
        "description":    "Препараты для мочеполовой системы и мужского здоровья.",
        "description_en": "Medicines for the urogenital system and men's health.",
    },
    "ortopediya": {
        "description":    "Препараты для суставов, костей и мышц: НПВП, хондропротекторы.",
        "description_en": "Medicines for joints, bones and muscles: NSAIDs, chondroprotectors.",
    },
    "qastroenterologiya": {
        "description":    "Препараты для желудочно-кишечного тракта: антациды, ИПП, пробиотики.",
        "description_en": "Gastrointestinal medicines: antacids, PPIs, probiotics.",
    },
    "dermatologiya": {
        "description":    "Наружные и системные препараты для кожи: противогрибковые, кортикостероиды.",
        "description_en": "Topical and systemic skin medicines: antifungals, corticosteroids.",
    },
    "endokrinologiya": {
        "description":    "Препараты для эндокринной системы: диабет, щитовидная железа, гормоны.",
        "description_en": "Endocrine system medicines: diabetes, thyroid, hormones.",
    },
    "psixiatriya": {
        "description":    "Психотропные препараты: антидепрессанты, анксиолитики, нормотимики.",
        "description_en": "Psychotropic medicines: antidepressants, anxiolytics, mood stabilisers.",
    },
    "infektologiya": {
        "description":    "Антибиотики, противовирусные и противогрибковые препараты широкого спектра.",
        "description_en": "Broad-spectrum antibiotics, antivirals and antifungal medicines.",
    },
    "hepatologiya": {
        "description":    "Гепатопротекторы и препараты для лечения заболеваний печени.",
        "description_en": "Hepatoprotectors and medicines for liver diseases.",
    },
    "umumterapiya": {
        "description":    "Витамины, минералы и общеукрепляющие препараты для поддержания здоровья.",
        "description_en": "Vitamins, minerals and general health supplements.",
    },
}


class Command(BaseCommand):
    help = "Boş EN sahələrini doldurur (active_ingredient_en, dosage_form_en, dept descriptions)"

    def handle(self, *args, **options):
        # ── 1. Products ──────────────────────────────────────────
        self.stdout.write(self.style.MIGRATE_HEADING("1. Məhsullar yenilənir..."))
        updated = 0
        for product in Product.objects.all():
            changed = False
            fields = []

            if not product.active_ingredient_en and product.active_ingredient:
                en = ACTIVE_INGREDIENT_EN.get(product.active_ingredient)
                if en:
                    product.active_ingredient_en = en
                    fields.append("active_ingredient_en")
                    changed = True

            if not product.dosage_form_en and product.dosage_form:
                en = DOSAGE_FORM_EN.get(product.dosage_form)
                if en:
                    product.dosage_form_en = en
                    fields.append("dosage_form_en")
                    changed = True

            if changed:
                product.save(update_fields=fields)
                self.stdout.write(f"  ✓  {product.name}  →  {', '.join(fields)}")
                updated += 1

        self.stdout.write(f"  Cəmi yeniləndi: {updated} məhsul\n")

        # ── 2. ProductDepartment descriptions ────────────────────
        self.stdout.write(self.style.MIGRATE_HEADING("2. Bölmə təsvirləri yenilənir..."))
        dept_updated = 0
        for dept in ProductDepartment.objects.all():
            data = DEPT_DESCRIPTIONS.get(dept.slug)
            if not data:
                self.stdout.write(self.style.WARNING(f"  Məlumat yoxdur: {dept.slug}"))
                continue

            fields = []
            if not dept.description and data.get("description"):
                dept.description = data["description"]
                fields.append("description")
            if not dept.description_en and data.get("description_en"):
                dept.description_en = data["description_en"]
                fields.append("description_en")

            if fields:
                dept.save(update_fields=fields)
                self.stdout.write(f"  ✓  {dept.name}  →  {', '.join(fields)}")
                dept_updated += 1
            else:
                self.stdout.write(f"  –  {dept.name}  (artıq doldurulub)")

        self.stdout.write(self.style.SUCCESS(
            f"\nTamamlandı: {updated} məhsul, {dept_updated} bölmə yeniləndi."
        ))
