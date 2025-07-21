from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import CreateView, FormView, RedirectView, TemplateView, ListView
from django.contrib.auth import login,logout,authenticate
from django.contrib.auth.mixins import LoginRequiredMixin
from .models import Notificacion
from django.http import JsonResponse

# Formularios
from .forms import CustomUserCreationForm, LoginForm


# clase para registrar un usuario
class RegisterView(CreateView):
    form_class = CustomUserCreationForm
    template_name = 'users/register.html'
    success_url =reverse_lazy('taller:inicio')

    def form_valid(self, form):
        response = super().form_valid(form)
        user = self.object
        login(self.request, user)
        return response
    

# clase para iniciar sesión
class LoginView(FormView):
    form_class = LoginForm
    template_name = 'users/login.html'
    success_url = reverse_lazy('taller:inicio')

    def form_valid(self, form):
        username = form.cleaned_data['username']
        password = form.cleaned_data['password']
        user = authenticate(self.request, username=username, password = password)
        if user is not None:
            login(self.request, user)
        return super().form_valid(form)
    

# clase para cerrar sesión
class LogoutView(RedirectView):
    url= reverse_lazy('taller:inicio')
    redirect_authenticated_user = True
    
    def get(self, request, *args, **kwargs):
        logout(request)
        return super().get(request, *args, **kwargs)
    
# clase para ver el perfil del usuario
class ProfileView(LoginRequiredMixin,TemplateView):
    template_name = "users/detalle_perfil.html"
    login_url = reverse_lazy('users:login')



# clase para ver las notificaciones del usuario *
class NotificacionListView(ListView):
    model = Notificacion
    template_name = 'users/notificaciones.html'
    context_object_name = 'notificaciones'

    def get_queryset(self):
        return Notificacion.objects.filter(usuario=self.request.user).order_by('-fecha')


def notificaciones_contador(request):
    if request.user.is_authenticated:
        cantidad = Notificacion.objects.filter(usuario=request.user, vista=False).count()
        return JsonResponse({'no_vistas': cantidad})
    return JsonResponse({'no_vistas': 0})

# Función para marcar notificaciones como vistas
def marcar_notificaciones_vistas(request):
    if request.user.is_authenticated:
        Notificacion.objects.filter(usuario=request.user, vista=False).update(vista=True)
        return JsonResponse({'status': 'ok'})
    return JsonResponse({'status': 'not-authenticated'})

