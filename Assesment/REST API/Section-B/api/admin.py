from django.contrib import admin
from .models import Slot, Booking


@admin.register(Slot)
class SlotAdmin(admin.ModelAdmin):
    list_display = ("id", "title", "type", "date", "seats")
    list_filter = ("type", "date")
    ordering = ("date", "id")


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "phone", "slot", "qty", "amount", "status", "created_time")
    list_filter = ("status", "slot__type")
    search_fields = ("name", "phone")
