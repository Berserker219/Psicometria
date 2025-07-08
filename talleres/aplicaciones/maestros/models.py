from django.db import models
from aplicaciones.taller.models import Taller
# Create your models here.


class Maestro(models.Model):
    nombre = models.CharField(max_length=100)
    apellido = models.CharField(max_length=100)
    descripcion = models.TextField(null=True, blank=True)
    email = models.EmailField()
    telefono = models.CharField(max_length=15)
    fecha_inicio = models.DateTimeField(auto_now_add=True)
    imagen = models.ImageField(upload_to='maestros/', null=True, blank=True)
    talleres = models.ManyToManyField(Taller, related_name='maestros')
    def __str__(self):
        return f"{self.nombre} {self.apellido}"