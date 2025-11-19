from django.contrib import admin
from .models import Sala, Reserva

@admin.register(Sala)
class SalaAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'capacidad_maxima', 'habilitada', 'esta_disponible_admin')
    list_filter = ('habilitada', 'capacidad_maxima')
    search_fields = ('nombre',)
    actions = ['habilitar_salas', 'deshabilitar_salas']

    def esta_disponible_admin(self, obj):
        return obj.esta_disponible()
    
    esta_disponible_admin.boolean = True
    esta_disponible_admin.short_description = 'Disponible Ahora'

    def habilitar_salas(self, request, queryset):
        queryset.update(habilitada=True)
    habilitar_salas.short_description = "Habilitar Salas Seleccionadas"

    def deshabilitar_salas(self, request, queryset):
        queryset.update(habilitada=False)
    deshabilitar_salas.short_description = "Deshabilitar Salas Seleccionadas"

@admin.register(Reserva)
class ReservaAdmin(admin.ModelAdmin):
    list_display = ('sala', 'rut_persona', 'fecha_inicio', 'fecha_fin')
    list_filter = ('sala', 'fecha_inicio')
    search_fields = ('rut_persona', 'sala__nombre')