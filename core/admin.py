
from django.contrib import admin
from .models import ServiceBooking, Caretaker

@admin.register(ServiceBooking)
class ServiceBookingAdmin(admin.ModelAdmin):
    list_display = ('fname','email','services','date','created_at')
    search_fields = ('fname','email','services')
    list_filter = ('services','date')

@admin.register(Caretaker)
class CaretakerAdmin(admin.ModelAdmin):
    list_display = ('fname','lname','email','work','state','created_at')
    search_fields = ('fname','lname','email','work')
    list_filter = ('state','work')
