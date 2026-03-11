from django.shortcuts import render, get_object_or_404, redirect
from django.http import HttpResponseRedirect
from .models import URLRedirect
from .forms import URLRedirectForm


def home(request):
    """Página principal: formulario para crear redirecciones + listado."""
    if request.method == 'POST':
        form = URLRedirectForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = URLRedirectForm()

    redirecciones = URLRedirect.objects.filter(activo=True)
    return render(request, 'redirects/home.html', {
        'form': form,
        'redirecciones': redirecciones,
    })


def redirigir(request, codigo):
    """Busca el código y redirige a la URL destino."""
    redireccion = get_object_or_404(URLRedirect, codigo=codigo, activo=True)
    return HttpResponseRedirect(redireccion.url_destino)


def eliminar(request, pk):
    """Desactiva una redirección."""
    if request.method == 'POST':
        redireccion = get_object_or_404(URLRedirect, pk=pk)
        redireccion.activo = False
        redireccion.save()
    return redirect('home')
