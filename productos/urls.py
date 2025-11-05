# productos/urls.py
# Este archivo define las "rutas" de tu aplicación
# Como el "plano de circulación" que indica qué página mostrar según la URL

from django.urls import path
from . import views

# app_name define el "namespace" para evitar conflictos con otras apps
# Es como ponerle apellido a las rutas: 'productos:lista_productos'
app_name = 'productos'

urlpatterns = [
    # =========================================================================
    # PÁGINA DE INICIO
    # =========================================================================
    # Ruta: http://localhost:8000/
    # Muestra la página principal con bienvenida y enlaces
    path('', views.index, name='index'),
    
    # =========================================================================
    # RUTAS DE PRODUCTOS (CRUD completo)
    # =========================================================================
    
    # LISTAR productos
    # Ruta: http://localhost:8000/productos/
    # Muestra tabla con todos los productos
    path('productos/', views.lista_productos, name='lista_productos'),
    
    # CREAR nuevo producto
    # Ruta: http://localhost:8000/productos/crear/
    # Muestra formulario para crear producto
    path('productos/crear/', views.crear_producto, name='crear_producto'),
    
    # BÚSQUEDA de productos
    # Ruta: http://localhost:8000/productos/buscar/?q=termo
    # IMPORTANTE: Esta ruta debe ir ANTES de 'productos/<int:id>/'
    # Si no, Django interpretaría 'buscar' como un ID
    path('productos/buscar/', views.buscar_productos, name='buscar_productos'),
    
    # VER detalle de un producto específico
    # Ruta: http://localhost:8000/productos/5/
    # <int:id> captura el número (5) y lo pasa como parámetro a la vista
    path('productos/<int:id>/', views.detalle_producto, name='detalle_producto'),
    
    # EDITAR producto existente
    # Ruta: http://localhost:8000/productos/5/editar/
    path('productos/<int:id>/editar/', views.editar_producto, name='editar_producto'),
    
    # ELIMINAR producto
    # Ruta: http://localhost:8000/productos/5/eliminar/
    # Muestra confirmación antes de eliminar
    path('productos/<int:id>/eliminar/', views.eliminar_producto, name='eliminar_producto'),
    
    # Productos por CATEGORÍA
    # Ruta: http://localhost:8000/productos/categoria/3/
    path('productos/categoria/<int:categoria_id>/', views.productos_por_categoria, name='productos_por_categoria'),
    
    # Productos por ETIQUETA
    # Ruta: http://localhost:8000/productos/etiqueta/2/
    path('productos/etiqueta/<int:etiqueta_id>/', views.productos_por_etiqueta, name='productos_por_etiqueta'),
    
    # =========================================================================
    # RUTAS DE CATEGORÍAS (CRUD completo)
    # =========================================================================
    
    # LISTAR categorías
    # Ruta: http://localhost:8000/categorias/
    path('categorias/', views.lista_categorias, name='lista_categorias'),
    
    # CREAR nueva categoría
    # Ruta: http://localhost:8000/categorias/crear/
    path('categorias/crear/', views.crear_categoria, name='crear_categoria'),
    
    # EDITAR categoría
    # Ruta: http://localhost:8000/categorias/3/editar/
    path('categorias/<int:id>/editar/', views.editar_categoria, name='editar_categoria'),
    
    # ELIMINAR categoría
    # Ruta: http://localhost:8000/categorias/3/eliminar/
    path('categorias/<int:id>/eliminar/', views.eliminar_categoria, name='eliminar_categoria'),
    
    # =========================================================================
    # RUTAS DE ETIQUETAS (CRUD completo)
    # =========================================================================
    
    # LISTAR etiquetas
    # Ruta: http://localhost:8000/etiquetas/
    path('etiquetas/', views.lista_etiquetas, name='lista_etiquetas'),
    
    # CREAR nueva etiqueta
    # Ruta: http://localhost:8000/etiquetas/crear/
    path('etiquetas/crear/', views.crear_etiqueta, name='crear_etiqueta'),
    
    # EDITAR etiqueta
    # Ruta: http://localhost:8000/etiquetas/2/editar/
    path('etiquetas/<int:id>/editar/', views.editar_etiqueta, name='editar_etiqueta'),
    
    # ELIMINAR etiqueta
    # Ruta: http://localhost:8000/etiquetas/2/eliminar/
    path('etiquetas/<int:id>/eliminar/', views.eliminar_etiqueta, name='eliminar_etiqueta'),
    
    # =========================================================================
    # CONSULTAS AVANZADAS (Demostración del ORM)
    # =========================================================================
    
    # NUEVA RUTA: Vista de consultas avanzadas
    # Ruta: http://localhost:8000/consultas-avanzadas/
    # Demuestra el uso de filter(), exclude(), anotaciones, agregaciones, etc.
    path('consultas-avanzadas/', views.consultas_avanzadas, name='consultas_avanzadas'),
]


# =============================================================================
# NOTAS IMPORTANTES SOBRE EL ORDEN DE LAS RUTAS
# =============================================================================
"""
El orden de las rutas ES IMPORTANTE en Django:
Django busca coincidencias de arriba hacia abajo y usa la PRIMERA que coincida.

❌ MAL (causaría problemas):
    path('productos/<int:id>/', ...),
    path('productos/buscar/', ...),  # Nunca se ejecutaría
    
✅ BIEN:
    path('productos/buscar/', ...),  # Más específica primero
    path('productos/<int:id>/', ...),  # Más genérica después

Regla general:
1. Rutas fijas (sin parámetros) van primero
2. Rutas con parámetros van después
3. De más específica a más genérica
"""