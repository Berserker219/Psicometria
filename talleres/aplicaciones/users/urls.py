from django.urls import path
from .views import RegisterView, LoginView, LogoutView, ProfileView
from . import views

app_name = 'users'

urlpatterns = [
    path('register/', RegisterView.as_view(), name='register'),
    path('login/', LoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),
    path('profile/', ProfileView.as_view(), name='profile'),
    path('notificaciones/', views.NotificacionListView.as_view(), name='listado_notificaciones'),
    path('notificaciones-contador/', views.notificaciones_contador, name='notificaciones_contador'),
    path('notificaciones-marcar/', views.marcar_notificaciones_vistas, name='marcar_notificaciones_vistas'),

]