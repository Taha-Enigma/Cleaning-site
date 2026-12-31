from django import forms
from .models import Booking, Lead, Service
from datetime import date

class BookingForm(forms.ModelForm):
    class Meta:
        model = Booking
        fields = ["service","full_name","email","phone","address","area","booking_date","start_time","hours","notes","payment_method"]
        widgets = {
            "booking_date": forms.DateInput(attrs={"type":"date","min":date.today().isoformat()}),
            "start_time": forms.TimeInput(attrs={"type":"time"}),
            "address": forms.Textarea(attrs={"rows":2}),
            "notes": forms.Textarea(attrs={"rows":2}),
        }
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["service"].queryset = Service.objects.filter(active=True)
        for field in self.fields.values():
            field.widget.attrs.setdefault("class", "field-control")
    def clean_hours(self):
        hours = self.cleaned_data["hours"]
        if not 1 <= hours <= 12: raise forms.ValidationError("Choose between 1 and 12 hours.")
        return hours
    def clean_booking_date(self):
        value = self.cleaned_data["booking_date"]
        if value < date.today(): raise forms.ValidationError("Please choose a future date.")
        return value

class LeadForm(forms.ModelForm):
    class Meta:
        model = Lead
        fields = ["name","email","phone","message"]
        widgets = {"message": forms.Textarea(attrs={"rows":3})}
    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs)
        for field in self.fields.values(): field.widget.attrs.setdefault("class","field-control")
