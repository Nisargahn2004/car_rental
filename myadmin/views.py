from django.views.generic import (
    ListView, CreateView, UpdateView,
    DetailView, DeleteView
)
from django.views import View
from django.shortcuts import redirect
from django.contrib import messages
from django.utils.decorators import method_decorator
from django.urls import reverse_lazy

from payments.models import Payment
from accounts.models import User
from cars.models import Car, CarType, Location, Insurance, Maintenance
from bookings.models import Booking
from .forms import CarForm
from .decorators import admin_required
from django.db.models import Sum


# ======================================================
# STAFF PROTECTED BASE VIEW
# ======================================================

@method_decorator(admin_required, name='dispatch')
class StaffProtectedView(View):
    pass


# ======================================================
# CAR TYPE (LIST + ADD)
# ======================================================

class CarTypeView(StaffProtectedView, ListView):
    model = CarType
    template_name = "myadmin/car_type.html"
    context_object_name = "objects"

    def post(self, request, *args, **kwargs):
        CarType.objects.create(
            type_name=request.POST.get("type_name"),
            description=request.POST.get("description"),
            base_price_per_day=request.POST.get("base_price_per_day")
        )

        messages.success(request, "Car Type added successfully.")
        return redirect("myadmin:admin_car_type")


# ======================================================
# LOCATION (LIST + ADD)
# ======================================================

class LocationView(StaffProtectedView, ListView):
    model = Location
    template_name = "myadmin/location.html"
    context_object_name = "objects"

    def post(self, request, *args, **kwargs):
        Location.objects.create(
            name=request.POST.get("name"),
            city=request.POST.get("city"),
            state=request.POST.get("state"),
            country=request.POST.get("country"),
            pincode=request.POST.get("pincode"),
        )

        messages.success(request, "Location added successfully.")
        return redirect("myadmin:admin_location")


# ======================================================
# INSURANCE (LIST + ADD)
# ======================================================

class InsuranceView(StaffProtectedView, ListView):
    model = Insurance
    template_name = "myadmin/insurance.html"
    context_object_name = "objects"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["cars"] = Car.objects.all()
        return context

    def post(self, request, *args, **kwargs):
        Insurance.objects.create(
            car_id=request.POST.get("car"),
            provider=request.POST.get("provider"),
            policy_number=request.POST.get("policy_number"),
            coverage_details=request.POST.get("coverage_details"),
            start_date=request.POST.get("start_date"),
            end_date=request.POST.get("end_date"),
        )

        messages.success(request, "Insurance added successfully.")
        return redirect("myadmin:admin_insurance")


# ======================================================
# MAINTENANCE (LIST + ADD)
# ======================================================

class MaintenanceView(StaffProtectedView, ListView):
    model = Maintenance
    template_name = "myadmin/maintenance.html"
    context_object_name = "objects"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["cars"] = Car.objects.all()
        return context

    def post(self, request, *args, **kwargs):
        Maintenance.objects.create(
            car_id=request.POST.get("car"),
            maintainance_type=request.POST.get("maintainance_type"),
            service_repair=request.POST.get("service_repair"),
            start_date=request.POST.get("start_date"),
            end_date=request.POST.get("end_date"),
            description=request.POST.get("description"),
            cost=request.POST.get("cost"),
        )

        messages.success(request, "Maintenance added successfully.")
        return redirect("myadmin:admin_maintenance")


# ======================================================
# BOOKINGS
# ======================================================

from django.db.models import Sum
from bookings.models import Booking

class BookingsView(StaffProtectedView, ListView):
    model = Booking
    template_name = "myadmin/bookings.html"
    context_object_name = "objects"
    ordering = ['-created_at']

    def get_queryset(self):
        return Booking.objects.select_related(
            "user",
            "car",
            "pickup_location",
            "dropoff_location"
        )

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        bookings = context["objects"]

        context["total_bookings"] = bookings.count()
        context["total_amount"] = bookings.aggregate(
            total=Sum("total_amount")
        )["total"] or 0

        return context



# ======================================================
# PAYMENTS
# ======================================================

class PaymentsView(StaffProtectedView, ListView):
    model = Payment
    template_name = "myadmin/payments.html"
    context_object_name = "objects"
    ordering = ['-paid_at']

    def get_queryset(self):
        return Payment.objects.select_related(
            "booking",
            "booking__user"
        )


# ======================================================
# USERS
# ======================================================

class UserView(StaffProtectedView, ListView):
    model = User
    template_name = "myadmin/users.html"
    context_object_name = "objects"
    ordering = ['-id']


# ======================================================
# CAR CRUD
# ======================================================

class ListCarsView(StaffProtectedView, ListView):
    model = Car
    template_name = "myadmin/list_car.html"
    context_object_name = "cars"


class AddCarView(StaffProtectedView, CreateView):
    model = Car
    form_class = CarForm
    template_name = "myadmin/add_car.html"
    success_url = reverse_lazy('myadmin:list-cars')


class UpdateCarView(StaffProtectedView, UpdateView):
    model = Car
    form_class = CarForm
    template_name = "myadmin/update_car.html"
    success_url = reverse_lazy('myadmin:list-cars')


class DetailCarView(StaffProtectedView, DetailView):
    model = Car
    template_name = "myadmin/detail_car.html"
    context_object_name = "car"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["bookings"] = Booking.objects.filter(
            car=self.object
        ).order_by("-created_at")
        return context


class DeleteCarView(StaffProtectedView, DeleteView):
    model = Car
    template_name = "myadmin/delete_car.html"
    success_url = reverse_lazy('myadmin:list-cars')
