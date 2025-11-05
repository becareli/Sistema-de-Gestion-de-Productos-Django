# productos/queries.py
# Consultas avanzadas con el ORM de Django
# Ejemplos prácticos de filter(), exclude(), anotaciones y agregaciones

from django.db.models import Q, Count, Avg, Max, Min, Sum, F
from decimal import Decimal
from .models import Producto, Categoria, Etiqueta, DetalleProducto


# =============================================================================
# CONSULTAS BÁSICAS CON FILTER()
# =============================================================================

def productos_activos():
    """
    Obtener todos los productos activos.
    filter() es como WHERE en SQL.
    """
    return Producto.objects.filter(activo=True)


def productos_por_categoria(nombre_categoria):
    """
    Buscar productos de una categoría específica.
    Uso de __ para navegar relaciones (categoria__nombre).
    """
    return Producto.objects.filter(categoria__nombre=nombre_categoria)


def productos_por_rango_precio(precio_min, precio_max):
    """
    Productos con precio entre un rango.
    Uso de __gte (greater than or equal) y __lte (less than or equal).
    """
    return Producto.objects.filter(
        precio__gte=precio_min,
        precio__lte=precio_max
    )


def productos_sin_stock():
    """
    Productos sin stock disponible.
    """
    return Producto.objects.filter(stock=0, activo=True)


def productos_con_stock_bajo(umbral=10):
    """
    Productos con stock menor al umbral especificado.
    """
    return Producto.objects.filter(
        stock__lt=umbral,
        stock__gt=0,
        activo=True
    )


# =============================================================================
# CONSULTAS CON EXCLUDE()
# =============================================================================

def productos_sin_categoria_especifica(categoria_nombre):
    """
    Todos los productos EXCEPTO los de una categoría específica.
    exclude() es lo opuesto a filter().
    """
    return Producto.objects.exclude(categoria__nombre=categoria_nombre)


def productos_activos_sin_etiquetas():
    """
    Productos activos que NO tienen etiquetas asignadas.
    """
    return Producto.objects.filter(activo=True).exclude(etiquetas__isnull=False)


def productos_excluir_precio_alto(precio_limite=100000):
    """
    Productos con precio menor al límite (excluyendo los caros).
    """
    return Producto.objects.exclude(precio__gte=precio_limite)


# =============================================================================
# BÚSQUEDAS CON Q (Queries complejas)
# =============================================================================

def buscar_productos(query):
    """
    Búsqueda avanzada en nombre O descripción.
    Q permite hacer OR en las consultas.
    """
    return Producto.objects.filter(
        Q(nombre__icontains=query) | 
        Q(descripcion__icontains=query)
    )


def productos_caros_o_sin_stock():
    """
    Productos que son caros (>50000) O que no tienen stock.
    Combinando múltiples condiciones con Q.
    """
    return Producto.objects.filter(
        Q(precio__gt=50000) | Q(stock=0)
    )


def productos_filtro_complejo(categoria, precio_min, tiene_etiquetas=True):
    """
    Filtro complejo combinando AND y OR.
    """
    query = Q(categoria__nombre=categoria) & Q(precio__gte=precio_min)
    
    if tiene_etiquetas:
        query &= Q(etiquetas__isnull=False)
    
    return Producto.objects.filter(query).distinct()


# =============================================================================
# ANOTACIONES (Agregando campos calculados)
# =============================================================================

def categorias_con_conteo_productos():
    """
    Lista de categorías con el conteo de productos que tienen.
    annotate() agrega un campo calculado a cada objeto.
    """
    return Categoria.objects.annotate(
        total_productos=Count('productos')
    ).order_by('-total_productos')


def productos_con_conteo_etiquetas():
    """
    Productos con el número de etiquetas que tienen.
    """
    return Producto.objects.annotate(
        num_etiquetas=Count('etiquetas')
    ).order_by('-num_etiquetas')


def categorias_con_estadisticas():
    """
    Categorías con estadísticas de precios de sus productos.
    Múltiples agregaciones en una sola consulta.
    """
    return Categoria.objects.annotate(
        total_productos=Count('productos'),
        precio_promedio=Avg('productos__precio'),
        precio_minimo=Min('productos__precio'),
        precio_maximo=Max('productos__precio'),
        stock_total=Sum('productos__stock')
    ).filter(total_productos__gt=0)


# =============================================================================
# AGREGACIONES (Cálculos sobre conjuntos)
# =============================================================================

def estadisticas_generales():
    """
    Estadísticas generales de todos los productos.
    aggregate() retorna un diccionario con los valores calculados.
    """
    from django.db.models import Avg, Max, Min, Sum, Count
    
    stats = Producto.objects.aggregate(
        total_productos=Count('id'),
        precio_promedio=Avg('precio'),
        precio_minimo=Min('precio'),
        precio_maximo=Max('precio'),
        stock_total=Sum('stock')
    )
    
    return stats


def estadisticas_por_categoria(categoria_nombre):
    """
    Estadísticas de productos de una categoría específica.
    """
    return Producto.objects.filter(
        categoria__nombre=categoria_nombre
    ).aggregate(
        total=Count('id'),
        promedio=Avg('precio'),
        minimo=Min('precio'),
        maximo=Max('precio')
    )


# =============================================================================
# EXPRESIONES F (Referencias a campos del mismo modelo)
# =============================================================================

