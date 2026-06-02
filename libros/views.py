"""
views.py — BibliotecaWeb / app libros
======================================
Se usan **Function Based Views (FBV)** porque:
  - Son explícitas y fáciles de leer para principiantes.
  - Permiten ver exactamente qué ocurre en cada paso del flujo.
  - No requieren memorizar la jerarquía de Class-Based Views.
  - Son perfectas para CRUDs sencillos con lógica personalizada.

Las vistas implementadas son:
  - inicio          → Página de bienvenida
  - lista_libros    → Listado con búsqueda por título
  - agregar_libro   → Formulario de creación
  - editar_libro    → Formulario de edición
  - eliminar_libro  → Confirmación y eliminación
"""

from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.db.models import Q

from .models import Libro
from .forms import LibroForm


# ─────────────────────────────────────────────
# INICIO
# ─────────────────────────────────────────────

def inicio(request):
    """Página de bienvenida con estadísticas rápidas."""
    total_libros      = Libro.objects.count()
    total_ejemplares  = sum(l.cantidad for l in Libro.objects.all())
    ultimos_libros    = Libro.objects.order_by('-id')[:5]

    context = {
        'total_libros':     total_libros,
        'total_ejemplares': total_ejemplares,
        'ultimos_libros':   ultimos_libros,
    }
    return render(request, 'libros/inicio.html', context)


# ─────────────────────────────────────────────
# LISTAR + BUSCAR
# ─────────────────────────────────────────────

def lista_libros(request):
    """
    Muestra todos los libros.
    Si se envía ?q=texto en la URL, filtra por título (insensible a mayúsculas).
    """
    query  = request.GET.get('q', '').strip()
    libros = Libro.objects.all()

    if query:
        # Q permite combinar condiciones; icontains = LIKE '%texto%' sin distinguir mayúsculas
        libros = libros.filter(
            Q(titulo__icontains=query) | Q(autor__icontains=query)
        )

    context = {
        'libros': libros,
        'query':  query,
    }
    return render(request, 'libros/lista_libros.html', context)


# ─────────────────────────────────────────────
# AGREGAR
# ─────────────────────────────────────────────

def agregar_libro(request):
    """
    GET  → muestra el formulario vacío.
    POST → valida y guarda el nuevo libro.
    """
    if request.method == 'POST':
        form = LibroForm(request.POST)
        if form.is_valid():
            libro = form.save()
            messages.success(
                request,
                f'✅ El libro <strong>"{libro.titulo}"</strong> fue agregado exitosamente.'
            )
            return redirect('lista_libros')
    else:
        form = LibroForm()

    return render(request, 'libros/form_libro.html', {
        'form':   form,
        'titulo': 'Agregar nuevo libro',
        'boton':  'Guardar libro',
        'icono':  'bi-plus-circle',
    })


# ─────────────────────────────────────────────
# EDITAR
# ─────────────────────────────────────────────

def editar_libro(request, pk):
    """
    GET  → muestra el formulario prellenado con los datos del libro.
    POST → valida y actualiza el libro existente.
    get_object_or_404 devuelve 404 automáticamente si el id no existe.
    """
    libro = get_object_or_404(Libro, pk=pk)

    if request.method == 'POST':
        form = LibroForm(request.POST, instance=libro)
        if form.is_valid():
            form.save()
            messages.success(
                request,
                f'✏️ El libro <strong>"{libro.titulo}"</strong> fue actualizado correctamente.'
            )
            return redirect('lista_libros')
    else:
        form = LibroForm(instance=libro)

    return render(request, 'libros/form_libro.html', {
        'form':   form,
        'titulo': f'Editar: {libro.titulo}',
        'boton':  'Guardar cambios',
        'icono':  'bi-pencil-square',
        'libro':  libro,
    })


# ─────────────────────────────────────────────
# ELIMINAR
# ─────────────────────────────────────────────

def eliminar_libro(request, pk):
    """
    GET  → muestra página de confirmación.
    POST → elimina el libro y redirige al listado.
    """
    libro = get_object_or_404(Libro, pk=pk)

    if request.method == 'POST':
        titulo_eliminado = libro.titulo
        libro.delete()
        messages.success(
            request,
            f'🗑️ El libro <strong>"{titulo_eliminado}"</strong> fue eliminado.'
        )
        return redirect('lista_libros')

    return render(request, 'libros/eliminar_libro.html', {'libro': libro})
