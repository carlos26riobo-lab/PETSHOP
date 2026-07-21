from django.db import models

class OrdenServicio(models.Model):
    propietario = models.CharField(max_length=100)
    mascota = models.CharField(max_length=100)
    especie = models.CharField(max_length=50)
    servicio = models.TextField()
    fecha = models.DateField()
    estado = models.CharField(max_length=30)

    def __str__(self):
        return f"{self.mascota} - {self.propietario}"