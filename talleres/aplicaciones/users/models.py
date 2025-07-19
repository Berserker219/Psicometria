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

