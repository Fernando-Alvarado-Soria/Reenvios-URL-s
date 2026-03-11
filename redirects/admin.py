from django.contrib import admin
from .models import URLRedirect


@admin.register(URLRedirect)
class URLRedirectAdmin(admin.ModelAdmin):
    list_display = ('codigo', 'url_origen', 'url_destino', 'activo', 'creado')
    list_filter = ('activo',)
    search_fields = ('codigo', 'url_origen', 'url_destino')
