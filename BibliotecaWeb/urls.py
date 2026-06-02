"""
URLs raíz del proyecto BibliotecaWeb.
"""
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    # Todas las rutas de la app libros quedan en la raíz
    path('', include('libros.urls')),
]
