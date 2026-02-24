from django.contrib import admin
from .models import CarType, Location, Car, Insurance, Maintenance, CarImage
# Register your models here.

@admin.register(CarType)
class CarTypeAdmin(admin.ModelAdmin):

    list_display = (
        'type_name',
        'description'
    )


@admin.register(Location)
class LocationAdmin(admin.ModelAdmin):

    list_display = (
        'name',
        'city',
        'state',
        'country',
        'pincode'
    )


@admin.register(Car)
class CarAdmin(admin.ModelAdmin):

    list_display = (
        'registration_number',
        'brand',
        'model',
        'transmission',
        'status',
        'current_location',
        'base_price_per_day'
    )


@admin.register(Insurance)
class InsuranceAdmin(admin.ModelAdmin):

    list_display = (
        'car',
        'provider',
        'policy_number',
        'start_date',
        'end_date',
    )


@admin.register(Maintenance)
class MaintenanceAdmin(admin.ModelAdmin):

    list_display = (
        'car',
        'maintenance_type',
        'service_date',
        'cost',
        'start_date', 
        'end_date',
        'description'
    )


@admin.register(CarImage)
class CarImageAdmin(admin.ModelAdmin):

    list_display = (
        'car',
        'upload_at',
        'description'
    )
