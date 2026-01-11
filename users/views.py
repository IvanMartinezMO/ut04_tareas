from django.contrib.auth import get_user_model
from django.shortcuts import render

User = get_user_model()

def listado_usuarios(request):
    usuarios = User.objects.all()
    return render(request, 'users/listado.html', {'usuarios': usuarios})
