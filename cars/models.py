from django.db import models

# Create your models here.
class CarType(models.Model):
    CAR_CHOICES = [
        ('SUV', 'SUV'),
        ('Sedan', 'Sedan'),
        ('Hatchback', 'Hatchback'),
        ('Luxury','Luxury'),
    ]
    type_name=models.CharField(max_length=100,null=True,blank=True,choices=CAR_CHOICES)
    description=models.CharField(max_length=500,null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.type_name
    

class Location(models.Model):
    name=models.CharField(null=True, blank=True,max_length=50)
    address = models.TextField(null=True, blank=True,)
    city = models.CharField(null=True, blank=True,max_length=100)
    state = models.CharField(null=True, blank=True,max_length=100)
    country = models.CharField(max_length=100,null=True, blank=True)
    pincode = models.CharField(null=True, blank=True,max_length=10)
    created_at = models.DateTimeField(auto_now_add=True)


    def __str__(self):
        return self.city
    

class Car(models.Model):
    car_type = models.ForeignKey(CarType, on_delete=models.CASCADE)
    brand = models.CharField(null=True, blank=True,max_length=100)
    model = models.CharField(null=True, blank=True,max_length=100)
    registration_number = models.CharField(null=True, blank=True,max_length=50, unique=True)
    color = models.CharField(null=True, blank=True,max_length=50)
    year = models.IntegerField(null=True, blank=True,)
    transmission = models.CharField(null=True, blank=True,max_length=50,choices=[['Manual','Manual'],
                                                                                 ['Automatic','Automatic']])
    fuel_type = models.CharField(null=True, blank=True,max_length=50,choices=[['Petrol','Petrol'],
                                                                              ['Diesel','Diesel'],
                                                                              ['Electric','Electric']])
    mileage = models.DecimalField(null=True, blank=True,max_digits=5, decimal_places=2)
    seats=models.IntegerField(null=True, blank=True,)
    status = models.CharField(null=True, blank=True,max_length=50)
    current_location = models.ForeignKey(Location,on_delete=models.SET_NULL, null=True)
    base_price_per_day = models.DecimalField(null=True, blank=True,max_digits=10, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    image_url = models.ImageField(upload_to="car_images",blank=True, null=True)
    slug= models.SlugField(max_length=150,unique=True,null=True,blank=True)

    def save(self,*args,**kwargs):
        if not self.slug:
            self.slug=f"{self.brand}-{self.model}-{self.registration_number}".lower().replace(" ","-")
            super().save(*args,**kwargs)

    def __str__(self):
        return f" {self.model} ({self.registration_number})"

class Insurance(models.Model):
    car = models.ForeignKey(Car, on_delete=models.CASCADE)
    provider = models.CharField(max_length=100, null=True, blank=True)
    policy_number = models.CharField(max_length=100, null=True, blank=True)
    coverage_details = models.TextField(null=True, blank=True)
    start_date = models.DateField(null=True, blank=True)
    end_date = models.DateField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Insurance for {self.car} by {self.provider}"
    

class Maintenance(models.Model):
    car = models.ForeignKey(Car, on_delete=models.CASCADE)
    maintenance_type = models.CharField(null=True, blank=True,max_length=100)
    service_date = models.DateField(null=True, blank=True,)
    description = models.TextField(null=True, blank=True,)
    start_date = models.DateField(null=True, blank=True)
    end_date = models.DateField(null=True, blank=True)
    cost = models.DecimalField(null=True, blank=True,max_digits=10, decimal_places=2)
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Maintenance for {self.car} on {self.service_date}"
    

class CarImage(models.Model):
    car=models.ForeignKey(Car,on_delete=models.CASCADE,null=True,blank=True)
    image=models.ImageField(upload_to='car_images/')
    description = models.TextField(null=True, blank=True,)
    upload_at=models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Image for {self.car} uploaded as {self.upload_at}"
               