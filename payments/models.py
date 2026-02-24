from django.db import models
from bookings.models import Booking

# Create your models here.
class Payment(models.Model):
    booking = models.ForeignKey(Booking, on_delete=models.CASCADE)
    payment_method = models.CharField(null=True,blank=True,max_length=50,
                                      choices=[['credit_card','Credit Card'],
                                               ['debit_card','Debit Card'],
                                               ['paypal','Paypal'],
                                               ['bank_transfer','Bank Transfer']])
    payment_status = models.CharField(null=True, blank=True,max_length=50,choices=[['pending','Pending'],
                                                                                   ['completed','Completed'],
                                                                                   ['failed','Failed']])
    paid_at = models.DateTimeField(auto_now_add=True)
    amount = models.DecimalField(null=True, blank=True,max_digits=10, decimal_places=2)
    transaction_id = models.CharField(max_length=255, null=True, blank=True)


    def __str__(self):
        return f"Payment {self.id} for Booking {self.booking.id}"