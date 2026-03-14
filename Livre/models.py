from django.db import models

# Create your models here.
class Livre(models.Model):
    titre = models.CharField(max_length=200)
    auteur = models.CharField(max_length=200)
    isbn = models.IntegerField()
class Emprunt(models.Model):
    dateEmprunt = models.DateField(auto_now_add=True)
    dateRetour = models.DateField()
    livre = models.ForeignKey(Livre, on_delete=models.CASCADE)