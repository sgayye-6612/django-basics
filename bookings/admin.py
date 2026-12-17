from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import Business, Service, Appointment

admin.site.register(Business)
admin.site.register(Service)


@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ("customer_name", "service", "start_time", "status")
    list_filter = ("status",)