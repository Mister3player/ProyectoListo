# django_project/urls.py (Principal)

from django.contrib import admin
from django.urls import path, include
# Importamos settings y static para servir las imágenes en desarrollo
from django.conf import settings
from django.conf.urls.static import static 

urlpatterns = [
    path("admin/", admin.site.urls),
    # Incluye las URLs de tu aplicación 'products'
    # path('', include('products.urls')) mapea la raíz (/) a tu app 'products'
    path('', include('products.urls')), 
    
    # Si tu app 'pages' tiene rutas que no son home, se incluirían aquí también:
    # path('', include('pages.urls')),
]

# Configuración para servir archivos multimedia (imágenes) SOLO en modo DEBUG
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)