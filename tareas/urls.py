from django.urls import path
from .views import mis_tareas

urlpatterns = [
    path('mis-tareas/', mis_tareas, name='mis_tareas'),
]
