from django.core.management.base import BaseCommand
from apps.home.models import AboutSection, WhyUsItem, FAQItem


class Command(BaseCommand):
    help = "Ravshan Pharma real məlumatlarını ana səhifə DB-sinə yazır"

    def handle(self, *args, **kwargs):

        # ══════════════════════════════════════════════════════
        # 1. AboutSection (singleton)
        # ══════════════════════════════════════════════════════
        about, created = AboutSection.objects.get_or_create(pk=1)

        about.badge    = "О компании"
        about.badge_en = "About Us"

        about.title    = "«Равшанфарма» — ваш надёжный партнёр в фармацевтике"
        about.title_en = "Ravshan Pharma — Your Reliable Pharmaceutical Partner"

        about.body = (
            "«Равшанфарма» — фармацевтическая компания, основанная в декабре 2018 года "
            "в Республике Таджикистан. Мы импортируем и распространяем препараты из Италии, "
            "Франции, Турции, Испании, Германии и Индии.\n\n"
            "Наша команда из более чем 40 сотрудников работает по всей республике, взаимодействуя "
            "с партнёрами и представляя препараты в таких направлениях, как офтальмология, "
            "гинекология, педиатрия, терапия и гастроэнтерология."
        )
        about.body_en = (
            "Ravshan Pharma is a pharmaceutical company founded in December 2018 in the Republic "
            "of Tajikistan. We import and distribute pharmaceuticals from Italy, France, Turkey, "
            "Spain, Germany, and India.\n\n"
            "Our team of over 40 employees operates throughout the republic, collaborating with "
            "partners and introducing products across fields such as ophthalmology, gynaecology, "
            "paediatrics, therapy, and gastroenterology."
        )

        about.founded_year        = 2018
        about.experience_label    = "С года"
        about.experience_label_en = "Since"

        about.save()
        action = "Yaradıldı" if created else "Yeniləndi"
        self.stdout.write(self.style.SUCCESS(f"✔ AboutSection {action}"))

        # ══════════════════════════════════════════════════════
        # 2. WhyUsItem — "Почему мы?"
        # ══════════════════════════════════════════════════════
        WhyUsItem.objects.all().delete()

        why_items = [
            {
                "icon":           "fa-solid fa-earth-europe",
                "title":          "Международные поставки",
                "title_en":       "International Supply",
                "description":    "Импортируем препараты из 6 стран: Италии, Франции, Турции, Испании, Германии и Индии.",
                "description_en": "We import pharmaceuticals from 6 countries: Italy, France, Turkey, Spain, Germany and India.",
                "order": 1,
            },
            {
                "icon":           "fa-solid fa-users",
                "title":          "Профессиональная команда",
                "title_en":       "Professional Team",
                "description":    "Более 40 сотрудников по всей Республике Таджикистан — специалисты, готовые помочь партнёрам.",
                "description_en": "Over 40 employees across the Republic of Tajikistan — specialists ready to support partners.",
                "order": 2,
            },
            {
                "icon":           "fa-solid fa-stethoscope",
                "title":          "5 направлений медицины",
                "title_en":       "5 Medical Fields",
                "description":    "Офтальмология, гинекология, педиатрия, терапия и гастроэнтерология.",
                "description_en": "Ophthalmology, gynaecology, paediatrics, therapy and gastroenterology.",
                "order": 3,
            },
            {
                "icon":           "fa-solid fa-handshake",
                "title":          "Эксклюзивное партнёрство",
                "title_en":       "Exclusive Partnership",
                "description":    "Единственный официальный дистрибьютор Bih Pharmaceuticals и SR Medicare в Республике Таджикистан.",
                "description_en": "Sole official distributor of Bih Pharmaceuticals and SR Medicare in the Republic of Tajikistan.",
                "order": 4,
            },
            {
                "icon":           "fa-solid fa-shield-halved",
                "title":          "Ответственный подход",
                "title_en":       "Responsible Approach",
                "description":    "Соблюдаем требования фармацевтической отрасли и ответственно представляем препараты на рынке.",
                "description_en": "We comply with industry requirements and responsibly market pharmaceuticals.",
                "order": 5,
            },
            {
                "icon":           "fa-solid fa-calendar-days",
                "title":          "Опыт с 2018 года",
                "title_en":       "Experience Since 2018",
                "description":    "Более 6 лет работы на фармацевтическом рынке Республики Таджикистан.",
                "description_en": "Over 6 years of experience in the pharmaceutical market of the Republic of Tajikistan.",
                "order": 6,
            },
        ]

        for item in why_items:
            WhyUsItem.objects.create(
                icon=item["icon"],
                title=item["title"],
                title_en=item["title_en"],
                description=item["description"],
                description_en=item["description_en"],
                order=item["order"],
                is_active=True,
            )

        self.stdout.write(self.style.SUCCESS(f"✔ {len(why_items)} WhyUsItem yaradıldı"))

        # ══════════════════════════════════════════════════════
        # 3. FAQItem
        # ══════════════════════════════════════════════════════
        FAQItem.objects.all().delete()

        faqs = [
            {
                "question":    "Чем занимается «Равшанфарма»?",
                "question_en": "What does Ravshan Pharma do?",
                "answer":      "«Равшанфарма» занимается дистрибуцией, продажами и маркетингом фармацевтических препаратов, импортируя их из Италии, Франции, Турции, Испании, Германии и Индии.",
                "answer_en":   "Ravshan Pharma is engaged in the distribution, sales and marketing of pharmaceutical products, importing them from Italy, France, Turkey, Spain, Germany and India.",
                "order": 1,
            },
            {
                "question":    "В каких направлениях медицины работает компания?",
                "question_en": "Which medical fields does the company work in?",
                "answer":      "Портфель компании охватывает офтальмологию, гинекологию, педиатрию, терапию и гастроэнтерологию — более 40 наименований препаратов.",
                "answer_en":   "The company's portfolio covers ophthalmology, gynaecology, paediatrics, therapy and gastroenterology — over 40 drug names.",
                "order": 2,
            },
            {
                "question":    "Когда и где была основана компания?",
                "question_en": "When and where was the company founded?",
                "answer":      "«Равшанфарма» основана в декабре 2018 года в Республике Таджикистан.",
                "answer_en":   "Ravshan Pharma was founded in December 2018 in the Republic of Tajikistan.",
                "order": 3,
            },
            {
                "question":    "Есть ли у компании эксклюзивные соглашения?",
                "question_en": "Does the company have exclusive agreements?",
                "answer":      "Да. Компания является единственным официальным дистрибьютором Bih Pharmaceuticals в Таджикистане, а также имеет эксклюзивное соглашение с индийской SR Medicare.",
                "answer_en":   "Yes. The company is the sole official distributor of Bih Pharmaceuticals in Tajikistan and also holds an exclusive agreement with the Indian SR Medicare.",
                "order": 4,
            },
            {
                "question":    "Как стать партнёром компании?",
                "question_en": "How can I become a partner?",
                "answer":      "Для установления партнёрских отношений свяжитесь с нами через раздел «Контакты». Наши специалисты ответят на все вопросы.",
                "answer_en":   "To establish a partnership, please contact us through the Contact section. Our specialists will be happy to answer all your questions.",
                "order": 5,
            },
        ]

        for faq in faqs:
            FAQItem.objects.create(
                question=faq["question"],
                question_en=faq["question_en"],
                answer=faq["answer"],
                answer_en=faq["answer_en"],
                order=faq["order"],
                is_active=True,
            )

        self.stdout.write(self.style.SUCCESS(f"✔ {len(faqs)} FAQItem yaradıldı"))
        self.stdout.write(self.style.SUCCESS("✅ Ana səhifə məlumatları tamamlandı!"))
