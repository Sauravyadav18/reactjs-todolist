from django.contrib import admin
from .models import Patient, Doctor, Appointment, Admission, Invoice, InvoiceItem


@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    list_display = ("id", "first_name", "last_name", "date_of_birth", "phone", "email")
    search_fields = ("first_name", "last_name", "email", "phone")
    list_filter = ("gender",)


@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    list_display = ("id", "first_name", "last_name", "specialty", "email")
    search_fields = ("first_name", "last_name", "specialty", "email")


@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ("id", "patient", "doctor", "start_time", "end_time", "status")
    list_filter = ("status", "doctor")
    search_fields = ("patient__first_name", "patient__last_name", "doctor__first_name", "doctor__last_name")
    date_hierarchy = "start_time"


@admin.register(Admission)
class AdmissionAdmin(admin.ModelAdmin):
    list_display = ("id", "patient", "attending_doctor", "admitted_at", "discharged_at", "room_number")
    list_filter = ("attending_doctor",)
    search_fields = ("patient__first_name", "patient__last_name", "room_number")
    date_hierarchy = "admitted_at"


class InvoiceItemInline(admin.TabularInline):
    model = InvoiceItem
    extra = 1


@admin.register(Invoice)
class InvoiceAdmin(admin.ModelAdmin):
    list_display = ("id", "patient", "invoice_date", "due_date", "status", "total_amount")
    list_filter = ("status",)
    search_fields = ("patient__first_name", "patient__last_name")
    inlines = [InvoiceItemInline]
