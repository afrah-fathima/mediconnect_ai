import os
from core.admin_site import hospital_admin_site
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from core import views
PRIVATE_ADMIN=os.getenv("ADMIN_SECRET_PATH","mcai-private-control-7391")
urlpatterns=[path(f"{PRIVATE_ADMIN}/",hospital_admin_site.urls),path("",views.home,name="home"),path("dashboard/",views.dashboard,name="dashboard"),
path("appointments/",views.appointments,name="appointments"),path("doctors/",views.doctors,name="doctors"),path("assistant/",views.assistant,name="assistant"),
path("staff-queue/",views.staff_queue,name="staff_queue"),path("hospital-settings/",views.customize,name="customize"),path("api/chat/",views.chat_api,name="chat_api")]
if settings.DEBUG: urlpatterns+=static(settings.MEDIA_URL,document_root=settings.MEDIA_ROOT)
