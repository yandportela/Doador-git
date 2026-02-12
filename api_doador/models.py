from django.db import models

# Create your models here.

class tipo_sanguineo(models.Model):
    nome = models.CharField(max_length=3)

    def __str__(self):
        return self.nome

class doador(models.Model):
    nome = models.CharField(max_length=80)
    data_nasc = models.DateField()
    tipo_sangue = models.ForeignKey(tipo_sanguineo, on_delete=models.DO_NOTHING)

    def __str__(self):
        return self.nome