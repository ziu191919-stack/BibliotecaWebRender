from django.db import models


class Libro(models.Model):
    """
    Modelo que representa un libro en la biblioteca.
    El campo 'id' es generado automáticamente por Django (BigAutoField según settings).
    """

    CATEGORIAS = [
        ('ficcion',       'Ficción'),
        ('no_ficcion',    'No Ficción'),
        ('ciencia',       'Ciencia'),
        ('tecnologia',    'Tecnología'),
        ('historia',      'Historia'),
        ('arte',          'Arte'),
        ('filosofia',     'Filosofía'),
        ('literatura',    'Literatura'),
        ('infantil',      'Infantil'),
        ('otros',         'Otros'),
    ]

    titulo    = models.CharField(max_length=200, verbose_name='Título')
    autor     = models.CharField(max_length=150, verbose_name='Autor')
    categoria = models.CharField(
        max_length=50,
        choices=CATEGORIAS,
        default='otros',
        verbose_name='Categoría',
    )
    cantidad  = models.PositiveIntegerField(default=1, verbose_name='Cantidad')

    class Meta:
        verbose_name        = 'Libro'
        verbose_name_plural = 'Libros'
        ordering            = ['titulo']

    def __str__(self):
        return f'{self.titulo} — {self.autor}'

    def get_categoria_display_label(self):
        """Devuelve la etiqueta legible de la categoría."""
        return dict(self.CATEGORIAS).get(self.categoria, self.categoria)
