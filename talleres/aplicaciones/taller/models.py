from django.db import models
from django.contrib.auth import get_user_model

CustomUser = get_user_model()

class Taller(models.Model):
    nombre = models.CharField(max_length=100)
    descripcion = models.TextField()
    fecha_inicio = models.DateField()
    fecha_fin = models.DateField()
    imagen = models.ImageField(upload_to='talleres/imagenes/')
    lugar = models.CharField(max_length=100)
    hora_inicio = models.TimeField(null=True, blank=True)
    duracion = models.DurationField(null=True, blank=True)
    calificacion_promedio = models.FloatField(default=0.0)

    def __str__(self):
        return self.nombre


class Comentario(models.Model):
    taller = models.ForeignKey(Taller, related_name='comentarios', on_delete=models.CASCADE)
    usuario = models.ForeignKey(CustomUser, on_delete=models.CASCADE)
    contenido = models.TextField()
    calificacion = models.IntegerField(default=5)  # de 1 a 5
    fecha = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Comentario de {self.usuario} en {self.taller}"
