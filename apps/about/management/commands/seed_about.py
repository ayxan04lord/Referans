from django.core.management.base import BaseCommand
from apps.about.models import AboutPage, Statistic


class Command(BaseCommand):
    help = "Ravshan Pharma real məlumatlarını about səhifəsi DB-sinə yazır"

    def handle(self, *args, **kwargs):

        # ── AboutPage ──────────────────────────────────────────
        page, created = AboutPage.objects.get_or_create(pk=1)

        page.title    = "О компании «Равшанфарма»"
        page.title_en = "About Ravshan Pharma"

        page.body = (
            "«Равшанфарма» — фармацевтическая компания, основанная в декабре 2018 года "
            "в Республике Таджикистан. Основная деятельность компании включает дистрибуцию, "
            "продажи и маркетинг фармацевтических препаратов. Мы импортируем и распространяем "
            "фармацевтические продукты из Италии, Франции, Турции, Испании, Германии и Индии.\n\n"
            "Компания работает по всей Республике Таджикистан. Наша команда насчитывает более "
            "40 сотрудников, которые участвуют в развитии компании, взаимодействуют с партнёрами "
            "и помогают представлять продукты в различных медицинских направлениях.\n\n"
            "Мы стремимся строить долгосрочные отношения с партнёрами и специалистами "
            "здравоохранения, ответственно подходить к своей деятельности и учитывать "
            "потребности рынка. В центре нашей работы — человек, его здоровье и качество жизни."
        )

        page.body_en = (
            "Ravshan Pharma is a pharmaceutical company founded in December 2018 in the Republic "
            "of Tajikistan. The company's primary activities include the distribution, sales, and "
            "marketing of pharmaceutical products. We import and distribute pharmaceuticals from "
            "Italy, France, Turkey, Spain, Germany, and India.\n\n"
            "The company operates throughout the Republic of Tajikistan. Our team comprises over "
            "40 employees who contribute to the company's development, collaborate with partners, "
            "and help introduce products in various medical fields.\n\n"
            "We strive to build long-term relationships with partners and healthcare professionals, "
            "take a responsible approach to our activities, and respond to market needs. "
            "People, their health, and their quality of life are at the center of our work."
        )

        page.mission = (
            "Наша миссия — содействовать сохранению здоровья и улучшению качества жизни людей, "
            "ответственно развивая деятельность в фармацевтической сфере.\n\n"
            "Мы стремимся поддерживать доступность востребованных препаратов, укреплять "
            "сотрудничество с партнёрами и специалистами здравоохранения и постоянно развивать "
            "профессиональные знания команды."
        )

        page.mission_en = (
            "Our mission is to promote health and improve the quality of life of people by "
            "responsibly developing activities in the pharmaceutical industry.\n\n"
            "We strive to maintain the availability of in-demand medications, strengthen "
            "collaboration with partners and healthcare professionals, and continually develop "
            "our team's professional expertise."
        )

        page.vision = (
            "«Равшанфарма» начала свою деятельность в декабре 2018 года. Компания известна "
            "под брендом Referans Pharmaceuticals как главный и единственный европейский "
            "дистрибьютор и представитель Bih Pharmaceuticals в Республике Таджикистан.\n\n"
            "Компания также имеет тесные партнёрские связи с дистрибьюторами Bih Pharmaceuticals "
            "в соседних странах: Кыргызстане, Казахстане, Азербайджане и Узбекистане. "
            "Кроме того, заключено эксклюзивное соглашение о сотрудничестве с индийской "
            "компанией SR Medicare на поставку лекарственных препаратов."
        )

        page.vision_en = (
            "Our pharmaceutical company has been known and accepted under the brand name "
            "Referans Pharmaceuticals since 2018, as the main and sole European distributor "
            "and representative of Bih Pharmaceuticals in the Republic of Tajikistan.\n\n"
            "We also have close cooperation ties with other pharmaceutical companies and "
            "distributors of Bih Pharmaceuticals in neighbouring countries such as Kyrgyzstan, "
            "Kazakhstan, Azerbaijan and Uzbekistan. The company also holds an exclusive "
            "cooperation agreement with the Indian SR Medicare for the supply of medical drugs."
        )

        page.founded_year = 2018
        page.save()

        action = "Yaradıldı" if created else "Yeniləndi"
        self.stdout.write(self.style.SUCCESS(f"✔ AboutPage {action}"))

        # ── Statistics ─────────────────────────────────────────
        stats = [
            {
                "label":    "Год основания",
                "label_en": "Founded",
                "value":    "2018",
                "icon":     "fa-solid fa-calendar-days",
                "order":    1,
            },
            {
                "label":    "Сотрудников",
                "label_en": "Employees",
                "value":    "40+",
                "icon":     "fa-solid fa-users",
                "order":    2,
            },
            {
                "label":    "Стран-партнёров",
                "label_en": "Partner Countries",
                "value":    "6",
                "icon":     "fa-solid fa-earth-europe",
                "order":    3,
            },
            {
                "label":    "Направлений медицины",
                "label_en": "Medical Fields",
                "value":    "5",
                "icon":     "fa-solid fa-stethoscope",
                "order":    4,
            },
        ]

        Statistic.objects.all().delete()
        for s in stats:
            Statistic.objects.create(
                label=s["label"],
                label_en=s["label_en"],
                value=s["value"],
                icon=s["icon"],
                order=s["order"],
                is_active=True,
            )

        self.stdout.write(self.style.SUCCESS(f"✔ {len(stats)} statistika yaradıldı"))
        self.stdout.write(self.style.SUCCESS("✅ About səhifəsi tamamlandı!"))
