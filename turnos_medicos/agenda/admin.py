from django.contrib import admin
from .models import Turno

@admin.register(Turno)
class TurnoAdmin(admin.ModelAdmin):
    list_display = ('paciente', 'especialidad', 'medico', 'mostrar_hora')

    def mostrar_hora(self, obj):
        return obj.fecha.strftime("%H:%M")
    
    mostrar_hora.short_description = "Hora"