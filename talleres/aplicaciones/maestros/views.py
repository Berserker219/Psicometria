from django.shortcuts import render
from .models import Maestro
from django.views.generic import DetailView
from django.contrib.auth.mixins import LoginRequiredMixin

class MaestroDetailView(LoginRequiredMixin, DetailView):
    model = Maestro
    template_name = 'maestro/detalle_maestro.html'
    context_object_name = 'maestro'
