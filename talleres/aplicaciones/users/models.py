from django.contrib.auth.models import AbstractUser
from django.db import models
# from aplicaciones.taller.models import Taller
from datetime import date


class CustomUser(AbstractUser):
    # Agrega campos personalizados 
    telefono = models.CharField(max_length=20, blank=True, null=True)
    direccion = models.CharField(max_length=255, blank=True, null=True)
    fecha_registro = models.DateField(default=date.today)
    talleres_inscritos = models.ManyToManyField('taller.Taller', related_name='alumnos')
    imagen = models.ImageField(upload_to='usuarios/', null=True, blank=True)

class Notificacion(models.Model):
    usuario = models.ForeignKey(CustomUser, on_delete=models.CASCADE)
    mensaje = models.CharField(max_length=255)
    enlace = models.URLField(blank=True, null=True)
    vista = models.BooleanField(default=False)
    fecha = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.usuario.username} → {self.mensaje[:30]}"