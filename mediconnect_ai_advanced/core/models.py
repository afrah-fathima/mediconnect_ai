from django.db import models
from django.contrib.auth.models import User
class Department(models.Model):
 name=models.CharField(max_length=100,unique=True); description=models.TextField(blank=True); is_active=models.BooleanField(default=True)
 def __str__(self): return self.name
class Doctor(models.Model):
 name=models.CharField(max_length=120); specialty=models.CharField(max_length=120); department=models.ForeignKey(Department,on_delete=models.PROTECT)
 qualification=models.CharField(max_length=180,blank=True); years_experience=models.PositiveSmallIntegerField(default=1)
 consultation_fee=models.DecimalField(max_digits=8,decimal_places=2,default=100); available_days=models.CharField(max_length=120,default="Sunday - Thursday")
 is_available=models.BooleanField(default=True); photo=models.ImageField(upload_to="doctors/",blank=True,null=True)
 def __str__(self): return f"Dr. {self.name} — {self.specialty}"
class StaffProfile(models.Model):
 ROLES=[("Admin","Administrator"),("Doctor","Doctor"),("Receptionist","Receptionist"),("Nurse","Nurse"),("Support","Support staff")]
 user=models.OneToOneField(User,on_delete=models.CASCADE); full_name=models.CharField(max_length=120); role=models.CharField(max_length=20,choices=ROLES)
 department=models.ForeignKey(Department,on_delete=models.SET_NULL,null=True,blank=True); phone=models.CharField(max_length=30,blank=True)
 def __str__(self): return f"{self.full_name} ({self.role})"
class Patient(models.Model):
 full_name=models.CharField(max_length=120); phone=models.CharField(max_length=30); email=models.EmailField(blank=True)
 preferred_language=models.CharField(max_length=20,default="English"); created_at=models.DateTimeField(auto_now_add=True)
 def __str__(self): return self.full_name
class Appointment(models.Model):
 STATUS=[("Pending","Pending approval"),("Accepted","Accepted"),("Rejected","Rejected"),("Checked in","Checked in"),("Completed","Completed"),("Cancelled","Cancelled")]
 patient=models.ForeignKey(Patient,on_delete=models.PROTECT,null=True,blank=True)
 patient_name=models.CharField(max_length=120); phone=models.CharField(max_length=30,blank=True)
 department=models.ForeignKey(Department,on_delete=models.PROTECT,null=True,blank=True); doctor=models.ForeignKey(Doctor,on_delete=models.PROTECT,null=True,blank=True)
 appointment_date=models.DateField(); appointment_time=models.TimeField(); language=models.CharField(max_length=20,default="English")
 reason=models.CharField(max_length=240,blank=True); status=models.CharField(max_length=20,choices=STATUS,default="Pending")
 admin_note=models.CharField(max_length=240,blank=True); reviewed_by=models.ForeignKey(User,on_delete=models.SET_NULL,null=True,blank=True)
 reviewed_at=models.DateTimeField(null=True,blank=True); created_at=models.DateTimeField(auto_now_add=True)
 def __str__(self): return f"{self.patient_name} - {self.appointment_date}"
class StaffQuery(models.Model):
 STATUS=[("Pending","Pending"),("Assigned","Assigned"),("In progress","In progress"),("Resolved","Resolved")]
 patient_name=models.CharField(max_length=120,default="Website visitor"); question=models.TextField()
 language=models.CharField(max_length=20,default="English"); priority=models.CharField(max_length=20,default="Normal")
 status=models.CharField(max_length=20,choices=STATUS,default="Pending"); assigned_to=models.ForeignKey(StaffProfile,on_delete=models.SET_NULL,null=True,blank=True)
 created_at=models.DateTimeField(auto_now_add=True)
 def __str__(self): return self.question[:60]
class HospitalSettings(models.Model):
 hospital_name=models.CharField(max_length=120,default="MediConnect Hospital"); tagline=models.CharField(max_length=180,default="Smarter care. Better experience.")
 primary_color=models.CharField(max_length=20,default="#2457e6"); accent_color=models.CharField(max_length=20,default="#8b7cf6")
 welcome_message=models.CharField(max_length=250,default="Hello! How can I help you today?")
 appointment_notice=models.CharField(max_length=240,default="Appointments are confirmed after hospital staff approval.")
 logo=models.ImageField(upload_to="branding/",blank=True,null=True); hero_image=models.ImageField(upload_to="branding/",blank=True,null=True)
 def __str__(self): return self.hospital_name
 @classmethod
 def current(cls):
  obj,_=cls.objects.get_or_create(pk=1); return obj
