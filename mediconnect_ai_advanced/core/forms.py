from django import forms
from .models import Appointment,HospitalSettings,Department,Doctor
class AppointmentForm(forms.ModelForm):
 class Meta:
  model=Appointment
  fields=["patient_name","phone","department","doctor","appointment_date","appointment_time","language","reason"]
  widgets={"appointment_date":forms.DateInput(attrs={"type":"date"}),"appointment_time":forms.TimeInput(attrs={"type":"time"})}
 def __init__(self,*a,**kw):
  super().__init__(*a,**kw); self.fields["department"].queryset=Department.objects.filter(is_active=True); self.fields["doctor"].queryset=Doctor.objects.filter(is_available=True)
class HospitalSettingsForm(forms.ModelForm):
 class Meta:
  model=HospitalSettings
  fields=["hospital_name","tagline","primary_color","accent_color","welcome_message","appointment_notice","logo","hero_image"]
