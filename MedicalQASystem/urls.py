"""
URL configuration for MedicalQASystem project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.conf import settings
from django.conf.urls.static import static
from django.urls import path

from myapp.views.api.department_views import department_view
from myapp.views.api.diagnosis_views import diagnosis_view
from myapp.views.api.diseases_views import diseases_view
from myapp.views.api.get_session_data import get_session_data
from myapp.views.api.interpretation_views import interpretation_view
from myapp.views.api.medicine_views import medicine_view
from myapp.views.login_views import login_api
from myapp.views.logout_views import user_logout
from myapp.views.read_views import read_message
from myapp.views.register_views import register_api
from myapp.views.simple_views import index, doctor, department, login, assistant, medicine, sickness, register, setting
from myapp.views.speech_views import voice_input
from myapp.views.update_password_views import update_password
from myapp.views.update_settings_views import update_settings

urlpatterns = [
    path('index/', index, name='index'),
    path('setting/', setting, name='setting'),
    path('doctor/', doctor, name='doctor'),
    path('department/', department, name='department'),
    path('login/', login, name='login'),
    path('login_api/', login_api, name='login_api'),
    path('register/', register, name='register'),
    path('register_api/', register_api, name='register_api'),
    path('logout/', user_logout, name='logout'),
    path('update-password/', update_password, name='update_password'),
    path('update-settings/', update_settings, name='update_settings'),
    path('get-session-data/', get_session_data, name='get_session_data'),
    path('assistant/', assistant, name='assistant'),
    path('medicine/', medicine, name='medicine'),
    path('sickness/', sickness, name='sickness'),
    path('api/diagnosis/', diagnosis_view, name='diagnosis_view'),
    path('api/department/', department_view, name='department_view'),
    path('api/medicine/', medicine_view, name='medicine_view'),
    path('api/interpretation/', interpretation_view, name='interpretation_view'),
    path('api/diseases/', diseases_view, name='diseases_view'),
    path('voice-input/', voice_input, name='voice_input'),
    path('read_message/', read_message, name='read_message'),
]
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
