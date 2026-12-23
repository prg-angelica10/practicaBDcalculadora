from django.db import models

# Create your models here.

class Suma(models.Model):
    n1 = models.IntegerField()
    n2 = models.IntegerField()
    resultado = models.IntegerField()
    def __str__(self):
        return str(self.resultado)

class Resta(models.Model):
    n1 = models.IntegerField()
    n2 = models.IntegerField()
    resultado = models.IntegerField()

    def __str__(self):
        return str(self.resultado)


