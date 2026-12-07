from django.urls import path

from .views import TailorProfileDetailView


urlpatterns = [
    path("profile/", TailorProfileDetailView.as_view(), name="tailor-profile-detail"),
]