from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from .models import Especialidad, Turno
from django.http import JsonResponse

HORARIOS = ["09:00", "10:00", "11:00", "12:00"]

def crear_turno(request):
    especialidades = Especialidad.objects.all()
    medicos = User.objects.all()

    if request.method == "POST":
        especialidad_id = request.POST.get("especialidad")
        medico_id = request.POST.get("medico")
        nombre = request.POST.get("nombre")
        email = request.POST.get("email")
        fecha = request.POST.get("fecha")
        hora = request.POST.get("hora")
        motivo = request.POST.get("motivo")

        especialidad = Especialidad.objects.get(id=especialidad_id)
        medico = User.objects.get(id=medico_id)

        ocupados = Turno.objects.filter(fecha=fecha).values_list('hora', flat=True)
        horarios_disponibles = [h for h in HORARIOS if h not in ocupados]

        if hora not in horarios_disponibles:
            return render(request, "agenda/crear_turno.html", {
                "error": "❌ Ese horario ya no está disponible",
                "horarios": horarios_disponibles
            })

        Turno.objects.create(
            especialidad=especialidad,
            medico=medico,
            nombre_paciente=nombre,
            email=email,
            fecha=fecha,
            hora=hora,
            motivo=motivo
        )

        return redirect("turno_exitoso")

    return render(request, "agenda/crear_turno.html", {
        "especialidades": especialidades,
        "medicos": medicos,
        "horarios": HORARIOS
    })


def turno_exitoso(request):
    return render(request, "agenda/exito.html")


def lista_turnos(request):
    turnos = Turno.objects.all()
    return render(request, "agenda/lista_turnos.html", {"turnos": turnos})


def horarios_disponibles(request):
    fecha = request.GET.get("fecha")

    ocupados = Turno.objects.filter(fecha=fecha).values_list('hora', flat=True)
    disponibles = [h for h in HORARIOS if h not in ocupados]

    return JsonResponse({"horarios": disponibles})
from django.shortcuts import render
from .forms import TurnoForm

def reservar_turno(request):
    form = TurnoForm(request.POST or None)

    if form.is_valid():
        form.save()

    return render(request, 'reservar_turno.html', {'form': form})