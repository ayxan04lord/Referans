from django.urls import path
from .views import TeamView, TestTeamImagesView

app_name = "team"

urlpatterns = [
    path("", TeamView.as_view(), name="index"),
    path("test-images/", TestTeamImagesView.as_view(), name="test_images"),
]
