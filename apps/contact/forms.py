from django import forms
from .models import ContactMessage


def get_contact_form(lang="ru"):
    """Return ContactForm with placeholders matching the current language."""

    if lang == "en":
        placeholders = {
            "full_name": "Your full name",
            "email":     "Your e-mail",
            "phone":     "+994 XX XXX XX XX",
            "subject":   "Subject",
            "message":   "Your message...",
        }
    else:
        placeholders = {
            "full_name": "Имя и фамилия",
            "email":     "Ваш e-mail",
            "phone":     "+994 XX XXX XX XX",
            "subject":   "Тема",
            "message":   "Ваше сообщение...",
        }

    class ContactForm(forms.ModelForm):
        class Meta:
            model  = ContactMessage
            fields = ["full_name", "email", "phone", "subject", "message"]
            widgets = {
                "full_name": forms.TextInput(attrs={
                    "class":       "form-control",
                    "placeholder": placeholders["full_name"],
                }),
                "email": forms.EmailInput(attrs={
                    "class":       "form-control",
                    "placeholder": placeholders["email"],
                }),
                "phone": forms.TextInput(attrs={
                    "class":       "form-control",
                    "placeholder": placeholders["phone"],
                }),
                "subject": forms.TextInput(attrs={
                    "class":       "form-control",
                    "placeholder": placeholders["subject"],
                }),
                "message": forms.Textarea(attrs={
                    "class":       "form-control",
                    "rows":        5,
                    "placeholder": placeholders["message"],
                }),
            }

    return ContactForm
