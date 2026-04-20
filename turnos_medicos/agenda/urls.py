from django.urls import path
from . import views

urlpatterns = [
    path('', views.crear_turno, name='crear_turno'),
    path('exito/', views.turno_exitoso, name='turno_exitoso'),
]

path('turnos/', views.lista_turnos, name='lista_turnos'),


path('horarios/', views.horarios_disponibles, name='horarios_disponibles'),
