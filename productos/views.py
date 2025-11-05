# productos/views.py
# Las VISTAS son como los "controladores" que deciden qué mostrar
# Como el "capataz" que coordina qué hacer cuando alguien pide algo

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.db.models import Q, Count, Avg, Max, Min
from django.http import HttpResponse
from .models import Producto, Categoria, Etiqueta, DetalleProducto
from .forms import ProductoForm, CategoriaForm, EtiquetaForm, BuscarProductoForm

# =============================================================================
# VISTA: Página de Inicio
# =============================================================================
def index(request):
    """
    Página principal del sistema.
    Muestra estadísticas generales y acceso rápido a las secciones.
    """
    # Obtener estadísticas (como hacer un informe del proyecto)
    total_productos = Producto.objects.filter(activo=True).count()
    total_categorias = Categoria.objects.count()
    total_etiquetas = Etiqueta.objects.count()
    productos_sin_stock = Producto.objects.filter(stock=0, activo=True).count()
    
    # Productos destacados (los 6 más recientes)
    productos_recientes = Producto.objects.filter(activo=True).order_by('-fecha_creacion')[:6]
    
    # Preparar los datos para enviar a la plantilla
    context = {
        'total_productos': total_productos,
        'total_categorias': total_categorias,
        'total_etiquetas': total_etiquetas,
        'productos_sin_stock': productos_sin_stock,
        'productos_recientes': productos_recientes,
    }
    
    return render(request, 'index.html', context)


# =============================================================================
# VISTAS: PRODUCTOS (CRUD Completo)
# =============================================================================

def lista_productos(request):
    """
    Lista todos los productos con filtros opcionales.
    GET: Muestra la lista
    """
    # Obtener todos los productos activos
    productos = Producto.objects.filter(activo=True).select_related('categoria').prefetch_related('etiquetas')
    
    # Formulario de búsqueda
    form = BuscarProductoForm(request.GET)
    
    # Aplicar filtros si hay búsqueda
    if form.is_valid():
        query = form.cleaned_data.get('query')
        categoria = form.cleaned_data.get('categoria')
        precio_min = form.cleaned_data.get('precio_min')
        precio_max = form.cleaned_data.get('precio_max')
        
        # Filtrar por texto (nombre o descripción)
        if query:
            productos = productos.filter(
                Q(nombre__icontains=query) | 
                Q(descripcion__icontains=query)
            )
        
        # Filtrar por categoría
        if categoria:
            productos = productos.filter(categoria=categoria)
        
        # Filtrar por rango de precio
        if precio_min:
            productos = productos.filter(precio__gte=precio_min)
        if precio_max:
            productos = productos.filter(precio__lte=precio_max)
    
    # Ordenar por fecha de creación (más recientes primero)
    productos = productos.order_by('-fecha_creacion')
    
    context = {
        'productos': productos,
        'form': form,
        'total': productos.count()
    }
    
    return render(request, 'productos/lista.html', context)


def detalle_producto(request, id):
    """
    Muestra el detalle completo de un producto específico.
    GET: Muestra la información
    """
    # Obtener el producto o mostrar error 404 si no existe
    producto = get_object_or_404(Producto, id=id)
    
    # Obtener productos relacionados (misma categoría)
    productos_relacionados = Producto.objects.filter(
        categoria=producto.categoria,
        activo=True
    ).exclude(id=producto.id)[:4]
    
    context = {
        'producto': producto,
        'productos_relacionados': productos_relacionados
    }
    
    return render(request, 'productos/detalle.html', context)


def crear_producto(request):
    """
    Crea un nuevo producto.
    GET: Muestra el formulario vacío
    POST: Procesa y guarda el producto
    """
    if request.method == 'POST':
        # El usuario envió el formulario (POST)
        form = ProductoForm(request.POST, request.FILES)
        
        if form.is_valid():
            # Guardar el producto (el form ya maneja los detalles)
            producto = form.save()
            
            # Mensaje de éxito
            messages.success(request, f'✅ Producto "{producto.nombre}" creado exitosamente.')
            
            # Redirigir a la lista de productos
            return redirect('productos:lista_productos')
        else:
            # Si hay errores, mostrar mensaje
            messages.error(request, '❌ Por favor corrige los errores del formulario.')
    else:
        # Mostrar formulario vacío (GET)
        form = ProductoForm()
    
    context = {
        'form': form,
        'titulo': 'Crear Nuevo Producto',
        'boton': 'Crear Producto'
    }
    
    return render(request, 'productos/formulario.html', context)


