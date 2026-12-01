"""
Management command: seed_products
-----------------------------------
Demo məhsulları silir, real prays-list məhsullarını əlavə edir.
"""

from django.core.management.base import BaseCommand
from django.utils.text import slugify
from apps.products.models import Product, ProductDepartment


# Kiril → Latın transliterasiya
_CYR_TO_LAT = str.maketrans({
    'а':'a','б':'b','в':'v','г':'g','д':'d','е':'e','ё':'yo','ж':'zh',
    'з':'z','и':'i','й':'y','к':'k','л':'l','м':'m','н':'n','о':'o',
    'п':'p','р':'r','с':'s','т':'t','у':'u','ф':'f','х':'kh','ц':'ts',
    'ч':'ch','ш':'sh','щ':'sch','ъ':'','ы':'y','ь':'','э':'e','ю':'yu',
    'я':'ya',
    'А':'A','Б':'B','В':'V','Г':'G','Д':'D','Е':'E','Ё':'Yo','Ж':'Zh',
    'З':'Z','И':'I','Й':'Y','К':'K','Л':'L','М':'M','Н':'N','О':'O',
    'П':'P','Р':'R','С':'S','Т':'T','У':'U','Ф':'F','Х':'Kh','Ц':'Ts',
    'Ч':'Ch','Ш':'Sh','Щ':'Sch','Ъ':'','Ы':'Y','Ь':'','Э':'E','Ю':'Yu',
    'Я':'Ya',
})


def _slug(text: str) -> str:
    return slugify(text.translate(_CYR_TO_LAT))


