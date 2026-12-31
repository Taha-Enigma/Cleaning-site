from decimal import Decimal
from django.conf import settings
from django.contrib import messages
from django.contrib.admin.views.decorators import staff_member_required
from django.core.mail import send_mail
from django.db.models import Sum, Count
from django.shortcuts import render, redirect, get_object_or_404
from django.utils import timezone
from .forms import BookingForm, LeadForm
from .models import Booking, Lead, Service

def home(request):
    services = Service.objects.filter(active=True)
    lead_form = LeadForm()
    if request.method == "POST" and request.POST.get("form_kind") == "lead":
        lead_form = LeadForm(request.POST)
        if lead_form.is_valid():
            lead_form.save()
            messages.success(request, "Thanks! Our team will contact you shortly.")
            return redirect("home")
    return render(request, "cleaning/home.html", {"services":services, "lead_form":lead_form})

def book(request):
    form = BookingForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        booking = form.save(commit=False)
        booking.subtotal = booking.service.hourly_rate * booking.hours
        booking.discount = (booking.subtotal * Decimal("0.20")).quantize(Decimal("0.01"))
        booking.total = booking.subtotal - booking.discount
        booking.save()
        subject = f"Booking request received - #{booking.pk}"
        body = (f"Hello {booking.full_name},\n\nWe received your cleaning request.\n"
                f"Service: {booking.service.name}\nDate: {booking.booking_date}\n"
                f"Time: {booking.start_time}\nHours: {booking.hours}\n"
                f"Total after 20% first-booking offer: AED {booking.total}\n"
                "Our team will contact you to confirm the appointment.\n")
        try:
            send_mail(subject, body, settings.DEFAULT_FROM_EMAIL, [booking.email], fail_silently=False)
        except Exception:
            # Keep the booking even if email delivery is not configured.
            pass
        return render(request, "cleaning/booking_success.html", {"booking":booking})
    rates = {str(s.pk): float(s.hourly_rate) for s in Service.objects.filter(active=True)}
    return render(request, "cleaning/book.html", {"form":form, "rates":rates})

@staff_member_required
def dashboard(request):
    bookings = Booking.objects.select_related("service").order_by("-created_at")
    revenue = bookings.exclude(status="cancelled").aggregate(v=Sum("total"))["v"] or 0
    service_stats = bookings.values("service__name").annotate(count=Count("id")).order_by("-count")
    return render(request, "cleaning/dashboard.html", {
        "bookings":bookings[:10], "booking_count":bookings.count(),
        "revenue":revenue, "lead_count":Lead.objects.count(),
        "customer_count":Booking.objects.values("email").distinct().count(),
        "service_stats":service_stats,
    })