def editar_producto(request, id):
    """
    Edita un producto existente.
    GET: Muestra el formulario con datos del producto
    POST: Actualiza el producto
    """
    # Obtener el producto a editar
    producto = get_object_or_404(Producto, id=id)
    
    if request.method == 'POST':
        # Procesar actualización
        form = ProductoForm(request.POST, request.FILES, instance=producto)
        
        if form.is_valid():
            producto = form.save()
            messages.success(request, f'✅ Producto "{producto.nombre}" actualizado exitosamente.')
            return redirect('productos:detalle_producto', id=producto.id)
        else:
            messages.error(request, '❌ Por favor corrige los errores del formulario.')
    else:
        # Mostrar formulario precargado
        form = ProductoForm(instance=producto)
    
    context = {
        'form': form,
        'producto': producto,
        'titulo': f'Editar: {producto.nombre}',
        'boton': 'Guardar Cambios'
    }
    
    return render(request, 'productos/formulario.html', context)


def eliminar_producto(request, id):
    """
    Elimina un producto (con confirmación).
    GET: Muestra página de confirmación
    POST: Elimina el producto
    """
    producto = get_object_or_404(Producto, id=id)
    
    if request.method == 'POST':
        # Confirmar eliminación
        nombre = producto.nombre
        producto.delete()
        messages.success(request, f'🗑️ Producto "{nombre}" eliminado exitosamente.')
        return redirect('productos:lista_productos')
    
    context = {
        'producto': producto
    }
    
    return render(request, 'productos/eliminar.html', context)


# =============================================================================
# VISTAS: CATEGORÍAS (CRUD Completo)
# =============================================================================

def lista_categorias(request):
    """
    Lista todas las categorías con contador de productos.
    """
    # Anotar cada categoría con el conteo de productos
    categorias = Categoria.objects.annotate(
        total_productos=Count('productos')
    ).order_by('nombre')
    
    context = {
        'categorias': categorias
    }
    
    return render(request, 'categorias/lista.html', context)


def crear_categoria(request):
    """
    Crea una nueva categoría.
    """
    if request.method == 'POST':
        form = CategoriaForm(request.POST)
        
        if form.is_valid():
            categoria = form.save()
            messages.success(request, f'✅ Categoría "{categoria.nombre}" creada exitosamente.')
            return redirect('productos:lista_categorias')
        else:
            messages.error(request, '❌ Por favor corrige los errores del formulario.')
    else:
        form = CategoriaForm()
    
    context = {
        'form': form,
        'titulo': 'Crear Nueva Categoría',
        'boton': 'Crear Categoría'
    }
    
    return render(request, 'categorias/formulario.html', context)


def editar_categoria(request, id):
    """
    Edita una categoría existente.
    """
    categoria = get_object_or_404(Categoria, id=id)
    
    if request.method == 'POST':
        form = CategoriaForm(request.POST, instance=categoria)
        
        if form.is_valid():
            categoria = form.save()
            messages.success(request, f'✅ Categoría "{categoria.nombre}" actualizada exitosamente.')
            return redirect('productos:lista_categorias')
        else:
            messages.error(request, '❌ Por favor corrige los errores del formulario.')
    else:
        form = CategoriaForm(instance=categoria)
    
    context = {
        'form': form,
        'categoria': categoria,
        'titulo': f'Editar: {categoria.nombre}',
        'boton': 'Guardar Cambios'
    }
    
    return render(request, 'categorias/formulario.html', context)


def eliminar_categoria(request, id):
    """
    Elimina una categoría (solo si no tiene productos).
    """
    categoria = get_object_or_404(Categoria, id=id)
    
    # Verificar si tiene productos
    if categoria.productos.exists():
        messages.error(request, f'❌ No se puede eliminar "{categoria.nombre}" porque tiene {categoria.productos.count()} producto(s) asociado(s).')
        return redirect('productos:lista_categorias')
    
    if request.method == 'POST':
        nombre = categoria.nombre
        categoria.delete()
        messages.success(request, f'🗑️ Categoría "{nombre}" eliminada exitosamente.')
        return redirect('productos:lista_categorias')
    
    context = {
        'categoria': categoria
    }
    
    return render(request, 'categorias/eliminar.html', context)


# =============================================================================
# VISTAS: ETIQUETAS (CRUD Completo)
# =============================================================================

def lista_etiquetas(request):
    """
    Lista todas las etiquetas con contador de productos.
    """
    etiquetas = Etiqueta.objects.annotate(
        total_productos=Count('productos')
    ).order_by('nombre')
    
    context = {
        'etiquetas': etiquetas
    }
    
    return render(request, 'etiquetas/lista.html', context)


