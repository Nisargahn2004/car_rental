from django.urls import path
from . import views

urlpatterns = [
    path('make-payment/<int:booking_id>/',views.create_order,name='make_payment'),
    path('verify-payment/<int:booking_id>/',views.verify_payment,name='verify_payment'),
    path("payment-success/<int:booking_id>/", views.payment_success, name="payment_success"),
    path("payment-failed/", views.payment_failed, name="payment_failed"),
]