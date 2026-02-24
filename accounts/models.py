from django.db import models
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):

    email = models.EmailField(null=True, blank=True)   # ✅ Make email unique

    phone = models.CharField(max_length=10, null=True, blank=True)

    role = models.CharField(
        max_length=50,
        null=True,
        blank=True,
        choices=[['customer','customer'],
                 ['staff','staff']]
    )

    driving_license_no = models.CharField(max_length=100, null=True, blank=True)
    license_expiry_date = models.DateField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
