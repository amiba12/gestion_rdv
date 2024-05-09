from django.urls import path

from .views import *
from metiers.views import *

app_name = 'personnes'

urlpatterns = [
    # path("", views.index, name="index"),
    path('patient/register', RegisterPatientView.as_view(), name='patient-register'),
    path('patient/profile/update/', EditPatientProfileView.as_view(), name='patient-profile-update'),
    path('doctor/register', RegisterDoctorView.as_view(), name='doctor-register'),
    path('secretaire/register', RegisterSecretaireView.as_view(), name='secretaire-register'),
    path('secretaire/profile/update', EditeSecretaireView.as_view(), name='secretaire-profile-update'),
    path('doctor/profile/update/', EditDoctorProfileView.as_view(), name='doctor-profile-update'),
    path('login', LoginView.as_view(), name='login'),
    path('logout', LogoutView.as_view(), name='logout'),
]