from django.contrib import admin
from django.urls import path, include  # ← IMPORTANTE
from django.contrib.auth import views as auth_views


urlpatterns = [
    path('admin/', admin.site.urls),
    path('tareas/', include('tareas.urls')),
    path('users/', include('users.urls')),
    path('accounts/login/', auth_views.LoginView.as_view(), name='login'),
]

