from django.contrib import admin
from django.urls import path, include
from . import views

app_name = 'taller'

urlpatterns = [
    path('', views.InicioView.as_view(), name='inicio'),
    path('talleres/', views.TallerListView.as_view(), name='taller_list'),
    path('nosotros/', views.NosotrosView.as_view(), name='nosotros'),
    path('politica-privacidad/', views.Politica_PrivacidadView.as_view(), name='Politica_Privacidad'),
    path('<int:pk>/detalles/', views.TallerDetailView.as_view(), name='taller_detail'),
    path('<int:pk>/inscribirse/', views.inscribirse_taller, name='taller_inscribirse'),
    path('<int:pk>/comentar/', views.comentar_taller, name='taller_comentar'),
    path('eventos-json/', views.eventos_talleres_json, name='eventos-json'),
    path('calendario/', views.TallerCalendarioView.as_view(), name='calendario'),
] 
