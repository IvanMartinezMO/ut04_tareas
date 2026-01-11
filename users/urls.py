from django.urls import path
from .views import listado_usuarios

urlpatterns = [
    path('usuarios/', listado_usuarios, name='listado_usuarios'),
]
