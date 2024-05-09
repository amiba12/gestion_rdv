import datetime
from multiprocessing.sharedctypes import Value
from django.db import models
from django.urls import reverse
from django.utils import timezone
from datetime import datetime
from personnes.models import *



class Agenda(models.Model):
    docteur = models.ForeignKey(Docteur, on_delete=models.CASCADE)
    image = models.ImageField(null=True, blank=True)
    date = models.DateField(blank=True, null=True, default=datetime.today().strftime("%Y-%m-%d"))
    start_time = models.CharField(max_length=10)
    end_time = models.CharField(max_length=10)
    hospital_name = models.CharField(max_length=100)
    location = models.CharField(max_length=100)

    def __str__(self):
        return self.full_name

class RendezVous(models.Model):
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE)
    docteurs = models.ForeignKey(Docteur, on_delete=models.CASCADE)
    date = models.DateField(blank=True, null=True, default=datetime.today().strftime("%Y-%m-%d"))
    debut = models.TimeField(null=True, blank=True)
    fin = models.TimeField(null=True, blank=True)
    location = models.CharField(max_length=100)
    motif = models.TextField()

    def __str__(self):
        return self.patient


class DossierPatient(models.Model):
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE)
    antecedant = models.TextField()
    allergie = models.TextField()
    medicament_actuel = models.TextField()

    def __str__(self):
        return self.patient