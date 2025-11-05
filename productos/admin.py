# productos/admin.py
# El panel de administración es como tu "oficina de control" del proyecto
# Desde aquí puedes gestionar todo visualmente sin tocar código

from django.contrib import admin
from django.utils.html import format_html
from .models import Categoria, Etiqueta, DetalleProducto, Producto

# =============================================================================
# ADMIN: Categoría
# =============================================================================
@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    """
    Configuración del panel de administración para Categorías.
    Esto define cómo se verán y gestionarán las categorías en el admin.
    """
    # Campos que se muestran en la lista principal
    list_display = ['nombre', 'cantidad_productos', 'fecha_creacion', 'fecha_modificacion']
    
    # Campos por los que se puede buscar
    search_fields = ['nombre', 'descripcion']
    
    # Filtros laterales
    list_filter = ['fecha_creacion']
    
    # Campos de solo lectura (no se pueden editar)
    readonly_fields = ['fecha_creacion', 'fecha_modificacion']
    
    # Organización de campos en el formulario de edición
    fieldsets = (
        ('Información Básica', {
            'fields': ('nombre', 'descripcion')
        }),
        ('Auditoría', {
            'fields': ('fecha_creacion', 'fecha_modificacion'),
            'classes': ('collapse',),  # Sección colapsable
        }),
    )


# =============================================================================
# ADMIN: Etiqueta
# =============================================================================
@admin.register(Etiqueta)
class EtiquetaAdmin(admin.ModelAdmin):
    """
    Configuración para gestionar Etiquetas.
    """
    list_display = ['nombre', 'color', 'vista_previa_color']
    search_fields = ['nombre']
    list_editable = ['color']  # Permite editar el color directamente desde la lista
    
    def vista_previa_color(self, obj):
        """
        Muestra una vista previa del color en el admin.
        Usando HTML con estilos inline (como poner un swatch de color).
        """
        return format_html(
            '<div style="width:30px; height:30px; background-color:{}; border:1px solid #ccc; border-radius:4px;"></div>',
            obj.color
        )
    
    vista_previa_color.short_description = 'Vista Previa'


# =============================================================================
# ADMIN: DetalleProducto
# =============================================================================
@admin.register(DetalleProducto)
class DetalleProductoAdmin(admin.ModelAdmin):
    """
    Administración de detalles de productos como modelo independiente.
    """
    list_display = ['id', 'largo', 'ancho', 'alto', 'peso', 'material', 'origen']
    search_fields = ['material', 'origen']
    list_filter = ['material', 'origen']
    
    fieldsets = (
        ('Dimensiones', {
            'fields': ('largo', 'ancho', 'alto')
        }),
        ('Otros Detalles', {
            'fields': ('peso', 'material', 'origen')
        }),
    )


# =============================================================================
# ADMIN: Producto (Modelo Principal)
# =============================================================================
@admin.register(Producto)
class ProductoAdmin(admin.ModelAdmin):
    """
    Panel principal para gestionar Productos.
    Aquí integramos todo: categorías, etiquetas y detalles.
    """
    # Campos en la lista principal
    list_display = [
        'nombre',
        'precio_formateado',
        'categoria',
        'stock',
        'tiene_stock',
        'activo',
        'fecha_creacion'
    ]
    
    # Campos que se pueden buscar
    search_fields = ['nombre', 'descripcion', 'categoria__nombre']
    
    # Filtros laterales
    list_filter = [
        'activo',
        'categoria',
        'etiquetas',
        'fecha_creacion',
    ]
    
    # Campos editables directamente en la lista
    list_editable = ['activo', 'stock']
    
    # Campos de solo lectura
    readonly_fields = ['fecha_creacion', 'fecha_modificacion', 'precio_formateado']
    
    # Filtro horizontal para las etiquetas (más cómodo para relaciones ManyToMany)
    filter_horizontal = ['etiquetas']
    
    # NO incluimos inline porque la relación OneToOne está al revés
    # El campo 'detalles' se maneja manualmente en el formulario
    
    # Organización del formulario
    fieldsets = (
        ('Información Básica', {
            'fields': ('nombre', 'descripcion', 'imagen')
        }),
        ('Precio e Inventario', {
            'fields': ('precio', 'precio_formateado', 'stock', 'activo')
        }),
        ('Categorización', {
            'fields': ('categoria', 'etiquetas')
        }),
        ('Detalles Técnicos', {
            'fields': ('detalles',),
            'description': 'Selecciona o crea los detalles del producto desde la sección "Detalles de Productos"'
        }),
        ('Auditoría', {
            'fields': ('fecha_creacion', 'fecha_modificacion'),
            'classes': ('collapse',),
        }),
    )
    
    # Configuración de la paginación
    list_per_page = 20  # Mostrar 20 productos por página
    
    # Acciones personalizadas
    actions = ['activar_productos', 'desactivar_productos']
    
    def activar_productos(self, request, queryset):
        """
        Acción personalizada: activar productos seleccionados.
        """
        actualizados = queryset.update(activo=True)
        self.message_user(request, f'{actualizados} producto(s) activado(s).')
    activar_productos.short_description = "Activar productos seleccionados"
    
    def desactivar_productos(self, request, queryset):
        """
        Acción personalizada: desactivar productos seleccionados.
        """
        actualizados = queryset.update(activo=False)
        self.message_user(request, f'{actualizados} producto(s) desactivado(s).')
    desactivar_productos.short_description = "Desactivar productos seleccionados"


# =============================================================================
# PERSONALIZACIÓN DEL ADMIN
# =============================================================================
# Cambiar los textos del sitio de administración
admin.site.site_header = "Gestión de Productos - Panel de Administración"
admin.site.site_title = "Admin Productos"
admin.site.index_title = "Bienvenido al Panel de Control"