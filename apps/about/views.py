from django.views.generic import TemplateView
from .models import AboutPage, Statistic, Certificate


class AboutView(TemplateView):
    template_name = "pages/about/index.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["page"] = AboutPage.objects.first()
        context["statistics"] = Statistic.objects.filter(is_active=True)
        context["certificates"] = Certificate.objects.filter(is_active=True)
        return context