def productos_precio_mayor_que_stock():
    """
    Productos donde el precio es mayor que el stock (comparación de campos).
    F() permite comparar campos del mismo registro.
    """
    return Producto.objects.filter(precio__gt=F('stock'))


def aumentar_precios_porcentaje(categoria_nombre, porcentaje):
    """
    Aumentar el precio de todos los productos de una categoría.
    F() también se usa para operaciones aritméticas.
    IMPORTANTE: Esto MODIFICA la base de datos.
    """
    factor = Decimal(1 + porcentaje / 100)
    return Producto.objects.filter(
        categoria__nombre=categoria_nombre
    ).update(
        precio=F('precio') * factor
    )


# =============================================================================
# CONSULTAS CON RELACIONES
# =============================================================================

def productos_con_detalles():
    """
    Productos que tienen detalles técnicos registrados.
    """
    return Producto.objects.filter(detalles__isnull=False).select_related('detalles')


def productos_multiples_etiquetas(minimo=2):
    """
    Productos con múltiples etiquetas (al menos 'minimo').
    """
    return Producto.objects.annotate(
        num_etiquetas=Count('etiquetas')
    ).filter(num_etiquetas__gte=minimo)


def categorias_con_mas_productos(limite=5):
    """
    Las categorías con más productos (top N).
    """
    return Categoria.objects.annotate(
        total=Count('productos')
    ).order_by('-total')[:limite]


# =============================================================================
# CONSULTAS COMBINADAS (Optimización)
# =============================================================================

def productos_optimizado():
    """
    Obtener productos con sus relaciones en una sola consulta.
    select_related() para ForeignKey y OneToOne (JOIN)
    prefetch_related() para ManyToMany (consultas separadas optimizadas)
    """
    return Producto.objects.select_related(
        'categoria',
        'detalles'
    ).prefetch_related(
        'etiquetas'
    ).filter(activo=True)


# =============================================================================
# CONSULTAS CON VALORES ESPECÍFICOS
# =============================================================================

def nombres_productos():
    """
    Solo los nombres de productos (no objetos completos).
    values_list() retorna tuplas con los campos solicitados.
    """
    return Producto.objects.values_list('nombre', flat=True)


def productos_con_campos_especificos():
    """
    Solo algunos campos de los productos.
    values() retorna diccionarios.
    """
    return Producto.objects.values('id', 'nombre', 'precio', 'categoria__nombre')


# =============================================================================
# CONSULTAS RAW (SQL Personalizado)
# =============================================================================

def productos_sql_personalizado():
    """
    Consulta SQL personalizada usando raw().
    IMPORTANTE: Usar solo cuando el ORM no sea suficiente.
    """
    query = """
        SELECT p.*, c.nombre as categoria_nombre
        FROM productos p
        INNER JOIN categorias c ON p.categoria_id = c.id
        WHERE p.activo = 1 AND p.precio > 10000
        ORDER BY p.precio DESC
    """
    return Producto.objects.raw(query)


def estadisticas_sql_compleja():
    """
    Consulta SQL compleja que sería difícil con el ORM.
    """
    from django.db import connection
    
    query = """
        SELECT 
            c.nombre as categoria,
            COUNT(p.id) as total_productos,
            AVG(p.precio) as precio_promedio,
            SUM(p.stock) as stock_total
        FROM categorias c
        LEFT JOIN productos p ON c.id = p.categoria_id
        WHERE p.activo = 1
        GROUP BY c.id, c.nombre
        HAVING COUNT(p.id) > 0
        ORDER BY total_productos DESC
    """
    
    with connection.cursor() as cursor:
        cursor.execute(query)
        columns = [col[0] for col in cursor.description]
        return [
            dict(zip(columns, row))
            for row in cursor.fetchall()
        ]


# =============================================================================
# FUNCIONES AUXILIARES PARA DEMOSTRACIÓN
# =============================================================================

def imprimir_resultados(queryset, titulo):
    """
    Función auxiliar para imprimir resultados de consultas.
    Útil para debugging y pruebas.
    """
    print(f"\n{'='*50}")
    print(f"  {titulo}")
    print(f"{'='*50}")
    
    if not queryset:
        print("  No hay resultados")
        return
    
    for item in queryset:
        if hasattr(item, '__dict__'):
            print(f"  - {item}")
        else:
            print(f"  - {item}")
    
    print(f"  Total: {len(list(queryset))}")


def ejecutar_ejemplos():
    """
    Ejecuta varios ejemplos de consultas para demostración.
    Puedes ejecutar esto desde el shell de Django:
    python manage.py shell
    >>> from productos.queries import ejecutar_ejemplos
    >>> ejecutar_ejemplos()
    """
    print("\n🔍 EJEMPLOS DE CONSULTAS AVANZADAS CON EL ORM DE DJANGO\n")
    
    # Filter
    imprimir_resultados(
        productos_activos()[:5],
        "Productos Activos (primeros 5)"
    )
    
    # Exclude
    imprimir_resultados(
        productos_sin_stock(),
        "Productos Sin Stock"
    )
    
    # Anotaciones
    imprimir_resultados(
        categorias_con_conteo_productos(),
        "Categorías con Conteo de Productos"
    )
    
    # Agregaciones
    print("\n" + "="*50)
    print("  Estadísticas Generales")
    print("="*50)
    stats = estadisticas_generales()
    for key, value in stats.items():
        print(f"  {key}: {value}")
    
    print("\n✅ Ejemplos ejecutados correctamente\n")