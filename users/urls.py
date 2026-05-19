from django.urls import path
from .views import (
    register_view,
    verify_otp_view,
    login_view,
    dashboard_view,
    enroll_view,
    logout_view
)

urlpatterns = [
    path("register/", register_view),
    path("verify-otp/", verify_otp_view),
    path("login/", login_view),
    path("dashboard/", dashboard_view),
    path("enroll/", enroll_view),
    path("logout/", logout_view),
]