from django.shortcuts import render
from .models import Taller
from django.views.generic import ListView, DetailView, TemplateView
from django.contrib.auth.mixins import LoginRequiredMixin
from datetime import timedelta

# clase de inicio

class InicioView(TemplateView):
    template_name = 'inicio.html'

# clase de Nosotros
class NosotrosView(TemplateView):
    template_name = 'Nosotros.html'

# clase de política de privacidad
class Politica_PrivacidadView(TemplateView):
    template_name = 'Politica_Privacidad.html'


# Vista para listar los talleres
class TallerListView(LoginRequiredMixin,ListView):
    model = Taller
    template_name = 'taller/taller_list.html'
    context_object_name = 'talleres'  # Nombre del contexto que se pasará a la plantilla

    
class TallerDetailView(LoginRequiredMixin,DetailView):
    model = Taller
    template_name = 'taller/taller_detail.html'
    context_object_name = 'taller'
    # Definimos el contexto que se pasará a la plantilla

    # Esta funcion es para calcular la duracion del taller
    # y mostrarla en horas y minutos
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        duracion = self.object.duracion  

        if duracion:
            total_segundos = int(duracion.total_seconds())
            horas = total_segundos // 3600
            minutos = (total_segundos % 3600) // 60
        else:
            horas = minutos = None

        context['horas'] = horas
        context['minutos'] = minutos
        return context