
# productos/models.py
# Los modelos son como los planos arquitectónicos de tu base de datos
# Cada clase representa una tabla en MySQL

from django.db import models
from django.core.validators import MinValueValidator
from decimal import Decimal

# =============================================================================
# MODELO: Categoría
# =============================================================================
# Como las "categorías de espacios" en arquitectura: residencial, comercial, etc.
class Categoria(models.Model):
    """
    Representa una categoría de productos.
    Ejemplo: Electrónica, Ropa, Alimentos, etc.
    """
    nombre = models.CharField(
        max_length=100,
        unique=True,  # No puede haber dos categorías con el mismo nombre
        verbose_name="Nombre de la Categoría",
        help_text="Ingrese el nombre de la categoría (máx. 100 caracteres)"
    )
    
    descripcion = models.TextField(
        blank=True,  # Este campo es opcional (puede estar vacío)
        null=True,   # Puede ser NULL en la base de datos
        verbose_name="Descripción",
        help_text="Descripción opcional de la categoría"
    )
    
    # Campos de auditoría (saber cuándo se creó/modificó)
    fecha_creacion = models.DateTimeField(
        auto_now_add=True,  # Se establece automáticamente al crear
        verbose_name="Fecha de Creación"
    )
    
    fecha_modificacion = models.DateTimeField(
        auto_now=True,  # Se actualiza automáticamente al modificar
        verbose_name="Última Modificación"
    )
    
    class Meta:
        verbose_name = "Categoría"  # Nombre en singular
        verbose_name_plural = "Categorías"  # Nombre en plural
        ordering = ['nombre']  # Ordenar alfabéticamente por nombre
        db_table = 'categorias'  # Nombre de la tabla en MySQL
    
    def __str__(self):
        """
        Representación en texto del objeto.
        Como poner una etiqueta legible al plano.
        """
        return self.nombre
    
    def cantidad_productos(self):
        """
        Método personalizado: cuenta cuántos productos tiene esta categoría.
        """
        return self.productos.count()  # 'productos' es el nombre de la relación inversa


# =============================================================================
# MODELO: Etiqueta
# =============================================================================
# Como las "características" de un espacio: luminoso, amplio, moderno, etc.
class Etiqueta(models.Model):
    """
    Representa etiquetas que pueden asociarse a múltiples productos.
    Ejemplo: "Nuevo", "Oferta", "Destacado", "Ecológico", etc.
    """
    nombre = models.CharField(
        max_length=50,
        unique=True,
        verbose_name="Nombre de la Etiqueta",
        help_text="Etiqueta descriptiva (máx. 50 caracteres)"
    )
    
    color = models.CharField(
        max_length=7,
        default='#007bff',  # Color azul por defecto (formato hexadecimal)
        verbose_name="Color",
        help_text="Color en formato hexadecimal (ej: #FF5733)"
    )
    
    class Meta:
        verbose_name = "Etiqueta"
        verbose_name_plural = "Etiquetas"
        ordering = ['nombre']
        db_table = 'etiquetas'
    
    def __str__(self):
        return self.nombre


# =============================================================================
# MODELO: DetalleProducto (Relación Uno a Uno)
# =============================================================================
# Como las "especificaciones técnicas" de cada espacio arquitectónico
class DetalleProducto(models.Model):
    """
    Detalles adicionales de un producto (dimensiones, peso, etc.).
    Cada producto tiene UN SOLO conjunto de detalles.
    Relación UNO a UNO con Producto.
    """
    # NOTA: El producto se conectará desde el modelo Producto, no aquí
    # Esto permite que DetalleProducto exista antes que Producto en el código
    
    # Dimensiones (como en planos arquitectónicos)
    largo = models.DecimalField(
        max_digits=10,
        decimal_places=2,  # 2 decimales: 25.50 cm
        null=True,
        blank=True,
        validators=[MinValueValidator(Decimal('0.01'))],
        verbose_name="Largo (cm)",
        help_text="Largo del producto en centímetros"
    )
    
    ancho = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        null=True,
        blank=True,
        validators=[MinValueValidator(Decimal('0.01'))],
        verbose_name="Ancho (cm)",
        help_text="Ancho del producto en centímetros"
    )
    
    alto = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        null=True,
        blank=True,
        validators=[MinValueValidator(Decimal('0.01'))],
        verbose_name="Alto (cm)",
        help_text="Alto del producto en centímetros"
    )
    
    peso = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        null=True,
        blank=True,
        validators=[MinValueValidator(Decimal('0.01'))],
        verbose_name="Peso (kg)",
        help_text="Peso del producto en kilogramos"
    )
    
    material = models.CharField(
        max_length=100,
        blank=True,
        null=True,
        verbose_name="Material",
        help_text="Material principal del producto"
    )
    
    origen = models.CharField(
        max_length=100,
        blank=True,
        null=True,
        verbose_name="País de Origen",
        help_text="País de fabricación o procedencia"
    )
    
    class Meta:
        verbose_name = "Detalle de Producto"
        verbose_name_plural = "Detalles de Productos"
        db_table = 'detalles_productos'
    
    def __str__(self):
        """
        Muestra las dimensiones del producto.
        """
        if self.largo and self.ancho and self.alto:
            return f"{self.largo}x{self.ancho}x{self.alto} cm"
        return "Detalles del producto"
    
    def volumen(self):
        """
        Calcula el volumen (como calcular metros cúbicos en arquitectura).
        """
        if self.largo and self.ancho and self.alto:
            return float(self.largo * self.ancho * self.alto)
        return None


