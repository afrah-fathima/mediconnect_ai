import os,json,urllib.request
from django.shortcuts import render,redirect
from django.http import JsonResponse
from django.contrib import messages
from django.contrib.admin.views.decorators import staff_member_required
from django.views.decorators.http import require_POST
from django.db.models import Count
from django.utils import timezone
from .models import Appointment,StaffQuery,HospitalSettings,Doctor,Department,Patient
from .forms import AppointmentForm,HospitalSettingsForm
def home(r): return render(r,"core/home.html",{"settings_obj":HospitalSettings.current(),"doctors":Doctor.objects.filter(is_available=True)[:8]})
def dashboard(r):
 today=timezone.localdate()
 return render(r,"core/dashboard.html",{"settings_obj":HospitalSettings.current(),"today":today,"today_appts":Appointment.objects.filter(appointment_date=today),
 "total":Appointment.objects.count(),"pending":Appointment.objects.filter(status="Pending").count(),"accepted":Appointment.objects.filter(status="Accepted").count(),
 "queries":StaffQuery.objects.exclude(status="Resolved").count(),"patients":Patient.objects.count(),"doctors":Doctor.objects.filter(is_available=True).count(),
 "department_counts":Department.objects.annotate(total=Count("appointment")).order_by("-total")[:6]})
def appointments(r):
 f=AppointmentForm(r.POST or None)
 if r.method=="POST" and f.is_valid(): f.save(); messages.success(r,"Appointment request sent for admin approval."); return redirect("appointments")
 return render(r,"core/appointments.html",{"settings_obj":HospitalSettings.current(),"form":f,"items":Appointment.objects.all().order_by("-created_at")[:40]})
def doctors(r): return render(r,"core/doctors.html",{"settings_obj":HospitalSettings.current(),"doctors":Doctor.objects.filter(is_available=True)})
def assistant(r): return render(r,"core/assistant.html",{"settings_obj":HospitalSettings.current()})
def staff_queue(r): return render(r,"core/staff_queue.html",{"settings_obj":HospitalSettings.current(),"items":StaffQuery.objects.all().order_by("-created_at")[:60]})
@staff_member_required
def customize(r):
 obj=HospitalSettings.current(); f=HospitalSettingsForm(r.POST or None,r.FILES or None,instance=obj)
 if r.method=="POST" and f.is_valid(): f.save(); messages.success(r,"Settings updated."); return redirect("customize")
 return render(r,"core/customize.html",{"settings_obj":obj,"form":f})
def ai_reply(msg,lang):
 key=os.getenv("OPENAI_API_KEY")
 if key:
  data=json.dumps({"model":os.getenv("OPENAI_MODEL","gpt-4o-mini"),"messages":[
  {"role":"system","content":"You are a hospital navigation and appointment assistant. Reply in English or Arabic. Never diagnose, prescribe, interpret tests or triage emergencies. Refer medical questions to staff. Never claim a booking is confirmed; admin approval is required."},
  {"role":"user","content":msg}],"temperature":0.2}).encode()
  req=urllib.request.Request("https://api.openai.com/v1/chat/completions",data=data,headers={"Authorization":"Bearer "+key,"Content-Type":"application/json"})
  try:
   with urllib.request.urlopen(req,timeout=20) as x: return json.loads(x.read())["choices"][0]["message"]["content"]
  except Exception: pass
 return ("يمكنني مساعدتك في المواعيد أو تحويل سؤالك إلى فريق المستشفى." if lang=="Arabic" else "I can help with appointments or connect you with hospital staff.")
@require_POST
def chat_api(r):
 msg=r.POST.get("message","").strip(); lang=r.POST.get("language","English")
 if not msg:return JsonResponse({"reply":"Please enter a message."},status=400)
 if any(w in msg.lower() for w in ["pain","symptom","medicine","diagnosis","treatment","ألم","أعراض","دواء","تشخيص","علاج"]):
  StaffQuery.objects.create(question=msg,language=lang,priority="High")
  return JsonResponse({"reply":"I've forwarded your medical question to hospital staff. The assistant cannot diagnose or prescribe.","action":"handoff"})
 return JsonResponse({"reply":ai_reply(msg,lang),"action":"assistant"})
