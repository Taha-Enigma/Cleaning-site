from django.contrib import admin
from .models import Booking, Service, Lead

@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ("name","hourly_rate","active")
    list_editable = ("hourly_rate","active")
    search_fields = ("name",)

@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ("id","full_name","service","booking_date","start_time","total","status")
    list_filter = ("status","booking_date","service")
    search_fields = ("full_name","email","phone")
    list_editable = ("status",)
    readonly_fields = ("subtotal","discount","total","created_at")

@admin.register(Lead)
class LeadAdmin(admin.ModelAdmin):
    list_display = ("name","email","phone","created_at")
    search_fields = ("name","email","phone")
