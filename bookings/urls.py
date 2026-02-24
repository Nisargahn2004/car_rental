from django.urls import path
from . import views
from django.contrib.auth.decorators import login_required

urlpatterns = [
    path('booking-summary/<slug:slug>/', views.BookingDetailView.as_view(), name='booking_detail'),
    path('booking-confirmation/<int:pk>/',views.BookingConfirmationView.as_view(),name='booking_confirmation'),
    path('my-bookings/',login_required(views.MyBookingsView.as_view()),name='my-bookings'),
    path('cancel-booking/<int:pk>/',login_required(views.CancelBookingView.as_view()),name='cancel-booking'),
    ]