# =============================================================================
# MODELO: Producto (El modelo principal)
# =============================================================================
# Como el "proyecto completo" con todas sus características
class Producto(models.Model):
    """
    Modelo principal: representa un producto en el inventario.
    """
    nombre = models.CharField(
        max_length=200,
        verbose_name="Nombre del Producto",
        help_text="Nombre descriptivo del producto (máx. 200 caracteres)"
    )
    
    descripcion = models.TextField(
        verbose_name="Descripción",
        help_text="Descripción detallada del producto"
    )
    
    precio = models.DecimalField(
        max_digits=10,
        decimal_places=2,  # Permite precios como 1999.99
        validators=[MinValueValidator(Decimal('0.01'))],  # No puede ser 0 o negativo
        verbose_name="Precio",
        help_text="Precio en pesos chilenos (CLP)"
    )
    
    stock = models.PositiveIntegerField(
        default=0,
        verbose_name="Stock Disponible",
        help_text="Cantidad disponible en inventario"
    )
    
    # =========================================================================
    # RELACIÓN MUCHOS A UNO (ForeignKey)
    # =========================================================================
    # Un producto pertenece a UNA categoría,
    # pero una categoría puede tener MUCHOS productos.
    # Como: muchas habitaciones (productos) pertenecen a una casa (categoría)
    categoria = models.ForeignKey(
        Categoria,
        on_delete=models.PROTECT,  # No se puede eliminar una categoría si tiene productos
        related_name='productos',  # Nombre para acceder desde Categoría: categoria.productos.all()
        verbose_name="Categoría",
        help_text="Categoría a la que pertenece el producto"
    )
    
    # =========================================================================
    # RELACIÓN MUCHOS A MUCHOS (ManyToManyField)
    # =========================================================================
    # Un producto puede tener MUCHAS etiquetas,
    # y una etiqueta puede estar en MUCHOS productos.
    # Como: un espacio puede tener múltiples características (luminoso, amplio, moderno)
    etiquetas = models.ManyToManyField(
        Etiqueta,
        blank=True,  # No es obligatorio tener etiquetas
        related_name='productos',
        verbose_name="Etiquetas",
        help_text="Etiquetas asociadas al producto"
    )
    
    # =========================================================================
    # RELACIÓN UNO A UNO (OneToOneField)
    # =========================================================================
    # Un producto tiene UN SOLO conjunto de detalles.
    # Como: un proyecto tiene UNA SOLA memoria descriptiva específica.
    detalles = models.OneToOneField(
        DetalleProducto,
        on_delete=models.CASCADE,  # Si se elimina el producto, se eliminan sus detalles
        null=True,
        blank=True,
        related_name='producto',
        verbose_name="Detalles",
        help_text="Detalles técnicos del producto"
    )
    
    # Imagen del producto (opcional)
    imagen = models.ImageField(
        upload_to='productos/',  # Se guardará en media/productos/
        null=True,
        blank=True,
        verbose_name="Imagen",
        help_text="Imagen del producto"
    )
    
    # ¿Está activo?
    activo = models.BooleanField(
        default=True,
        verbose_name="Producto Activo",
        help_text="Si está desmarcado, el producto no se mostrará"
    )
    
    # Campos de auditoría
    fecha_creacion = models.DateTimeField(
        auto_now_add=True,
        verbose_name="Fecha de Creación"
    )
    
    fecha_modificacion = models.DateTimeField(
        auto_now=True,
        verbose_name="Última Modificación"
    )
    
    class Meta:
        verbose_name = "Producto"
        verbose_name_plural = "Productos"
        ordering = ['-fecha_creacion']  # Más recientes primero
        db_table = 'productos'
        indexes = [
            models.Index(fields=['nombre']),  # Índice para búsquedas rápidas
            models.Index(fields=['precio']),
        ]
    
    def __str__(self):
        return f"{self.nombre} - ${self.precio}"
    
    def tiene_stock(self):
        """
        Verifica si hay stock disponible.
        """
        return self.stock > 0
    
    def precio_formateado(self):
        """
        Retorna el precio formateado con separador de miles.
        Ej: 1999.99 -> "$ 1.999,99"
        """
        if not self.precio:
            return "$ 0,00"
        
        # Convertir a float para formatear
        try:
            precio = float(self.precio)
            # Formatear con 2 decimales
            precio_str = "{:,.2f}".format(precio)
            # Cambiar separadores: coma por X, punto por coma, X por punto
            precio_str = precio_str.replace(',', 'X').replace('.', ',').replace('X', '.')
            return f"$ {precio_str}"
        except (ValueError, TypeError):
            return "$ 0,00"
    
    def get_etiquetas_display(self):
        """
        Retorna las etiquetas como una lista de nombres.
        """
        return ", ".join([etiqueta.nombre for etiqueta in self.etiquetas.all()])