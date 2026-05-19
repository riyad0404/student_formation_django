from django.db import models
from django.contrib.auth.models import User
from formations.models import Formation

class Etudiant(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    formation = models.ForeignKey(Formation, on_delete=models.SET_NULL, null=True, blank=True)

    nom = models.CharField(max_length=60)
    prenom = models.CharField(max_length=60)
    email = models.EmailField(unique=True)

    def __str__(self):
        return f"{self.nom} {self.prenom}"