from django.shortcuts import render
from .models import Taller
from django.views.generic import ListView, DetailView, TemplateView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.http import JsonResponse
from datetime import timedelta
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, get_object_or_404
from .forms import ComentarioForm
from aplicaciones.users.models import Notificacion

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
    

# Vista para inscribirse en un taller
@login_required
def inscribirse_taller(request, pk):
    taller = get_object_or_404(Taller, pk=pk)
    usuario = request.user
    if taller not in usuario.talleres_inscritos.all():
        usuario.talleres_inscritos.add(taller)
        
    # Crear notificación
    Notificacion.objects.create(
        usuario=request.user,
        mensaje=f"Te has inscrito al taller: {taller.nombre}",
        enlace=f"/{taller.id}/detalles/"
    )
    return redirect('taller:taller_detail', pk=pk)


# Vista para comentar un taller
@login_required
def comentar_taller(request, pk):
    taller = get_object_or_404(Taller, pk=pk)
    if request.method == 'POST':
        form = ComentarioForm(request.POST)
        if form.is_valid():
            comentario = form.save(commit=False)
            comentario.usuario = request.user
            comentario.taller = taller
            comentario.save()

            # Recalcular promedio
            todos = taller.comentarios.all()
            promedio = sum(c.calificacion for c in todos) / todos.count()
            taller.calificacion_promedio = promedio
            taller.save()

            return redirect('taller:taller_detail', pk=pk)
    return redirect('taller:taller_detail', pk=pk)




# Vista para el calendario de talleres
class TallerCalendarioView(TemplateView):
    template_name = 'taller/calendario.html'

# funcion para obtener los eventos de los talleres en formato JSON
def eventos_talleres_json(request):
    eventos = []
    for taller in Taller.objects.all():
        eventos.append({
            'title': taller.nombre,
            'start': taller.fecha_inicio.isoformat(),
            'url': f'/{taller.id}/detalles/'
        })
    return JsonResponse(eventos, safe=False)


