from django.urls import path
from . import views

urlpatterns = [
    path('', views.lista_tareas, name='lista_tareas'),
]

from django.urls import path
from . import views

urlpatterns = [
    path('', views.lista_tareas, name='lista_tareas'),
    path('completar/<int:id>/', views.completar_tarea, name='completar_tarea'),  # 👈 nueva ruta
      path('eliminar/<int:id>/', views.eliminar_tarea, name='eliminar_tarea'),
]

