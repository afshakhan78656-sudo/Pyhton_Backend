
from django.contrib import admin
from .models import Patient, Appointment


@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'mobile', 'email')
    search_fields = ('name', 'mobile')


@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'patient',
        'rehab_type',
        'service_id',
        'sessions',
        'total_amount',
        'status'
    )

    list_filter = ('rehab_type', 'status')
    search_fields = ('patient__name', 'patient__mobile')
