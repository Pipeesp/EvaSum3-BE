from django.db import models
from django.utils import timezone
from datetime import timedelta

class Sala(models.Model):
    nombre = models.CharField(max_length=100, verbose_name="Nombre de la Sala")
    capacidad_maxima = models.IntegerField(verbose_name="Capacidad Máxima")
    habilitada = models.BooleanField(default=True, verbose_name="Habilitada para Reserva")

    class Meta:
        verbose_name = "Sala de Estudio"
        verbose_name_plural = "Salas de Estudio"
        
    def __str__(self):
        return self.nombre

    def esta_disponible(self):
        now = timezone.now()
        reserva_activa = Reserva.objects.filter(
            sala=self,
            fecha_fin__gt=now 
        ).exists()
        
        return self.habilitada and not reserva_activa

def default_fecha_fin():
    return timezone.now() + timedelta(hours=2)

class Reserva(models.Model):
    rut_persona = models.CharField(max_length=12, verbose_name="RUT del Reservante")
    sala = models.ForeignKey(Sala, on_delete=models.CASCADE, verbose_name="Sala Reservada")
    fecha_inicio = models.DateTimeField(default=timezone.now, verbose_name="Fecha y Hora de Inicio")
    fecha_fin = models.DateTimeField(default=default_fecha_fin, verbose_name="Fecha y Hora de Término")

    class Meta:
        verbose_name = "Reserva de Sala"
        verbose_name_plural = "Reservas de Sala"
    
    def __str__(self):
        return f"Reserva de {self.sala.nombre} por {self.rut_persona}"