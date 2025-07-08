from django.contrib import admin
from django.urls import path, include
from . import views
app_name = 'maestros'

urlpatterns = [
    path('<int:pk>/Maestro/', views.MaestroDetailView.as_view(), name='maestro_detalle'),
]
