from django.views.generic import TemplateView
from django.views import View
from django.shortcuts import redirect
from django.contrib import messages
from .models import ContactInfo, ContactMessage
from .forms import get_contact_form


class ContactView(TemplateView):
    template_name = "pages/contact/index.html"

    def _get_lang(self):
        return getattr(self.request, "LANGUAGE_CODE", "ru")

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["info"] = ContactInfo.objects.first()
        ContactForm = get_contact_form(self._get_lang())
        context["form"] = ContactForm()
        return context

    def post(self, request, *args, **kwargs):
        lang = self._get_lang()
        ContactForm = get_contact_form(lang)
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            if lang == "en":
                msg = "Your message has been sent. We will contact you shortly."
            else:
                msg = "Ваше сообщение отправлено. Мы свяжемся с вами в ближайшее время."
            messages.success(request, msg)
            return redirect("contact:index")

        context = self.get_context_data()
        context["form"] = form
        return self.render_to_response(context)
