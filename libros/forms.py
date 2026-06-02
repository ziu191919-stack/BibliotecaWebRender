from django import forms
from .models import Libro


class LibroForm(forms.ModelForm):
    """
    Formulario basado en el modelo Libro.
    Aplica clases Bootstrap 5 a todos los campos automáticamente.
    """

    class Meta:
        model  = Libro
        fields = ['titulo', 'autor', 'categoria', 'cantidad']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        # Aplicar clase Bootstrap a cada campo
        for field_name, field in self.fields.items():
            widget = field.widget

            if isinstance(widget, forms.Select):
                widget.attrs['class'] = 'form-select'
            else:
                widget.attrs['class'] = 'form-control'

            # Placeholder descriptivo
            placeholders = {
                'titulo':   'Ej: Cien años de soledad',
                'autor':    'Ej: Gabriel García Márquez',
                'cantidad': 'Ej: 3',
            }
            if field_name in placeholders:
                widget.attrs['placeholder'] = placeholders[field_name]

    def clean_cantidad(self):
        cantidad = self.cleaned_data.get('cantidad')
        if cantidad is not None and cantidad < 0:
            raise forms.ValidationError('La cantidad no puede ser negativa.')
        return cantidad

    def clean_titulo(self):
        titulo = self.cleaned_data.get('titulo', '').strip()
        if len(titulo) < 2:
            raise forms.ValidationError('El título debe tener al menos 2 caracteres.')
        return titulo
