from django.db import models
from django.contrib.auth.models import User

class Car(models.Model):
    name = models.CharField(max_length=200)
    type = models.CharField(max_length=100, blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    year = models.IntegerField(null=True, blank=True)
    seats = models.IntegerField(default=4)
    transmission = models.CharField(max_length=50, blank=True)
    fuel = models.CharField(max_length=50, blank=True)

    def __str__(self):
        return self.name

class Booking(models.Model):
    STATUS_CHOICES = [
        ('pending','pending'),
        ('confirmed','confirmed'),
        ('active','active'),
        ('completed','completed'),
        ('cancelled','cancelled'),
        ('rejected','rejected'),
    ]

    id = models.CharField(max_length=64, primary_key=True)
    customer = models.ForeignKey(User, on_delete=models.CASCADE)
    customer_name = models.CharField(max_length=200)
    customer_email = models.EmailField()
    phone = models.CharField(max_length=32, blank=True, null=True)
    vehicle = models.ForeignKey(Car, on_delete=models.PROTECT)
    pickup_date = models.DateField()
    return_date = models.DateField()
    total_days = models.IntegerField()
    total_cost = models.DecimalField(max_digits=12, decimal_places=2)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    notes = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.id} - {self.customer_email}"