# ── REAL PRODUCTS ────────────────────────────────────────────────
# department: slug of ProductDepartment
# dosage_form_en: English equivalent
PRODUCTS = [
    # ── Офтальмология ────────────────────────────────────────────
    {
        "name":                "ОМК 1 глазные капли 10мл",
        "name_en":             "OMC 1 Eye Drops 10ml",
        "department":          "oftalmologiya",
        "manufacturer":        "Италия",
        "active_ingredient":   "Цитиколин натриевая соль 2%, Гиалуроновая кислота 0,2%",
        "active_ingredient_en":"Citicoline sodium salt 2%, Hyaluronic acid 0.2%",
        "dosage_form":         "Капли глазные",
        "dosage_form_en":      "Eye drops",
        "prescription_required": False,
        "order": 1,
    },
    {
        "name":                "ОМК 2 глазные капли 10мл",
        "name_en":             "OMC 2 Eye Drops 10ml",
        "department":          "oftalmologiya",
        "manufacturer":        "Италия",
        "active_ingredient":   "Цитиколин натриевая соль 2%, Гиалуроновая кислота 0,2% + В12",
        "active_ingredient_en":"Citicoline sodium salt 2%, Hyaluronic acid 0.2% + B12",
        "dosage_form":         "Капли глазные",
        "dosage_form_en":      "Eye drops",
        "prescription_required": False,
        "order": 2,
    },
    {
        "name":                "Висглик Нео офтальмологический раствор 10мл",
        "name_en":             "Vsglic Neo Ophthalmic Solution 10ml",
        "department":          "oftalmologiya",
        "manufacturer":        "Испания",
        "active_ingredient":   "N-ацетил карнозин, Экстракт черники, Хондроитин сульфат",
        "active_ingredient_en":"N-acetyl carnosine, Bilberry extract, Chondroitin sulfate",
        "dosage_form":         "Раствор глазной",
        "dosage_form_en":      "Ophthalmic solution",
        "prescription_required": False,
        "order": 3,
    },
    {
        "name":                "Моноокс глазные капли №20",
        "name_en":             "Monoox Eye Drops №20",
        "department":          "oftalmologiya",
        "manufacturer":        "Германия",
        "active_ingredient":   "Офлоксацин 1,5мл/0,5мл",
        "active_ingredient_en":"Ofloxacin 1.5ml/0.5ml",
        "dosage_form":         "Капли глазные",
        "dosage_form_en":      "Eye drops",
        "prescription_required": True,
        "order": 4,
    },
    {
        "name":                "Топрид-Д глазные капли 10мл",
        "name_en":             "Toprid-D Eye Drops 10ml",
        "department":          "oftalmologiya",
        "manufacturer":        "Индия",
        "active_ingredient":   "Тобрамицин 0,3% и Дексаметазон 0,1%",
        "active_ingredient_en":"Tobramycin 0.3% and Dexamethasone 0.1%",
        "dosage_form":         "Капли глазные",
        "dosage_form_en":      "Eye drops",
        "prescription_required": True,
        "order": 5,
    },
    {
        "name":                "Лютавит таблетка №30",
        "name_en":             "Lutavit Tablet №30",
        "department":          "oftalmologiya",
        "manufacturer":        "Индия",
        "active_ingredient":   "Экстракт трав + поливитамины",
        "active_ingredient_en":"Herbal extract + multivitamins",
        "dosage_form":         "Таблетки",
        "dosage_form_en":      "Tablets",
        "prescription_required": False,
        "order": 6,
    },
    {
        "name":                "Альфабрим-Т глазные капли 5мл",
        "name_en":             "Alphabrim-T Eye Drops 5ml",
        "department":          "oftalmologiya",
        "manufacturer":        "Индия",
        "active_ingredient":   "Бримонидин тартрат 2мг/мл, Тимолол 5мг/мл",
        "active_ingredient_en":"Brimonidine tartrate 2mg/ml, Timolol 5mg/ml",
        "dosage_form":         "Капли глазные",
        "dosage_form_en":      "Eye drops",
        "prescription_required": True,
        "order": 7,
    },
    {
        "name":                "Дорзем глазные капли 5мл",
        "name_en":             "Dorzem Eye Drops 5ml",
        "department":          "oftalmologiya",
        "manufacturer":        "Индия",
        "active_ingredient":   "Дорзоламида гидрохлорид 2%",
        "active_ingredient_en":"Dorzolamide hydrochloride 2%",
        "dosage_form":         "Капли глазные",
        "dosage_form_en":      "Eye drops",
        "prescription_required": True,
        "order": 8,
    },
    {
        "name":                "Риболизин Фри глазные капли 10мл",
        "name_en":             "Ribolizin Free Eye Drops 10ml",
        "department":          "oftalmologiya",
        "manufacturer":        "Италия",
        "active_ingredient":   "Рибофлавин (В2), аминокислоты, гиалуроновая кислота",
        "active_ingredient_en":"Riboflavin (B2), amino acids, hyaluronic acid",
        "dosage_form":         "Капли глазные",
        "dosage_form_en":      "Eye drops",
        "prescription_required": False,
        "order": 9,
    },
    {
        "name":                "Фидиалей Редокс 10мл",
        "name_en":             "Fidialey Redox 10ml",
        "department":          "oftalmologiya",
        "manufacturer":        "Италия",
        "active_ingredient":   "Липоевая кислота, Гипромелоза, комплекс аминокислот",
        "active_ingredient_en":"Lipoic acid, Hypromellose, amino acid complex",
        "dosage_form":         "Раствор глазной",
        "dosage_form_en":      "Ophthalmic solution",
        "prescription_required": False,
        "order": 10,
    },
    # ── Гепатология / Общая терапия ──────────────────────────────
    {
        "name":                "Легенд 400мг/5мл №5",
        "name_en":             "Legend 400mg/5ml №5",
        "department":          "hepatologiya",
        "manufacturer":        "Италия",
        "active_ingredient":   "Адеметионин 400мг/5мл",
        "active_ingredient_en":"Ademetionine 400mg/5ml",
        "dosage_form":         "Раствор для инъекций",
        "dosage_form_en":      "Solution for injection",
        "prescription_required": True,
        "order": 11,
    },
    {
        "name":                "Липосом Форте р-р для инъекций 28мг 2мл №5",
        "name_en":             "Liposom Forte Injection 28mg 2ml №5",
        "department":          "hepatologiya",
        "manufacturer":        "Италия",
        "active_ingredient":   "Фосфолипиды гипоталамуса 28мг",
        "active_ingredient_en":"Hypothalamus phospholipids 28mg",
        "dosage_form":         "Раствор для инъекций",
        "dosage_form_en":      "Solution for injection",
        "prescription_required": True,
        "order": 12,
    },
    # ── Гинекология ──────────────────────────────────────────────
    {
        "name":                "Наригест капсула 200мг №15",
        "name_en":             "Narigest Capsule 200mg №15",
        "department":          "ginekologiya",
        "manufacturer":        "Испания",
        "active_ingredient":   "Прогестерон микронизированный 200мг",
        "active_ingredient_en":"Micronised progesterone 200mg",
        "dosage_form":         "Капсулы",
        "dosage_form_en":      "Capsules",
        "prescription_required": True,
        "order": 13,
    },
    # ── Ортопедия ────────────────────────────────────────────────
    {
        "name":                "Алгомакс раствор для инъекций 3х3",
        "name_en":             "Algomax Injection Solution 3x3",
        "department":          "ortopediya",
        "manufacturer":        "Индия",
        "active_ingredient":   "Диклофенак натрия 75мг, Бетаметазон 2мг, В1 100мг, В6 100мг, В12 10мг",
        "active_ingredient_en":"Diclofenac sodium 75mg, Betamethasone 2mg, B1 100mg, B6 100mg, B12 10mg",
        "dosage_form":         "Раствор для инъекций",
        "dosage_form_en":      "Solution for injection",
        "prescription_required": True,
        "order": 14,
    },
    # ── Гинекология ──────────────────────────────────────────────
    {
        "name":                "Тратофлор свечи №6",
        "name_en":             "Tratoflor Suppositories №6",
        "department":          "ginekologiya",
        "manufacturer":        "Индия",
        "active_ingredient":   "Метронидазол 500мг, Нистатин 100000ЕД, Неомицин 5мг, Дексаметазон 0,2мг, Лидокаин 10мг",
        "active_ingredient_en":"Metronidazole 500mg, Nystatin 100000IU, Neomycin 5mg, Dexamethasone 0.2mg, Lidocaine 10mg",
        "dosage_form":         "Суппозитории вагинальные",
        "dosage_form_en":      "Vaginal suppositories",
        "prescription_required": True,
        "order": 15,
    },
    # ── Гепатология ──────────────────────────────────────────────
    {
        "name":                "Тад 600мг 4мл №10х10",
        "name_en":             "Tad 600mg 4ml №10x10",
        "department":          "hepatologiya",
        "manufacturer":        "Италия",
        "active_ingredient":   "Глутатион натриевая соль",
        "active_ingredient_en":"Glutathione sodium salt",
        "dosage_form":         "Раствор для инъекций",
        "dosage_form_en":      "Solution for injection",
        "prescription_required": True,
        "order": 16,
    },
    # ── Неврология ───────────────────────────────────────────────
    {
        "name":                "Трикортин 1000мг/2мл №5",
        "name_en":             "Tricortin 1000mg/2ml №5",
        "department":          "nevrologiya",
        "manufacturer":        "Италия",
        "active_ingredient":   "Фосфолипиды головного мозга 12мг, Цианокобаламин (В12) 1000мкг",
        "active_ingredient_en":"Brain phospholipids 12mg, Cyanocobalamin (B12) 1000mcg",
        "dosage_form":         "Раствор для инъекций",
        "dosage_form_en":      "Solution for injection",
        "prescription_required": True,
        "order": 17,
    },
    # ── Ортопедия ────────────────────────────────────────────────
    {
        "name":                "Ревмастан 100мг/мл 2мл №10",
        "name_en":             "Revmastan 100mg/ml 2ml №10",
        "department":          "ortopediya",
        "manufacturer":        "Индия",
        "active_ingredient":   "Хондроитина сульфат 100мг/мл",
        "active_ingredient_en":"Chondroitin sulfate 100mg/ml",
        "dosage_form":         "Раствор для инъекций",
        "dosage_form_en":      "Solution for injection",
        "prescription_required": True,
        "order": 18,
    },
    # ── Гепатология ──────────────────────────────────────────────
    {
        "name":                "Ливолайт капсула №30",
        "name_en":             "Livolite Capsule №30",
        "department":          "hepatologiya",
        "manufacturer":        "Индия",
        "active_ingredient":   "Силимарин и витамины группы В",
        "active_ingredient_en":"Silymarin and B-group vitamins",
        "dosage_form":         "Капсулы",
        "dosage_form_en":      "Capsules",
        "prescription_required": False,
        "order": 19,
    },
    # ── Гастроэнтерология ────────────────────────────────────────
    {
        "name":                "Серипан Д капсула №30",
        "name_en":             "Seripan D Capsule №30",
        "department":          "qastroenterologiya",
        "manufacturer":        "Индия",
        "active_ingredient":   "Пантопразол 40мг + Домперидон 30мг",
        "active_ingredient_en":"Pantoprazole 40mg + Domperidone 30mg",
        "dosage_form":         "Капсулы",
        "dosage_form_en":      "Capsules",
        "prescription_required": True,
        "order": 20,
    },
    {
        "name":                "Серилак Форте капсула №30",
        "name_en":             "Serilac Forte Capsule №30",
        "department":          "qastroenterologiya",
        "manufacturer":        "Индия",
        "active_ingredient":   "Пробиотики 2,5 млрд КОЕ",
        "active_ingredient_en":"Probiotics 2.5 billion CFU",
        "dosage_form":         "Капсулы",
        "dosage_form_en":      "Capsules",
        "prescription_required": False,
        "order": 21,
    },
    # ── Неврология ───────────────────────────────────────────────
    {
        "name":                "Нуроплекс Форте таблетка №30",
        "name_en":             "Nuroplex Forte Tablet №30",
        "department":          "nevrologiya",
        "manufacturer":        "Индия",
        "active_ingredient":   "Мекобаламин, α-липоевая кислота, витамины и минералы",
        "active_ingredient_en":"Mecobalamin, alpha-lipoic acid, vitamins and minerals",
        "dosage_form":         "Таблетки",
        "dosage_form_en":      "Tablets",
        "prescription_required": False,
        "order": 22,
    },
    # ── Эндокринология ───────────────────────────────────────────
    {
        "name":                "Глиморил М2 таблетки 2мг-500мг №30",
        "name_en":             "Glimoril M2 Tablets 2mg-500mg №30",
        "department":          "endokrinologiya",
        "manufacturer":        "Индия",
        "active_ingredient":   "Глимепирид 2мг, Метформина гидрохлорид 500мг",
        "active_ingredient_en":"Glimepiride 2mg, Metformin hydrochloride 500mg",
        "dosage_form":         "Таблетки",
        "dosage_form_en":      "Tablets",
        "prescription_required": True,
        "order": 23,
    },
    # ── Ортопедия ────────────────────────────────────────────────
    {
        "name":                "Артейс таблетка №30",
        "name_en":             "Arteis Tablet №30",
        "department":          "ortopediya",
        "manufacturer":        "Индия",
        "active_ingredient":   "Глюкозамина гидрохлорид 250мг, Хондроитина сульфат 200мг",
        "active_ingredient_en":"Glucosamine hydrochloride 250mg, Chondroitin sulfate 200mg",
        "dosage_form":         "Таблетки",
        "dosage_form_en":      "Tablets",
        "prescription_required": False,
        "order": 24,
    },
    {
        "name":                "Радофен таблетка №30",
        "name_en":             "Radofen Tablet №30",
        "department":          "ortopediya",
        "manufacturer":        "Индия",
        "active_ingredient":   "Диклофенак калия 50мг, Серратиопептидаза 10мг",
        "active_ingredient_en":"Diclofenac potassium 50mg, Serratiopeptidase 10mg",
        "dosage_form":         "Таблетки",
        "dosage_form_en":      "Tablets",
        "prescription_required": True,
        "order": 25,
    },
    # ── Инфектология ─────────────────────────────────────────────
    {
        "name":                "Медибиотик 500мг №1",
        "name_en":             "Medibiotic 500mg №1",
        "department":          "infektologiya",
        "manufacturer":        "Индия",
        "active_ingredient":   "Амикацина сульфат 500мг",
        "active_ingredient_en":"Amikacin sulfate 500mg",
        "dosage_form":         "Раствор для инъекций",
        "dosage_form_en":      "Solution for injection",
        "prescription_required": True,
        "order": 26,
    },
    # ── Общая терапия ────────────────────────────────────────────
    {
        "name":                "Омегацинк",
        "name_en":             "Omegazinc",
        "department":          "umumterapiya",
        "manufacturer":        "Турция",
        "active_ingredient":   "Омега-3, Цинк, Витамин D3",
        "active_ingredient_en":"Omega-3, Zinc, Vitamin D3",
        "dosage_form":         "Капсулы",
        "dosage_form_en":      "Capsules",
        "prescription_required": False,
        "order": 27,
    },
    # ── Педиатрия / Гинекология ───────────────────────────────────
    {
        "name":                "Прексетил ДР таблетки",
        "name_en":             "Prexetil DR Tablets",
        "department":          "ginekologiya",
        "manufacturer":        "Турция",
        "active_ingredient":   "Доксиламина сукцинат 10мг, Пиридоксина гидрохлорид 10мг",
        "active_ingredient_en":"Doxylamine succinate 10mg, Pyridoxine hydrochloride 10mg",
        "dosage_form":         "Таблетки",
        "dosage_form_en":      "Tablets",
        "prescription_required": True,
        "order": 28,
    },
]


