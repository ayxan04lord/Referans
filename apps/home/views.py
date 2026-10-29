from django.views.generic import TemplateView
from .models import HeroSlide, AboutSection, WhyUsItem, Testimonial, Partner, FAQItem


class HomeView(TemplateView):
    template_name = "pages/home/index.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["slides"]       = HeroSlide.objects.filter(is_active=True)
        context["about"]        = AboutSection.objects.first()
        context["why_us_items"] = WhyUsItem.objects.filter(is_active=True)
        context["testimonials"] = Testimonial.objects.filter(is_active=True)
        context["partners"]     = Partner.objects.filter(is_active=True)
        context["faqs"]         = FAQItem.objects.filter(is_active=True)
        return context
