from django.shortcuts import render, redirect, get_object_or_404
from .models import Tarea

def lista_tareas(request):
    if request.method == 'POST':
        titulo = request.POST.get('titulo')
        if titulo:
            Tarea.objects.create(titulo=titulo)
        return redirect('/')
    
    tareas = Tarea.objects.all()
    return render(request, 'index.html', {'tareas': tareas})


def completar_tarea(request, id):
    tarea = get_object_or_404(Tarea, id=id)
    tarea.completada = not tarea.completada  # alterna el estado (True/False)
    tarea.save()
    return redirect('/')

def eliminar_tarea(request, id):
    tarea = get_object_or_404(Tarea, id=id)
    tarea.delete()
    return redirect('/')