class Command(BaseCommand):
    help = "Demo məhsulları silir, real prays-list məhsullarını əlavə edir"

    def handle(self, *args, **kwargs):

        # 1. Demo məhsulları sil
        deleted, _ = Product.objects.all().delete()
        self.stdout.write(self.style.WARNING(f"  {deleted} köhnə məhsul silindi"))

        # 2. Department map
        dept_map = {d.slug: d for d in ProductDepartment.objects.all()}

        # 3. Məhsulları əlavə et
        added = 0
        for p in PRODUCTS:
            dept = dept_map.get(p["department"])
            if not dept:
                self.stdout.write(self.style.WARNING(
                    f"  Department tapılmadı: {p['department']} — {p['name']} ötürüldü"
                ))
                continue

            # Slug unikal olsun
            base_slug = slugify(p["name_en"])
            slug = base_slug
            counter = 1
            while Product.objects.filter(slug=slug).exists():
                slug = f"{base_slug}-{counter}"
                counter += 1

            ru_translit = p["name"].translate(_CYR_TO_LAT)
            slug_ru = slugify(ru_translit)
            counter = 1
            orig_slug_ru = slug_ru
            while Product.objects.filter(slug_ru=slug_ru).exists():
                slug_ru = f"{orig_slug_ru}-{counter}"
                counter += 1

            Product.objects.create(
                department=dept,
                name=p["name"],
                name_en=p["name_en"],
                slug=slug,
                slug_ru=slug_ru,
                manufacturer=p["manufacturer"],
                active_ingredient=p["active_ingredient"],
                active_ingredient_en=p["active_ingredient_en"],
                dosage_form=p["dosage_form"],
                dosage_form_en=p["dosage_form_en"],
                prescription_required=p["prescription_required"],
                is_active=True,
            )
            self.stdout.write(f"  ✔ {p['name']}")
            added += 1

        self.stdout.write(self.style.SUCCESS(f"\n✅ {added} məhsul əlavə edildi!"))
