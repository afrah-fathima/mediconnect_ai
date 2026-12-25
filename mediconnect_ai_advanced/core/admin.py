from django.contrib import admin
from django.utils import timezone

from .admin_site import hospital_admin_site
from .models import (
    Department, Doctor, StaffProfile, Patient,
    Appointment, StaffQuery, HospitalSettings
)


class DepartmentAdmin(admin.ModelAdmin):
    list_display = ("name", "is_active")
    list_filter = ("is_active",)
    search_fields = ("name", "description")


class DoctorAdmin(admin.ModelAdmin):
    list_display = (
        "name", "specialty", "department",
        "years_experience", "consultation_fee", "is_available"
    )
    list_filter = ("department", "is_available")
    search_fields = ("name", "specialty", "qualification")
    list_editable = ("is_available",)
    list_per_page = 20


class StaffProfileAdmin(admin.ModelAdmin):
    list_display = ("full_name", "user", "role", "department", "phone")
    list_filter = ("role", "department")
    search_fields = ("full_name", "user__username", "user__email", "phone")
    list_per_page = 20


class PatientAdmin(admin.ModelAdmin):
    list_display = ("full_name", "phone", "email", "preferred_language", "created_at")
    list_filter = ("preferred_language", "created_at")
    search_fields = ("full_name", "phone", "email")
    readonly_fields = ("created_at",)
    list_per_page = 25


@admin.action(description="Accept selected appointments")
def accept_appointments(modeladmin, request, queryset):
    queryset.update(
        status="Accepted",
        reviewed_by=request.user,
        reviewed_at=timezone.now()
    )


@admin.action(description="Reject selected appointments")
def reject_appointments(modeladmin, request, queryset):
    queryset.update(
        status="Rejected",
        reviewed_by=request.user,
        reviewed_at=timezone.now()
    )


@admin.action(description="Mark selected appointments as completed")
def complete_appointments(modeladmin, request, queryset):
    queryset.update(
        status="Completed",
        reviewed_by=request.user,
        reviewed_at=timezone.now()
    )


class AppointmentAdmin(admin.ModelAdmin):
    list_display = (
        "patient_name", "phone", "department", "doctor",
        "appointment_date", "appointment_time", "status", "language"
    )
    list_filter = ("status", "department", "language", "appointment_date")
    search_fields = ("patient_name", "phone", "patient__email", "reason")
    date_hierarchy = "appointment_date"
    list_editable = ("status",)
    actions = (accept_appointments, reject_appointments, complete_appointments)
    readonly_fields = ("created_at", "reviewed_at")
    list_per_page = 25


class StaffQueryAdmin(admin.ModelAdmin):
    list_display = (
        "patient_name", "question", "language",
        "priority", "status", "assigned_to", "created_at"
    )
    list_filter = ("status", "priority", "language", "created_at")
    search_fields = ("patient_name", "question")
    list_editable = ("status",)
    list_per_page = 25


class HospitalSettingsAdmin(admin.ModelAdmin):
    list_display = ("hospital_name", "tagline", "primary_color", "accent_color")

    def has_add_permission(self, request):
        return not HospitalSettings.objects.exists()


hospital_admin_site.register(Department, DepartmentAdmin)
hospital_admin_site.register(Doctor, DoctorAdmin)
hospital_admin_site.register(StaffProfile, StaffProfileAdmin)
hospital_admin_site.register(Patient, PatientAdmin)
hospital_admin_site.register(Appointment, AppointmentAdmin)
hospital_admin_site.register(StaffQuery, StaffQueryAdmin)
hospital_admin_site.register(HospitalSettings, HospitalSettingsAdmin)
