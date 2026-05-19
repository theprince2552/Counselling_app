from django.urls import path
from . import views
from .views import enroll_view
from .views import payment_view, complete_payment
from .views import submit_counselling
from .views import create_order
urlpatterns = [
    path('', views.counsellings_view, name='counsellings'),
    path('enroll/', enroll_view, name='enroll'),
    path('payment/', payment_view, name='payment'),
    path('complete-payment/', complete_payment, name='complete_payment'),
    path('dashboard/', views.dashboard_view, name='dashboard'),
    path("submit-counselling/", submit_counselling),
    path("create-order/", create_order),
]