from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('aplicaciones.taller.urls')),
    path('usuarios/', include('aplicaciones.users.urls')),
    path('maestros/', include('aplicaciones.maestros.urls')),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
