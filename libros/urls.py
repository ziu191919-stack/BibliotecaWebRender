"""
URLs de la aplicación 'libros'.
Todas las rutas usan nombres (name=) para poder referenciarlas con {% url %} en los templates.
"""

from django.urls import path
from . import views

urlpatterns = [
    # Inicio
    path('',                          views.inicio,         name='inicio'),

    # CRUD de libros
    path('libros/',                   views.lista_libros,   name='lista_libros'),
    path('libros/agregar/',           views.agregar_libro,  name='agregar_libro'),
    path('libros/editar/<int:pk>/',   views.editar_libro,   name='editar_libro'),
    path('libros/eliminar/<int:pk>/', views.eliminar_libro, name='eliminar_libro'),
]
