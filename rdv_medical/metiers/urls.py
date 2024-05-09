
from django.urls import path
from metiers.views import *
from django.conf import settings
from django.conf.urls.static import static


app_name = 'metiers'

urlpatterns = [
    path('', IndexPageView.as_view(), name='index'),
    path('home', HomePageView.as_view(), name='home'),
    path('service', ServiceView.as_view(), name='service'),
    path('doctor/agenda/', AgendatCreateView.as_view(), name='docteur-creer-agenda'),
    path('doctor/creer_dossier/', DossierCreateView.as_view(), name='docteur-creer-dossier'),
    path('doctor/consulter_dossier/', PatientDossierPageView.as_view(), name='docteur-consulter-dossier'),
    path('doctor/consulter_rdv/', DocteurRdvPageView.as_view(), name='docteur-consulter-rdv'),
    path('patient/consulter_rdv/', PatientRdvPageView.as_view(), name='patient-consulter-rdv'),
    path('patient/prendre_rdv/', PrendreRdvPatientPage.as_view(), name='patient-prendre-rdv'),
    path('patient/modifier_rdv/', EditRdvPatientPage.as_view(), name='patient-modifier-rdv'),
    path('secretaire/consulter_rdv/', SecretaireRdvPageView.as_view(), name='secretaire-consulter-rdv'),
    path('secretaire/prendre_rdv/', SecretaireRdvPatientPage.as_view(), name='secretaire-prendre-rdv'),
    path('secretaire/modifier_rdv/', EditSecretaireRdvView.as_view(), name='secretaire-modifier-rdv'),


]+static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)