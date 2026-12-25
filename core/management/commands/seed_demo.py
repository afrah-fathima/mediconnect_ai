from django.core.management.base import BaseCommand
from core.models import Department, Doctor, HospitalSettings
class Command(BaseCommand):
    help = 'Create fictional demo departments and doctors.'
    def handle(self, *args, **kwargs):
        sample = {
            'General Medicine': [('Amina Rahman','General Physician','MBBS, MD',9),('Omar Hassan','Internal Medicine','MBBS, MRCP',12)],
            'Cardiology': [('Sara Khalid','Cardiologist','MBBS, DM Cardiology',14),('Yousef Nasser','Interventional Cardiologist','MBBS, Fellowship',11)],
            'Paediatrics': [('Mariam Ahmed','Paediatrician','MBBS, DCH',10)],
            'Dermatology': [('Khalid Mansoor','Dermatologist','MBBS, MD Dermatology',8)],
            'Orthopaedics': [('Nadia Farooq','Orthopaedic Specialist','MBBS, MS',13)],
            'Obstetrics & Gynaecology': [('Layla Mahmoud','Obstetrician & Gynaecologist','MBBS, MD',15)],
        }
        for dept_name, doctors in sample.items():
            dept, _ = Department.objects.get_or_create(name=dept_name)
            for name, specialty, qualification, years in doctors:
                Doctor.objects.get_or_create(name=name, department=dept, defaults={'specialty':specialty,'qualification':qualification,'years_experience':years,'consultation_fee':150})
        HospitalSettings.current()
        self.stdout.write(self.style.SUCCESS('Created fictional demo doctors and departments.'))
