from django.db import models
import uuid


class URLRedirect(models.Model):
    """Modelo que almacena las redirecciones de URL."""
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    codigo = models.SlugField(max_length=50, unique=True, help_text="Código corto para la URL (ej: 'google')")
    url_origen = models.URLField(help_text="URL original que el usuario pega")
    url_destino = models.URLField(help_text="URL a donde se redirige")
    creado = models.DateTimeField(auto_now_add=True)
    activo = models.BooleanField(default=True)

    class Meta:
        verbose_name = "Redirección"
        verbose_name_plural = "Redirecciones"
        ordering = ['-creado']

    def __str__(self):
        return f"{self.codigo}: {self.url_origen} → {self.url_destino}"
