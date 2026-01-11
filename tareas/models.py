from django.conf import settings
from django.db import models

User = settings.AUTH_USER_MODEL

class Tarea(models.Model):
    TIPO_CHOICES = (
        ('individual', 'Individual'),
        ('grupal', 'Grupal'),
        ('evaluable', 'Evaluable'),
    )

    titulo = models.CharField(max_length=200)
    descripcion = models.TextField()
    tipo = models.CharField(max_length=15, choices=TIPO_CHOICES)

    creador = models.ForeignKey(
        User, on_delete=models.CASCADE, related_name='tareas_creadas'
    )
    participantes = models.ManyToManyField(
        User, related_name='tareas_participa', blank=True
    )

    requiere_validacion = models.BooleanField(default=False)
    validada = models.BooleanField(default=False)

    fecha_creacion = models.DateTimeField(auto_now_add=True)
    fecha_entrega = models.DateTimeField()

    def __str__(self):
        return f"{self.titulo} ({self.tipo})"
