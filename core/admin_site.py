from django.contrib.admin import AdminSite
from django.utils import timezone
from .models import (
    Appointment, Doctor, Patient, StaffProfile,
    Department, StaffQuery
)


class HospitalAdminSite(AdminSite):
    site_header = "MediConnect AI | Hospital Administration"
    site_title = "MediConnect AI Admin"
    index_title = "Hospital Management Dashboard"
    index_template = "admin/hospital_index.html"

    def index(self, request, extra_context=None):
        today = timezone.localdate()

        context = {
            "total_doctors": Doctor.objects.count(),
            "available_doctors": Doctor.objects.filter(is_available=True).count(),
            "total_patients": Patient.objects.count(),
            "total_staff": StaffProfile.objects.count(),
            "total_departments": Department.objects.count(),
            "total_appointments": Appointment.objects.count(),
            "pending_appointments": Appointment.objects.filter(status="Pending").count(),
            "accepted_appointments": Appointment.objects.filter(status="Accepted").count(),
            "today_appointments": Appointment.objects.filter(appointment_date=today).count(),
            "open_queries": StaffQuery.objects.exclude(status="Resolved").count(),
        }

        if extra_context:
            context.update(extra_context)

        return super().index(request, extra_context=context)


hospital_admin_site = HospitalAdminSite(name="hospital_admin")
