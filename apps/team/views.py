from django.db.models import Count, Q
from django.views.generic import TemplateView
from .models import TeamMember, Department, GalleryPhoto


class TeamView(TemplateView):
    template_name = "pages/team/index.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        # Departments with active-member count annotated
        context["departments"] = (
            Department.objects
            .filter(is_active=True)
            .annotate(staff_count=Count("members", filter=Q(members__is_active=True)))
            .order_by("order")
        )

        # Director card — first active member whose position contains "директор"
        context["director"] = (
            TeamMember.objects
            .filter(is_active=True, position__icontains="директор")
            .select_related("department")
            .first()
        )

        # Gallery photos
        context["gallery_photos"] = GalleryPhoto.objects.filter(is_active=True).order_by("order")

        return context


class TestTeamImagesView(TemplateView):
    """Временный view для тестирования изображений"""
    template_name = "test_team_images.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["members"] = TeamMember.objects.all()
        return context
