from django.db import models

# Create your models here.
from django.db import models


class Business(models.Model):
    name = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


class Service(models.Model):
    business = models.ForeignKey(Business, on_delete=models.CASCADE, related_name="services")
    name = models.CharField(max_length=100)
    duration_minutes = models.PositiveIntegerField()
    price = models.DecimalField(max_digits=8, decimal_places=2)

    def __str__(self):
        return f"{self.name} ({self.business})"


class Appointment(models.Model):
    STATUS_CHOICES = [("booked", "Booked"), ("cancelled", "Cancelled"), ("done", "Done")]

    service = models.ForeignKey(Service, on_delete=models.CASCADE, related_name="appointments")
    customer_name = models.CharField(max_length=100)
    start_time = models.DateTimeField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="booked")

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=["service", "start_time"], name="unique_slot")
        ]

    def __str__(self):
        return f"{self.customer_name} - {self.service} at {self.start_time}"