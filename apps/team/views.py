from django.views.generic import TemplateView
from .models import TeamMember, Department


class TeamView(TemplateView):
    template_name = "pages/team/index.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["departments"] = Department.objects.filter(
            is_active=True
        ).prefetch_related("members")
        context["members"] = TeamMember.objects.filter(
            is_active=True
        ).select_related("department")
        return context


class TestTeamImagesView(TemplateView):
    """Временный view для тестирования изображений"""
    template_name = "test_team_images.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["members"] = TeamMember.objects.all()
        return context
