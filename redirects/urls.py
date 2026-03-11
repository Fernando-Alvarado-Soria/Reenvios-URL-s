from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('eliminar/<uuid:pk>/', views.eliminar, name='eliminar'),
    path('<slug:codigo>/', views.redirigir, name='redirigir'),
]
