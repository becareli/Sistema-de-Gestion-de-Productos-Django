# 🏗️ Sistema de Gestión de Productos

Sistema web desarrollado con Django para la gestión completa de productos, categorías y etiquetas, con operaciones CRUD, consultas avanzadas con ORM y conexión a base de datos MySQL.

---

## 📋 Tabla de Contenidos

- [Características](#características)
- [Requisitos Previos](#requisitos-previos)
- [Instalación](#instalación)
- [Configuración de la Base de Datos](#configuración-de-la-base-de-datos)
- [Ejecutar el Proyecto](#ejecutar-el-proyecto)
- [Estructura del Proyecto](#estructura-del-proyecto)
- [Funcionalidades Implementadas](#funcionalidades-implementadas)
- [Modelos de Datos](#modelos-de-datos)
- [Consultas Avanzadas](#consultas-avanzadas)
- [Exportar e Importar Datos](#exportar-e-importar-datos)
- [Capturas de Pantalla](#capturas-de-pantalla)
- [Tecnologías Utilizadas](#tecnologías-utilizadas)
- [Autor](#autor)

---

## ✨ Características

- ✅ **CRUD Completo** para Productos, Categorías y Etiquetas
- ✅ **Relaciones de Base de Datos**:
  - Muchos a Uno (Producto → Categoría)
  - Muchos a Muchos (Producto ↔ Etiquetas)
  - Uno a Uno (Producto → DetalleProducto)
- ✅ **Búsqueda y Filtros Avanzados**
- ✅ **Consultas Avanzadas con ORM** (filter, exclude, anotaciones, agregaciones)
- ✅ **Panel de Administración Django** personalizado
- ✅ **Formularios con Django Crispy Forms** (Bootstrap 4)
- ✅ **Seguridad CSRF** implementada
- ✅ **Interfaz Responsive** con Bootstrap 5
- ✅ **Exportación de Datos** con dumpdata

---

## 📦 Requisitos Previos

Antes de comenzar, asegúrate de tener instalado:

- **Python 3.10+** - [Descargar Python](https://www.python.org/downloads/)
- **MySQL 8.0+** - [Descargar MySQL](https://dev.mysql.com/downloads/)
- **Git** (opcional) - [Descargar Git](https://git-scm.com/)

---

## 🚀 Instalación

### 1. Clonar o Descargar el Proyecto

```bash
# Si tienes Git
git clone <URL_DEL_REPOSITORIO>
cd "M7_Evaluación del módulo"

# O simplemente descarga el ZIP y descomprímelo
```

### 2. Crear Entorno Virtual

```bash
# Crear entorno virtual
python -m venv venv

# Activar entorno virtual
# En Windows:
venv\Scripts\activate

# En Mac/Linux:
source venv/bin/activate
```

### 3. Instalar Dependencias

```bash
pip install -r requirements.txt
```

**Contenido de `requirements.txt`:**
```
Django==5.2.7
mysqlclient==2.2.4
django-crispy-forms==2.3
crispy-bootstrap4==2.0
Pillow==11.0.0
```

---

## 🗄️ Configuración de la Base de Datos

### 1. Crear la Base de Datos en MySQL

Abre MySQL desde la terminal o MySQL Workbench:

```sql
-- Conectarse a MySQL
mysql -u root -p

-- Crear la base de datos
CREATE DATABASE gestion_productos_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

-- Verificar
SHOW DATABASES;

-- Salir
EXIT;
```

### 2. Configurar Credenciales

Edita el archivo `gestion_productos/settings.py` y actualiza las credenciales de MySQL:

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'gestion_productos_db',
        'USER': 'root',              # Tu usuario de MySQL
        'PASSWORD': 'tu_password',   # Tu contraseña de MySQL
        'HOST': 'localhost',
        'PORT': '3306',
    }
}
```

### 3. Ejecutar Migraciones

```bash
# Crear las migraciones
python manage.py makemigrations

# Aplicar las migraciones
python manage.py migrate
```

### 4. Crear Superusuario

```bash
python manage.py createsuperuser

# Ingresa:
# Username: admin
# Email: admin@test.com
# Password: ******** (mínimo 8 caracteres)
```

---

## ▶️ Ejecutar el Proyecto

```bash
# Iniciar el servidor de desarrollo
python manage.py runserver

# Abrir en el navegador:
# http://127.0.0.1:8000/
```

### Acceder al Panel de Administración

```
URL: http://127.0.0.1:8000/admin/
Usuario: admin (el que creaste)
Contraseña: ********
```

---

## 📁 Estructura del Proyecto

```
M7_Evaluación del módulo/
├── gestion_productos/          # Configuración principal del proyecto
│   ├── __init__.py
│   ├── settings.py             # Configuración (base de datos, apps, etc.)
│   ├── urls.py                 # URLs principales
│   └── wsgi.py
│
├── productos/                  # App principal
│   ├── migrations/             # Migraciones de base de datos
│   ├── __init__.py
│   ├── admin.py                # Configuración del admin
│   ├── apps.py
│   ├── forms.py                # Formularios con Crispy Forms
│   ├── models.py               # Modelos de datos
│   ├── queries.py              # Consultas avanzadas ORM
│   ├── urls.py                 # URLs de la app
│   └── views.py                # Vistas (controladores)
│
├── templates/                  # Plantillas HTML
│   ├── base.html               # Template base
│   ├── index.html              # Página de inicio
│   ├── productos/
│   │   ├── lista.html
│   │   ├── detalle.html
│   │   ├── formulario.html
│   │   ├── eliminar.html
│   │   ├── buscar.html
│   │   ├── por_categoria.html
│   │   ├── por_etiqueta.html
│   │   └── consultas_avanzadas.html
│   ├── categorias/
│   │   ├── lista.html
│   │   ├── formulario.html
│   │   └── eliminar.html
│   └── etiquetas/
│       ├── lista.html
│       ├── formulario.html
│       └── eliminar.html
│
├── static/                     # Archivos estáticos (CSS, JS, imágenes)
├── media/                      # Archivos subidos por usuarios
├── venv/                       # Entorno virtual
├── manage.py                   # Script de gestión de Django
├── requirements.txt            # Dependencias del proyecto
└── README.md                   # Este archivo
```

---

## 🎯 Funcionalidades Implementadas

### 1. Operaciones CRUD

#### Productos
- ✅ Crear nuevo producto (con imagen, categoría, etiquetas y detalles)
- ✅ Listar todos los productos
- ✅ Ver detalle completo de un producto
- ✅ Editar producto existente
- ✅ Eliminar producto (con confirmación)

#### Categorías
- ✅ Crear nueva categoría
- ✅ Listar categorías con contador de productos
- ✅ Editar categoría
- ✅ Eliminar categoría (protegida si tiene productos)

#### Etiquetas
- ✅ Crear nueva etiqueta con color personalizado
- ✅ Listar etiquetas
- ✅ Editar etiqueta
- ✅ Eliminar etiqueta

### 2. Búsqueda y Filtros

- 🔍 Búsqueda por nombre o descripción
- 📊 Filtrar por categoría
- 💰 Filtrar por rango de precio
- 🏷️ Ver productos por etiqueta
- 📁 Ver productos por categoría

### 3. Panel de Administración

- 🔐 Acceso restringido con autenticación
- 📋 Gestión completa de todos los modelos
- 🎨 Interfaz personalizada con acciones masivas
- 📊 Contadores y estadísticas

---

## 🗂️ Modelos de Datos

### Producto
```python
- nombre (CharField)
- descripcion (TextField)
- precio (DecimalField)
- stock (PositiveIntegerField)
- categoria (ForeignKey → Categoria)
- etiquetas (ManyToManyField → Etiqueta)
- detalles (OneToOneField → DetalleProducto)
- imagen (ImageField)
- activo (BooleanField)
- fecha_creacion (DateTimeField)
- fecha_modificacion (DateTimeField)
```

### Categoría
```python
- nombre (CharField, unique)
- descripcion (TextField, opcional)
- fecha_creacion (DateTimeField)
- fecha_modificacion (DateTimeField)
```

### Etiqueta
```python
- nombre (CharField, unique)
- color (CharField - hexadecimal)
```

### DetalleProducto
```python
- largo (DecimalField, cm)
- ancho (DecimalField, cm)
- alto (DecimalField, cm)
- peso (DecimalField, kg)
- material (CharField)
- origen (CharField)
```

---

## 🔍 Consultas Avanzadas

El proyecto incluye ejemplos prácticos de consultas ORM en `productos/queries.py`:

### Filter (WHERE)
```python
# Productos activos
Producto.objects.filter(activo=True)

# Productos por categoría
Producto.objects.filter(categoria__nombre='Electrónica')

# Productos con precio entre rango
Producto.objects.filter(precio__gte=1000, precio__lte=5000)
```

### Exclude (NOT)
```python
# Productos que NO son de una categoría
Producto.objects.exclude(categoria__nombre='Ropa')

# Productos con precio menor a un valor
Producto.objects.exclude(precio__gte=50000)
```

### Anotaciones (Campos Calculados)
```python
# Categorías con contador de productos
Categoria.objects.annotate(total=Count('productos'))

# Productos con número de etiquetas
Producto.objects.annotate(num_etiquetas=Count('etiquetas'))
```

### Agregaciones (Estadísticas)
```python
# Estadísticas generales
Producto.objects.aggregate(
    total=Count('id'),
    promedio=Avg('precio'),
    minimo=Min('precio'),
    maximo=Max('precio')
)
```

### Consultas Q (OR lógico)
```python
# Buscar en nombre O descripción
Producto.objects.filter(
    Q(nombre__icontains='laptop') | 
    Q(descripcion__icontains='laptop')
)
```

### Optimización
```python
# Cargar relaciones en una consulta
Producto.objects.select_related('categoria', 'detalles')\
    .prefetch_related('etiquetas')
```

### SQL Personalizado
```python
# Consulta raw SQL
Producto.objects.raw('SELECT * FROM productos WHERE precio > 10000')
```

**Ver más ejemplos en:** `http://localhost:8000/consultas-avanzadas/`

---

## 💾 Exportar e Importar Datos

### Exportar Datos (dumpdata)

```bash
# Exportar toda la app productos
python manage.py dumpdata productos --indent 2 --output productos_backup.json

# Exportar solo productos
python manage.py dumpdata productos.Producto --indent 2 --output productos.json

# Exportar todo el proyecto (limpio)
python manage.py dumpdata --indent 2 \
    --exclude auth.permission \
    --exclude contenttypes \
    --exclude sessions \
    --output backup_completo.json
```

### Importar Datos (loaddata)

```bash
# Importar desde JSON
python manage.py loaddata productos_backup.json

# O especificar el modelo
python manage.py loaddata productos.json
```

---

## 📸 Capturas de Pantalla

### Página de Inicio
![Inicio](docs/screenshots/inicio.png)

### Lista de Productos
![Productos](docs/screenshots/productos.png)

### Detalle de Producto
![Detalle](docs/screenshots/detalle.png)

### Consultas Avanzadas
![Consultas](docs/screenshots/consultas.png)

### Panel de Administración
![Admin](docs/screenshots/admin.png)

---

## 🛠️ Tecnologías Utilizadas

| Tecnología | Versión | Uso |
|------------|---------|-----|
| Python | 3.13+ | Lenguaje base |
| Django | 5.2.7 | Framework web |
| MySQL | 8.0+ | Base de datos |
| Bootstrap | 5.3 | Framework CSS |
| Crispy Forms | 2.3 | Formularios bonitos |
| Font Awesome | 6.4 | Iconos |
| Pillow | 11.0 | Manejo de imágenes |

---

## 📚 Recursos de Aprendizaje

- [Documentación de Django](https://docs.djangoproject.com/)
- [Django ORM Queries](https://docs.djangoproject.com/en/stable/topics/db/queries/)
- [Crispy Forms Docs](https://django-crispy-forms.readthedocs.io/)
- [Bootstrap Documentation](https://getbootstrap.com/docs/)

---

## 🐛 Solución de Problemas

### Error: "No module named 'mysqlclient'"
```bash
pip install mysqlclient
```

### Error: "Can't connect to MySQL server"
- Verifica que MySQL esté corriendo
- Revisa las credenciales en `settings.py`
- Asegúrate de haber creado la base de datos

### Error: "CSRF verification failed"
- Asegúrate de tener `{% csrf_token %}` en todos los formularios
- Verifica que el middleware CSRF esté habilitado en `settings.py`

---

## 📝 Notas del Desarrollador

Este proyecto fue desarrollado como parte de la evaluación del **Módulo 7 - Django** del Bootcamp de Python.

**Conceptos aplicados:**
- ✅ Modelos y relaciones de base de datos
- ✅ Migraciones
- ✅ Vistas basadas en funciones
- ✅ Templates con herencia
- ✅ Formularios con validación
- ✅ ORM avanzado (filter, exclude, annotate, aggregate)
- ✅ Consultas SQL personalizadas con raw()
- ✅ Panel de administración personalizado
- ✅ Seguridad CSRF
- ✅ Manejo de archivos multimedia

---

## 👨‍💻 Autor

**Patricio Becar Elissegaray - 2025**  
Arquitecto aprendiendo a programar 🏗️💻

---

## 📄 Licencia

Este proyecto es de uso educativo.

---

## 🎓 Agradecimientos

- A los instructores del Bootcamp Python
- A la comunidad de Django
- A la documentación oficial de Django

---

**¡Gracias por revisar este proyecto!** 🚀