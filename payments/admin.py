from django.contrib import admin
from .models import Payment

# Register your models here.

@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):

    list_display = (
        'booking',
        'payment_method',
        'payment_status',
        'amount',
        'transaction_id',
        'paid_at'
    )
