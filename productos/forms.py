# productos/forms.py
# Los formularios son como "plantillas de datos" para capturar información
# Como los formularios que llenas en papel, pero en la web

from django import forms
from django.core.exceptions import ValidationError
from crispy_forms.helper import FormHelper
from crispy_forms.layout import Layout, Submit, Row, Column, Fieldset, HTML
from decimal import Decimal
from .models import Producto, Categoria, Etiqueta, DetalleProducto


# =============================================================================
# FORMULARIO: Categoría
# =============================================================================
class CategoriaForm(forms.ModelForm):
    """
    Formulario para crear y editar categorías.
    ModelForm genera automáticamente campos basados en el modelo.
    """
    
    class Meta:
        # Especificamos qué modelo usar
        model = Categoria
        
        # Campos que aparecerán en el formulario
        fields = ['nombre', 'descripcion']
        
        # Widgets personalizados (cómo se ven los campos HTML)
        widgets = {
            'nombre': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ej: Electrónica, Ropa, Alimentos...',
                'maxlength': '100'
            }),
            'descripcion': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Descripción opcional de la categoría',
                'rows': 3
            }),
        }
        
        # Etiquetas personalizadas
        labels = {
            'nombre': 'Nombre de la Categoría',
            'descripcion': 'Descripción'
        }
        
        # Textos de ayuda
        help_texts = {
            'nombre': 'Máximo 100 caracteres',
            'descripcion': 'Opcional: describe qué tipo de productos incluye esta categoría'
        }
    
    def __init__(self, *args, **kwargs):
        """
        Constructor personalizado para configurar Crispy Forms.
        """
        super().__init__(*args, **kwargs)
        
        # Configurar Crispy Forms Helper
        self.helper = FormHelper()
        self.helper.form_method = 'post'
        self.helper.form_class = 'form-horizontal'
        self.helper.label_class = 'col-lg-3'
        self.helper.field_class = 'col-lg-9'
        
        # Botón de envío
        self.helper.add_input(Submit('submit', 'Guardar Categoría', css_class='btn btn-primary'))
    
    def clean_nombre(self):
        """
        Validación personalizada del campo 'nombre'.
        Se ejecuta automáticamente cuando se valida el formulario.
        """
        nombre = self.cleaned_data.get('nombre')
        
        # Convertir a título (Primera Letra Mayúscula)
        nombre = nombre.strip().title()
        
        # Verificar que no exista otra categoría con el mismo nombre
        # (excluyendo la actual si estamos editando)
        existe = Categoria.objects.filter(nombre__iexact=nombre)
        if self.instance.pk:  # Si estamos editando
            existe = existe.exclude(pk=self.instance.pk)
        
        if existe.exists():
            raise ValidationError(f'Ya existe una categoría llamada "{nombre}"')
        
        return nombre


# =============================================================================
# FORMULARIO: Etiqueta
# =============================================================================
class EtiquetaForm(forms.ModelForm):
    """
    Formulario para crear y editar etiquetas.
    """
    
    class Meta:
        model = Etiqueta
        fields = ['nombre', 'color']
        
        widgets = {
            'nombre': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ej: Nuevo, Oferta, Destacado...',
                'maxlength': '50'
            }),
            'color': forms.TextInput(attrs={
                'type': 'color',  # Input HTML5 de tipo color (selector de color)
                'class': 'form-control form-control-color',
                'title': 'Elige un color para la etiqueta'
            }),
        }
        
        labels = {
            'nombre': 'Nombre de la Etiqueta',
            'color': 'Color'
        }
        
        help_texts = {
            'nombre': 'Máximo 50 caracteres',
            'color': 'Haz clic para elegir un color'
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper()
        self.helper.form_method = 'post'
        self.helper.add_input(Submit('submit', 'Guardar Etiqueta', css_class='btn btn-success'))
    
    def clean_nombre(self):
        nombre = self.cleaned_data.get('nombre')
        nombre = nombre.strip().title()
        
        # Verificar duplicados
        existe = Etiqueta.objects.filter(nombre__iexact=nombre)
        if self.instance.pk:
            existe = existe.exclude(pk=self.instance.pk)
        
        if existe.exists():
            raise ValidationError(f'Ya existe una etiqueta llamada "{nombre}"')
        
        return nombre


# =============================================================================
# FORMULARIO: Detalle del Producto
# =============================================================================
class DetalleProductoForm(forms.ModelForm):
    """
    Formulario para las especificaciones técnicas del producto.
    Este se incluirá dentro del formulario de Producto.
    """
    
    class Meta:
        model = DetalleProducto
        fields = ['largo', 'ancho', 'alto', 'peso', 'material', 'origen']
        
        widgets = {
            'largo': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': '0.00',
                'step': '0.01',
                'min': '0.01'
            }),
            'ancho': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': '0.00',
                'step': '0.01',
                'min': '0.01'
            }),
            'alto': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': '0.00',
                'step': '0.01',
                'min': '0.01'
            }),
            'peso': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': '0.00',
                'step': '0.01',
                'min': '0.01'
            }),
            'material': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ej: Plástico, Acero, Madera...'
            }),
            'origen': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ej: Chile, China, Brasil...'
            }),
        }
        
        labels = {
            'largo': 'Largo (cm)',
            'ancho': 'Ancho (cm)',
            'alto': 'Alto (cm)',
            'peso': 'Peso (kg)',
            'material': 'Material',
            'origen': 'País de Origen'
        }


