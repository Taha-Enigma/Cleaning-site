from django.db import models
from django.utils import timezone

class Service(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    hourly_rate = models.DecimalField(max_digits=8, decimal_places=2, default=120)
    active = models.BooleanField(default=True)
    def __str__(self): return self.name

class Booking(models.Model):
    STATUS = [("pending","Pending"),("confirmed","Confirmed"),("completed","Completed"),("cancelled","Cancelled")]
    PAYMENT = [("cash","Pay after service"),("online","Online payment (coming soon)")]
    service = models.ForeignKey(Service, on_delete=models.PROTECT, related_name="bookings")
    full_name = models.CharField(max_length=120)
    email = models.EmailField()
    phone = models.CharField(max_length=30)
    address = models.TextField()
    area = models.CharField(max_length=100, blank=True)
    booking_date = models.DateField()
    start_time = models.TimeField()
    hours = models.PositiveSmallIntegerField(default=2)
    notes = models.TextField(blank=True)
    payment_method = models.CharField(max_length=20, choices=PAYMENT, default="cash")
    subtotal = models.DecimalField(max_digits=10, decimal_places=2)
    discount = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    total = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(max_length=20, choices=STATUS, default="pending")
    created_at = models.DateTimeField(default=timezone.now)
    def __str__(self): return f"#{self.pk} {self.full_name} - {self.booking_date}"

class Lead(models.Model):
    name = models.CharField(max_length=120)
    email = models.EmailField()
    phone = models.CharField(max_length=30, blank=True)
    message = models.TextField()
    created_at = models.DateTimeField(default=timezone.now)
    def __str__(self): return f"{self.name} ({self.email})"
