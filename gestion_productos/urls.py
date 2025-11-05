# gestion_productos/urls.py
# Este es el archivo de rutas PRINCIPAL del proyecto
# Como el "índice general" que apunta a cada sección

from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    # =========================================================================
    # ADMIN de Django
    # =========================================================================
    # Ruta: http://localhost:8000/admin/
    # Panel de administración completo
    path('admin/', admin.site.urls),
    
    # =========================================================================
    # INCLUIR todas las rutas de la app 'productos'
    # =========================================================================
    # El '' significa que las rutas de productos empiezan desde la raíz
    # Si pusieras 'tienda/', las rutas serían: http://localhost:8000/tienda/productos/
    # Con '', las rutas son: http://localhost:8000/productos/
    path('', include('productos.urls')),
    
    # ALTERNATIVA si quieres un prefijo:
    # path('tienda/', include('productos.urls')),
    # Entonces: http://localhost:8000/tienda/productos/
]

# =============================================================================
# SERVIR ARCHIVOS MULTIMEDIA en desarrollo
# =============================================================================
# En producción esto NO se usa, se configura en el servidor web (Apache/Nginx)
if settings.DEBUG:
    # Servir archivos subidos (imágenes de productos, etc.)
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    # Servir archivos estáticos (CSS, JS, imágenes del diseño)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATICFILES_DIRS[0] if settings.STATICFILES_DIRS else None)


# =============================================================================
# EXPLICACIÓN DEL FLUJO DE RUTAS
# =============================================================================
"""
Cuando un usuario visita: http://localhost:8000/productos/5/

1. Django recibe la petición
2. Busca en gestion_productos/urls.py
3. Encuentra: path('', include('productos.urls'))
4. Delega la búsqueda a productos/urls.py
5. En productos/urls.py encuentra: path('productos/<int:id>/', views.detalle_producto)
6. Llama a la función views.detalle_producto(request, id=5)
7. La vista procesa y retorna el HTML

Es como:
- gestion_productos/urls.py = Recepción del edificio
- productos/urls.py = Directorio de pisos y oficinas
- views.py = Las oficinas específicas donde se trabaja
"""