# =============================================================================
# FORMULARIO: Producto (COMPLETO)
# =============================================================================
class ProductoForm(forms.ModelForm):
    """
    Formulario principal para crear y editar productos.
    Incluye todos los campos necesarios.
    """
    
    # Campo adicional para los detalles (se manejará aparte)
    # Estos campos NO están en el modelo Producto directamente
    largo = forms.DecimalField(
        required=False,
        max_digits=10,
        decimal_places=2,
        min_value=Decimal('0.01'),
        label='Largo (cm)',
        widget=forms.NumberInput(attrs={
            'class': 'form-control',
            'placeholder': '0.00',
            'step': '0.01'
        })
    )
    
    ancho = forms.DecimalField(
        required=False,
        max_digits=10,
        decimal_places=2,
        min_value=Decimal('0.01'),
        label='Ancho (cm)',
        widget=forms.NumberInput(attrs={
            'class': 'form-control',
            'placeholder': '0.00',
            'step': '0.01'
        })
    )
    
    alto = forms.DecimalField(
        required=False,
        max_digits=10,
        decimal_places=2,
        min_value=Decimal('0.01'),
        label='Alto (cm)',
        widget=forms.NumberInput(attrs={
            'class': 'form-control',
            'placeholder': '0.00',
            'step': '0.01'
        })
    )
    
    peso = forms.DecimalField(
        required=False,
        max_digits=10,
        decimal_places=2,
        min_value=Decimal('0.01'),
        label='Peso (kg)',
        widget=forms.NumberInput(attrs={
            'class': 'form-control',
            'placeholder': '0.00',
            'step': '0.01'
        })
    )
    
    material = forms.CharField(
        required=False,
        max_length=100,
        label='Material',
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Ej: Plástico, Acero...'
        })
    )
    
    origen = forms.CharField(
        required=False,
        max_length=100,
        label='País de Origen',
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Ej: Chile, China...'
        })
    )
    
    class Meta:
        model = Producto
        fields = [
            'nombre', 
            'descripcion', 
            'precio', 
            'stock', 
            'categoria', 
            'etiquetas', 
            'imagen',
            'activo'
        ]
        
        widgets = {
            'nombre': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Nombre del producto',
                'maxlength': '200'
            }),
            'descripcion': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Descripción detallada del producto',
                'rows': 4
            }),
            'precio': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': '0.00',
                'step': '0.01',
                'min': '0.01'
            }),
            'stock': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': '0',
                'min': '0'
            }),
            'categoria': forms.Select(attrs={
                'class': 'form-control'
            }),
            'etiquetas': forms.CheckboxSelectMultiple(),
            'imagen': forms.FileInput(attrs={
                'class': 'form-control',
                'accept': 'image/*'
            }),
            'activo': forms.CheckboxInput(attrs={
                'class': 'form-check-input'
            })
        }
        
        labels = {
            'nombre': 'Nombre del Producto',
            'descripcion': 'Descripción',
            'precio': 'Precio (CLP)',
            'stock': 'Stock Disponible',
            'categoria': 'Categoría',
            'etiquetas': 'Etiquetas',
            'imagen': 'Imagen del Producto',
            'activo': '¿Producto Activo?'
        }
        
        help_texts = {
            'nombre': 'Máximo 200 caracteres',
            'precio': 'Precio en pesos chilenos',
            'stock': 'Cantidad disponible en inventario',
            'etiquetas': 'Selecciona todas las que apliquen',
            'activo': 'Desmarca para ocultar el producto sin eliminarlo'
        }
    
    def __init__(self, *args, **kwargs):
        """
        Constructor personalizado.
        """
        super().__init__(*args, **kwargs)
        
        # Si estamos editando un producto existente, cargar sus detalles
        if self.instance and self.instance.pk and hasattr(self.instance, 'detalles'):
            detalles = self.instance.detalles
            if detalles:
                self.fields['largo'].initial = detalles.largo
                self.fields['ancho'].initial = detalles.ancho
                self.fields['alto'].initial = detalles.alto
                self.fields['peso'].initial = detalles.peso
                self.fields['material'].initial = detalles.material
                self.fields['origen'].initial = detalles.origen
        
        # Configurar Crispy Forms
        self.helper = FormHelper()
        self.helper.form_method = 'post'
        self.helper.form_enctype = 'multipart/form-data'  # Para subir archivos
        
        # Layout personalizado con secciones
        self.helper.layout = Layout(
            Fieldset(
                'Información Básica',
                'nombre',
                'descripcion',
                'imagen',
            ),
            Fieldset(
                'Precio e Inventario',
                Row(
                    Column('precio', css_class='col-md-6'),
                    Column('stock', css_class='col-md-6'),
                ),
                'activo',
            ),
            Fieldset(
                'Categorización',
                'categoria',
                'etiquetas',
            ),
            Fieldset(
                'Especificaciones Técnicas (Opcional)',
                Row(
                    Column('largo', css_class='col-md-4'),
                    Column('ancho', css_class='col-md-4'),
                    Column('alto', css_class='col-md-4'),
                ),
                Row(
                    Column('peso', css_class='col-md-4'),
                    Column('material', css_class='col-md-4'),
                    Column('origen', css_class='col-md-4'),
                ),
            ),
            HTML('<hr>'),
            Submit('submit', 'Guardar Producto', css_class='btn btn-primary btn-lg')
        )
    
    def clean_nombre(self):
        """
        Validación del nombre.
        """
        nombre = self.cleaned_data.get('nombre')
        nombre = nombre.strip()
        
        if len(nombre) < 3:
            raise ValidationError('El nombre debe tener al menos 3 caracteres')
        
        return nombre
    
    def clean_precio(self):
        """
        Validación del precio.
        """
        precio = self.cleaned_data.get('precio')
        
        if precio <= 0:
            raise ValidationError('El precio debe ser mayor que cero')
        
        if precio > Decimal('9999999.99'):
            raise ValidationError('El precio es demasiado alto')
        
        return precio
    
    def save(self, commit=True):
        """
        Método personalizado para guardar.
        Guardamos el producto Y sus detalles.
        """
        # Guardar el producto
        producto = super().save(commit=commit)
        
        # Guardar los detalles si hay información
        if commit:
            # Verificar si hay datos de detalles para guardar
            tiene_detalles = any([
                self.cleaned_data.get('largo'),
                self.cleaned_data.get('ancho'),
                self.cleaned_data.get('alto'),
                self.cleaned_data.get('peso'),
                self.cleaned_data.get('material'),
                self.cleaned_data.get('origen'),
            ])
            
            if tiene_detalles:
                # Si el producto ya tiene detalles, actualizarlos
                if hasattr(producto, 'detalles') and producto.detalles:
                    detalle = producto.detalles
                else:
                    # Crear nuevo detalle
                    detalle = DetalleProducto()
                
                # Actualizar los campos
                detalle.largo = self.cleaned_data.get('largo')
                detalle.ancho = self.cleaned_data.get('ancho')
                detalle.alto = self.cleaned_data.get('alto')
                detalle.peso = self.cleaned_data.get('peso')
                detalle.material = self.cleaned_data.get('material')
                detalle.origen = self.cleaned_data.get('origen')
                detalle.save()
                
                # Asociar el detalle al producto
                producto.detalles = detalle
                producto.save()
        
        return producto


