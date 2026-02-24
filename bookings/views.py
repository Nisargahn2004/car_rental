from django.shortcuts import render,redirect
from django.views.generic.detail import DetailView
from .models import Booking
from cars.models import Car
import razorpay
from django.conf import settings
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from razorpay.errors import SignatureVerificationError
from decimal import Decimal
from django.core.exceptions import ValidationError
from payments.models import Payment
from django.views.generic.base import TemplateView
from django.contrib import messages
# Create your views here.

class BookingDetailView(DetailView):
    model = Booking
    template_name = 'booking/booking_detail.html'
    context_object_name = 'booking'
    # field = 'slug'
    slug_field = 'slug'
    slug_url_kwarg = 'slug'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        total_amount = self.object.total_amount
        if not total_amount or total_amount < Decimal("1.00"):
            raise ValidationError("Booking amount must be at least ₹1")
        amount_in_paise = int(total_amount * Decimal("100"))
        client = razorpay.Client(
            auth=(settings.RAZORPAY_KEY_ID, settings.RAZORPAY_KEY_SECRET))
        order = client.order.create({
            "amount": amount_in_paise,
            "currency": "INR",
            "payment_capture": 1
        })
        context["order_id"] = order["id"]
        context["booking_id"] = self.object.id
        context["razorpay_key"] = settings.RAZORPAY_KEY_ID
        context["amount"] = float(total_amount)
        return context
    
class BookingConfirmationView(DetailView):
    model = Booking
    template_name = 'booking/booking_confirmation.html'
    context_object_name = 'booking'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        payment = Payment.objects.get(booking=self.object)
        context['payment'] = payment
        return context
    

class MyBookingsView(TemplateView):
    model = Booking
    template_name = 'booking/my_bookings.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['bookings'] = Booking.objects.filter(user=self.request.user).order_by('-created_at') 
        return context
    

class CancelBookingView(DetailView):
    model = Booking
    template_name = 'booking/cancel_booking.html'
    context_object_name = 'booking'


    def post(self, request, *args, **kwargs):
        booking = self.get_object()
        if booking.booking_status in ['pending', 'confirmed']:
             booking.booking_status = 'cancelled'
             booking.save()
             messages.error(request, "Booking cancelled successfully.")
             return redirect('my-bookings')
        else:
            messages.error(request, "Booking cancelled.")
            return redirect('my-bookings')

   