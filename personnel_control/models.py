from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone


class Personnel(models.Model):
    """Modelo para gestionar el personal"""
    nombre = models.CharField(max_length=200, verbose_name="Nombre Completo")
    rango = models.CharField(max_length=100, verbose_name="Rango")
    identificacion = models.CharField(max_length=50, unique=True, verbose_name="Identificación")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = "Personal"
        verbose_name_plural = "Personal"
        ordering = ['nombre']
    
    def __str__(self):
        return f"{self.rango} {self.nombre}"
    
    def get_current_status(self):
        """Obtiene el estado actual basado en el último registro"""
        ultimo_cambio = self.statuschange_set.first()
        if ultimo_cambio:
            return ultimo_cambio.get_estado_display()
        return "Sin registro"
    
    def get_current_status_value(self):
        """Obtiene el valor del estado actual"""
        ultimo_cambio = self.statuschange_set.first()
        if ultimo_cambio:
            return ultimo_cambio.estado
        return None


class StatusChange(models.Model):
    """Modelo para registrar cambios de estado del personal"""
    
    ESTADO_CHOICES = [
        ('disponible', 'Disponible'),
        ('mision', 'En misión'),
        ('reposo', 'Reposo'),
        ('fin_semana', 'Fin de semana'),
        ('tiempo_disponibilidad', 'Tiempo de disponibilidad'),
    ]
    
    personal = models.ForeignKey(Personnel, on_delete=models.CASCADE, verbose_name="Personal")
    estado = models.CharField(max_length=50, choices=ESTADO_CHOICES, verbose_name="Estado")
    fecha = models.DateField(auto_now_add=True, verbose_name="Fecha")
    hora = models.TimeField(auto_now_add=True, verbose_name="Hora")
    registrado_por = models.ForeignKey(User, on_delete=models.PROTECT, verbose_name="Registrado por")
    created_at = models.DateTimeField(auto_now_add=True)
    observaciones = models.TextField(blank=True, null=True, verbose_name="Observaciones")
    
    class Meta:
        verbose_name = "Cambio de Estado"
        verbose_name_plural = "Cambios de Estado"
        ordering = ['-fecha', '-hora']
    
    def __str__(self):
        return f"{self.personal.nombre} - {self.get_estado_display()} ({self.fecha})"
