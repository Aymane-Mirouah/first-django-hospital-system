from django.db import models


class Patient(models.Model):
    nom = models.CharField(max_length=50)
    date_naissance = models.DateField()
    malade = models.BooleanField(default=True)


def __str__(self):
    return self.nom