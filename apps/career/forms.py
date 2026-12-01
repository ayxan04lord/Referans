import os
from django import forms
from .models import JobApplication

ALLOWED_CV_EXTENSIONS = [".pdf", ".doc", ".docx"]
MAX_CV_SIZE_MB = 5


def get_job_application_form(lang="ru"):
    """Return JobApplicationForm with language-appropriate labels and placeholders."""

    if lang == "en":
        placeholders = {
            "first_name":   "Your first name",
            "last_name":    "Your last name",
            "email":        "example@email.com",
            "phone":        "+992 XX XXX XX XX",
            "city":         "City",
            "education":    "e.g. Bachelor's degree",
            "cover_letter": "Tell us about yourself and why you want to join our team...",
        }
        errors = {
            "cv_ext":  "Only PDF, DOC, DOCX files are allowed.",
            "cv_size": f"File size must not exceed {MAX_CV_SIZE_MB} MB.",
            "consent": "You must agree to the processing of personal data.",
            "phone":   "Please enter a valid phone number.",
        }
    else:
        placeholders = {
            "first_name":   "Ваше имя",
            "last_name":    "Ваша фамилия",
            "email":        "example@email.com",
            "phone":        "+992 XX XXX XX XX",
            "city":         "Город",
            "education":    "Например: высшее образование",
            "cover_letter": "Расскажите о себе и почему хотите работать в нашей команде...",
        }
        errors = {
            "cv_ext":  "Допустимы только файлы PDF, DOC, DOCX.",
            "cv_size": f"Размер файла не должен превышать {MAX_CV_SIZE_MB} МБ.",
            "consent": "Необходимо согласие на обработку персональных данных.",
            "phone":   "Введите корректный номер телефона.",
        }

    class JobApplicationForm(forms.ModelForm):

        consent = forms.BooleanField(
            required=True,
            label=(
                "I agree to the processing of my personal data"
                if lang == "en"
                else "Я согласен(а) на обработку персональных данных"
            ),
            error_messages={"required": errors["consent"]},
        )

        class Meta:
            model  = JobApplication
            fields = [
                "vacancy", "first_name", "last_name", "email",
                "phone", "city", "education", "cover_letter", "cv_file",
            ]
            widgets = {
                "vacancy": forms.HiddenInput(),
                "first_name": forms.TextInput(attrs={
                    "class": "career-input",
                    "placeholder": placeholders["first_name"],
                }),
                "last_name": forms.TextInput(attrs={
                    "class": "career-input",
                    "placeholder": placeholders["last_name"],
                }),
                "email": forms.EmailInput(attrs={
                    "class": "career-input",
                    "placeholder": placeholders["email"],
                }),
                "phone": forms.TextInput(attrs={
                    "class": "career-input",
                    "placeholder": placeholders["phone"],
                }),
                "city": forms.TextInput(attrs={
                    "class": "career-input",
                    "placeholder": placeholders["city"],
                }),
                "education": forms.TextInput(attrs={
                    "class": "career-input",
                    "placeholder": placeholders["education"],
                }),
                "cover_letter": forms.Textarea(attrs={
                    "class": "career-input career-textarea",
                    "rows": 5,
                    "placeholder": placeholders["cover_letter"],
                }),
                "cv_file": forms.ClearableFileInput(attrs={
                    "class": "career-file-input",
                    "accept": ".pdf,.doc,.docx",
                    "id": "cvFileInput",
                }),
            }

        def clean_cv_file(self):
            cv = self.cleaned_data.get("cv_file")
            if cv:
                ext = os.path.splitext(cv.name)[1].lower()
                if ext not in ALLOWED_CV_EXTENSIONS:
                    raise forms.ValidationError(errors["cv_ext"])
                if cv.size > MAX_CV_SIZE_MB * 1024 * 1024:
                    raise forms.ValidationError(errors["cv_size"])
            return cv

        def clean_phone(self):
            phone = self.cleaned_data.get("phone", "")
            digits = "".join(c for c in phone if c.isdigit())
            if len(digits) < 7:
                raise forms.ValidationError(errors["phone"])
            return phone

    # Assign labels after class definition (Meta.labels can't reference outer scope)
    if lang == "en":
        JobApplicationForm.base_fields["first_name"].label   = "First Name"
        JobApplicationForm.base_fields["last_name"].label    = "Last Name"
        JobApplicationForm.base_fields["email"].label        = "Email Address"
        JobApplicationForm.base_fields["phone"].label        = "Phone Number"
        JobApplicationForm.base_fields["city"].label         = "City of Residence"
        JobApplicationForm.base_fields["education"].label    = "Education"
        JobApplicationForm.base_fields["cover_letter"].label = "Cover Letter"
        JobApplicationForm.base_fields["cv_file"].label      = "Resume (CV)"
    else:
        JobApplicationForm.base_fields["first_name"].label   = "Имя"
        JobApplicationForm.base_fields["last_name"].label    = "Фамилия"
        JobApplicationForm.base_fields["email"].label        = "Электронная почта"
        JobApplicationForm.base_fields["phone"].label        = "Номер телефона"
        JobApplicationForm.base_fields["city"].label         = "Город проживания"
        JobApplicationForm.base_fields["education"].label    = "Образование"
        JobApplicationForm.base_fields["cover_letter"].label = "Сопроводительное письмо"
        JobApplicationForm.base_fields["cv_file"].label      = "Резюме (CV)"

    JobApplicationForm.base_fields["vacancy"].label = ""

    return JobApplicationForm
