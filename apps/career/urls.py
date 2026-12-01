from django.urls import path
from .views import CareerView, JobApplicationView

app_name = "career"

urlpatterns = [
    path("",        CareerView.as_view(),         name="index"),
    path("apply/",  JobApplicationView.as_view(),  name="apply"),
]
