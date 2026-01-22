# 📦 Sistema de Gestión de Bodegas e Inventario (Caso 6)

## 📋 Descripción
Sistema web desarrollado en **Django** para la gestión eficiente de inventarios en bodegas. Permite a los administradores gestionar productos y bodegas, y a los usuarios realizar solicitudes de materiales con control de stock automático en tiempo real.

El proyecto implementa una arquitectura **MVT (Model-View-Template)**, seguridad mediante variables de entorno y gestión de roles diferenciados (Administrador vs Usuario).

## 🚀 Tecnologías Utilizadas
* **Backend:** Python 3.x, Django 4.2 LTS
* **Base de Datos:** MySQL / MariaDB (vía XAMPP)
* **Frontend:** HTML5, CSS3, Bootstrap 5
* **Seguridad:** python-dotenv (Variables de entorno)

## ⚙️ Requisitos Previos
* Python instalado.
* XAMPP (con servicio MySQL activo).
* Git.

## 🛠️ Instrucciones de Instalación

Sigue estos pasos para levantar el proyecto en tu entorno local:

### 1. Clonar el repositorio
```bash
git clone [https://github.com/Bravo-Sama/evaluacion-2.git](https://github.com/Bravo-Sama/evaluacion-2.git)
cd evaluacion-2
2. Crear y activar entorno virtual
Bash
# Windows
python -m venv venv
.\venv\Scripts\activate

# Mac/Linux
python3 -m venv venv
source venv/bin/activate
3. Instalar dependencias
Bash
pip install -r requirements.txt
4. Configuración de Base de Datos
Abre XAMPP e inicia el módulo MySQL.

Ve a http://localhost/phpmyadmin.

Crea una nueva base de datos llamada: caso6_db.

5. Configurar Variables de Entorno
Crea un archivo llamado .env en la raíz del proyecto (junto a manage.py) y agrega lo siguiente:

Ini, TOML
# Configuración de Seguridad
SECRET_KEY=tu-clave-secreta-segura-django
DEBUG=True

# Credenciales de Base de Datos (XAMPP)
DB_NAME=caso6_db
DB_USER=root
DB_PASSWORD=
DB_HOST=localhost
DB_PORT=3306
6. Migraciones y Usuario Administrador
Ejecuta los siguientes comandos para crear las tablas y el superusuario:

Bash
python manage.py migrate
python manage.py createsuperuser
# Sigue las instrucciones para crear tu usuario admin (ej: admin / admin123)
7. Ejecutar el Servidor
Bash
python manage.py runserver
Accede al sistema en: http://127.0.0.1:8000/

👤 Roles y Permisos
El sistema cuenta con dos tipos de usuarios:

Administrador (Staff):

Acceso completo al panel de control.

Puede Crear, Editar y Eliminar Bodegas y Productos.

Ve los botones de gestión en el menú superior.

Usuario Normal (Cliente):

Puede registrarse e iniciar sesión.

Puede crear Solicitudes de Materiales.

Visualiza solo sus propias solicitudes.

Restricción: No puede pedir más stock del disponible (validación automática).

✨ Funcionalidades Clave
✅ CRUD Completo de Bodegas y Productos.

✅ Control de Stock: Descuento automático al crear solicitud.

✅ Validaciones: Impide solicitudes si cantidad > stock.

✅ Seguridad: Rutas protegidas con @login_required y @user_passes_test.

✅ Registro: Formulario de auto-registro para nuevos usuarios.

Autor
Diego - Evaluación 2 Backend
