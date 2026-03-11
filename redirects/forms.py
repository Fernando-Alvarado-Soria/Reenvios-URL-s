from django import forms
from .models import URLRedirect


class URLRedirectForm(forms.ModelForm):
    class Meta:
        model = URLRedirect
        fields = ['codigo', 'url_origen', 'url_destino']
        widgets = {
            'codigo': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ej: mi-redireccion',
            }),
            'url_origen': forms.URLInput(attrs={
                'class': 'form-control',
                'placeholder': 'https://google.com',
            }),
            'url_destino': forms.URLInput(attrs={
                'class': 'form-control',
                'placeholder': 'https://facebook.com',
            }),
        }