# =============================================================================
# FORMULARIO: Búsqueda de Productos
# =============================================================================
class BuscarProductoForm(forms.Form):
    """
    Formulario simple para buscar productos.
    No está basado en un modelo (Form simple, no ModelForm).
    """
    
    query = forms.CharField(
        required=False,
        max_length=200,
        label='Buscar',
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Buscar productos...',
            'aria-label': 'Buscar productos'
        })
    )
    
    categoria = forms.ModelChoiceField(
        queryset=Categoria.objects.all(),
        required=False,
        empty_label='Todas las categorías',
        label='Categoría',
        widget=forms.Select(attrs={
            'class': 'form-control'
        })
    )
    
    precio_min = forms.DecimalField(
        required=False,
        max_digits=10,
        decimal_places=2,
        min_value=Decimal('0'),
        label='Precio Mínimo',
        widget=forms.NumberInput(attrs={
            'class': 'form-control',
            'placeholder': '0.00',
            'step': '0.01'
        })
    )
    
    precio_max = forms.DecimalField(
        required=False,
        max_digits=10,
        decimal_places=2,
        min_value=Decimal('0'),
        label='Precio Máximo',
        widget=forms.NumberInput(attrs={
            'class': 'form-control',
            'placeholder': '999999.99',
            'step': '0.01'
        })
    )
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper()
        self.helper.form_method = 'get'  # GET para búsquedas
        self.helper.form_class = 'form-inline'
        self.helper.add_input(Submit('submit', 'Buscar', css_class='btn btn-info'))