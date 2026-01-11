from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from .models import Tarea

@login_required
def mis_tareas(request):
    tareas = Tarea.objects.filter(
        participantes=request.user
    ) | Tarea.objects.filter(
        creador=request.user
    )
    return render(request, 'tareas/mis_tareas.html', {'tareas': tareas})
