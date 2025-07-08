from django.db import models


class Taller(models.Model):
    nombre = models.CharField(max_length=100)
    descripcion = models.TextField()
    fecha_inicio = models.DateField()
    fecha_fin = models.DateField()
    imagen = models.ImageField(upload_to='talleres/imagenes/')
    lugar = models.CharField(max_length=100)
    hora_inicio = models.TimeField(null=True, blank=True)
    duracion = models.DurationField(null=True, blank=True)

    def __str__(self):
        return self.nombre
