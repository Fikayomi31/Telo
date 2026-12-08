from django.urls import path

from rest_framework_simplejwt.views import TokenRefreshView

from .views import TailorLoginView, TailorRegistrationView, TailorProfileView
from .views import SendEmailVerificationView, VerifiedEmailView

urlpatterns = [

    path("register/", TailorRegistrationView.as_view(), name="tailor-register"),
    path("login/", TailorLoginView.as_view(), name="tailor-login"),
    path("token/refresh/", TokenRefreshView.as_view(), name="token-refresh"),
    path("me/", TailorProfileView.as_view(), name="tailor-profile"),
    path("email/verify/", SendEmailVerificationView.as_view(), name="send-email-verification"),
    path("email/verify/confirm/", VerifiedEmailView.as_view(), name="verify-email"),

]