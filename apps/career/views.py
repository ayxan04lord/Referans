from django.views.generic import TemplateView
from django.http import JsonResponse
from django.views import View
from django.utils.decorators import method_decorator
from django.views.decorators.csrf import csrf_exempt
from .models import Vacancy, JobApplication
from .forms import get_job_application_form


class CareerView(TemplateView):
    template_name = "pages/career/index.html"

    def _lang(self):
        return getattr(self.request, "LANGUAGE_CODE", "ru")

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        lang = self._lang()

        context["vacancies"]  = Vacancy.objects.filter(is_active=True).order_by("order")
        context["form"]       = get_job_application_form(lang)()
        context["lang"]       = lang
        return context


class JobApplicationView(View):
    """Handles job application form submission — returns JSON."""

    def _lang(self):
        return getattr(self.request, "LANGUAGE_CODE", "ru")

    def post(self, request, *args, **kwargs):
        lang = self._lang()
        Form = get_job_application_form(lang)
        form = Form(request.POST, request.FILES)

        if form.is_valid():
            form.save()
            if lang == "en":
                msg = "Your application has been submitted successfully. We will contact you shortly."
            else:
                msg = "Ваша заявка успешно отправлена. Мы свяжемся с вами в ближайшее время."
            return JsonResponse({"success": True, "message": msg})

        # Collect field errors
        field_errors = {}
        for field, error_list in form.errors.items():
            field_errors[field] = error_list[0]

        if lang == "en":
            general = "Please correct the errors below."
        else:
            general = "Пожалуйста, исправьте ошибки в форме."

        return JsonResponse({
            "success": False,
            "message": general,
            "errors": field_errors,
        }, status=400)
