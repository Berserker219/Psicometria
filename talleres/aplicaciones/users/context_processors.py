from .models import Notificacion

def notificaciones_context(request):
    if request.user.is_authenticated:
        todas = Notificacion.objects.filter(usuario=request.user).order_by('-fecha')
        notificaciones = todas[:5]  # ahora sí, ya recortado
        no_vistas = todas.filter(vista=False).count()  # filtras sobre el queryset completo
        return {
            'notificaciones': notificaciones,
            'notificaciones_no_vistas': no_vistas
        }
    return {}