def crear_etiqueta(request):
    """
    Crea una nueva etiqueta.
    """
    if request.method == 'POST':
        form = EtiquetaForm(request.POST)
        
        if form.is_valid():
            etiqueta = form.save()
            messages.success(request, f'✅ Etiqueta "{etiqueta.nombre}" creada exitosamente.')
            return redirect('productos:lista_etiquetas')
        else:
            messages.error(request, '❌ Por favor corrige los errores del formulario.')
    else:
        form = EtiquetaForm()
    
    context = {
        'form': form,
        'titulo': 'Crear Nueva Etiqueta',
        'boton': 'Crear Etiqueta'
    }
    
    return render(request, 'etiquetas/formulario.html', context)


def editar_etiqueta(request, id):
    """
    Edita una etiqueta existente.
    """
    etiqueta = get_object_or_404(Etiqueta, id=id)
    
    if request.method == 'POST':
        form = EtiquetaForm(request.POST, instance=etiqueta)
        
        if form.is_valid():
            etiqueta = form.save()
            messages.success(request, f'✅ Etiqueta "{etiqueta.nombre}" actualizada exitosamente.')
            return redirect('productos:lista_etiquetas')
        else:
            messages.error(request, '❌ Por favor corrige los errores del formulario.')
    else:
        form = EtiquetaForm(instance=etiqueta)
    
    context = {
        'form': form,
        'etiqueta': etiqueta,
        'titulo': f'Editar: {etiqueta.nombre}',
        'boton': 'Guardar Cambios'
    }
    
    return render(request, 'etiquetas/formulario.html', context)


def eliminar_etiqueta(request, id):
    """
    Elimina una etiqueta.
    """
    etiqueta = get_object_or_404(Etiqueta, id=id)
    
    if request.method == 'POST':
        nombre = etiqueta.nombre
        etiqueta.delete()
        messages.success(request, f'🗑️ Etiqueta "{nombre}" eliminada exitosamente.')
        return redirect('productos:lista_etiquetas')
    
    context = {
        'etiqueta': etiqueta
    }
    
    return render(request, 'etiquetas/eliminar.html', context)


# =============================================================================
# VISTAS: BÚSQUEDA Y FILTROS AVANZADOS
# =============================================================================

def buscar_productos(request):
    """
    Búsqueda avanzada de productos.
    """
    form = BuscarProductoForm(request.GET)
    productos = Producto.objects.filter(activo=True)
    
    if form.is_valid():
        query = form.cleaned_data.get('query')
        if query:
            productos = productos.filter(
                Q(nombre__icontains=query) | 
                Q(descripcion__icontains=query)
            )
    
    context = {
        'form': form,
        'productos': productos,
        'query': request.GET.get('query', '')
    }
    
    return render(request, 'productos/buscar.html', context)


def productos_por_categoria(request, categoria_id):
    """
    Muestra productos de una categoría específica.
    """
    categoria = get_object_or_404(Categoria, id=categoria_id)
    productos = Producto.objects.filter(categoria=categoria, activo=True)
    
    context = {
        'categoria': categoria,
        'productos': productos
    }
    
    return render(request, 'productos/por_categoria.html', context)


def productos_por_etiqueta(request, etiqueta_id):
    """
    Muestra productos con una etiqueta específica.
    """
    etiqueta = get_object_or_404(Etiqueta, id=etiqueta_id)
    productos = Producto.objects.filter(etiquetas=etiqueta, activo=True)
    
    context = {
        'etiqueta': etiqueta,
        'productos': productos
    }
    
    return render(request, 'productos/por_etiqueta.html', context)


# =============================================================================
# VISTA: CONSULTAS AVANZADAS (Demostración ORM)
# =============================================================================

def consultas_avanzadas(request):
    """
    Vista para demostrar consultas avanzadas del ORM de Django.
    Muestra ejemplos de filter(), exclude(), anotaciones y agregaciones.
    """
    from . import queries
    
    # Ejecutar diferentes tipos de consultas
    context = {
        # FILTER - Consultas básicas
        'productos_activos': queries.productos_activos()[:10],
        'productos_sin_stock': queries.productos_sin_stock(),
        'productos_stock_bajo': queries.productos_con_stock_bajo(10),
        
        # EXCLUDE - Consultas de exclusión
        'productos_precio_bajo': queries.productos_excluir_precio_alto(50000)[:10],
        
        # ANOTACIONES - Conteos y agregaciones por grupo
        'categorias_stats': queries.categorias_con_conteo_productos(),
        'productos_multi_etiquetas': queries.productos_multiples_etiquetas(2)[:10],
        
        # AGREGACIONES - Estadísticas generales
        'estadisticas': queries.estadisticas_generales(),
        'categorias_con_stats': queries.categorias_con_estadisticas(),
        
        # OPTIMIZADAS - Con select_related y prefetch_related
        'productos_optimizados': queries.productos_optimizado()[:10],
    }
    
    return render(request, 'productos/consultas_avanzadas.html', context)