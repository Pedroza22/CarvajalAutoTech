# CarvajalAutoTech - Backend

Backend de la aplicación CarvajalAutoTech desarrollado con Django REST Framework.

## 🚀 Características

- **Autenticación JWT**: Sistema de autenticación seguro con tokens JWT
- **Roles de Usuario**: Estudiantes y Administradores con permisos diferenciados
- **API RESTful**: Endpoints completos para todas las funcionalidades
- **Base de Datos PostgreSQL**: Almacenamiento robusto y escalable
- **Filtros y Búsqueda**: Filtrado avanzado en todas las consultas
- **Estadísticas**: Dashboard con métricas para administradores

## 📋 Requisitos

- Python 3.8+
- PostgreSQL 12+
- pip

## 🛠️ Instalación

1. **Clonar el repositorio**
```bash
cd backend
```

2. **Crear entorno virtual**
```bash
python -m venv venv
source venv/bin/activate  # En Windows: venv\Scripts\activate
```

3. **Instalar dependencias**
```bash
pip install -r requirements.txt
```

4. **Configurar base de datos PostgreSQL**
```sql
CREATE DATABASE carvajalautotech_db;
CREATE USER postgres WITH PASSWORD 'postgres';
GRANT ALL PRIVILEGES ON DATABASE carvajalautotech_db TO postgres;
```

5. **Ejecutar migraciones**
```bash
python manage.py makemigrations
python manage.py migrate
```

6. **Crear datos iniciales**
```bash
python create_initial_data.py
```

7. **Ejecutar servidor**
```bash
python manage.py runserver
```

## 🔑 Credenciales por Defecto

- **Administrador**: `admin` / `admin123`
- **Estudiante**: `student` / `student123`

## 📚 API Endpoints

### Autenticación
- `POST /api/token/` - Obtener token JWT
- `POST /api/token/refresh/` - Renovar token JWT
- `POST /api/users/login/` - Login personalizado

### Usuarios
- `GET /api/users/` - Listar usuarios (Admin)
- `POST /api/users/` - Crear usuario (Admin)
- `GET /api/users/me/` - Información del usuario actual
- `GET /api/users/students/` - Listar estudiantes (Admin)
- `GET /api/users/admins/` - Listar administradores (Admin)

### Categorías
- `GET /api/categories/` - Listar categorías
- `POST /api/categories/` - Crear categoría (Admin)
- `GET /api/categories/active/` - Categorías activas
- `GET /api/categories/{id}/statistics/` - Estadísticas de categoría

### Preguntas
- `GET /api/questions/` - Listar preguntas
- `POST /api/questions/` - Crear pregunta (Admin)
- `GET /api/questions/exam/` - Preguntas para examen
- `GET /api/questions/active/` - Preguntas activas
- `GET /api/questions/{id}/check_answer/` - Verificar respuesta

### Evaluaciones
- `GET /api/evaluations/evaluations/` - Listar evaluaciones
- `POST /api/evaluations/evaluations/` - Crear evaluación
- `GET /api/evaluations/evaluations/my_evaluations/` - Mis evaluaciones
- `POST /api/evaluations/evaluations/{id}/submit/` - Enviar evaluación
- `GET /api/evaluations/evaluations/statistics/` - Estadísticas (Admin)
- `GET /api/evaluations/evaluations/by_category/` - Por categoría (Admin)

### Resultados
- `GET /api/evaluations/results/` - Listar resultados

## 🔧 Configuración

### Variables de Entorno
Crear archivo `.env` en la raíz del proyecto:

```env
SECRET_KEY=your-secret-key-here
DEBUG=True
DATABASE_URL=postgresql://postgres:postgres@localhost:5432/carvajalautotech_db
```

### Base de Datos
Configurar en `settings.py`:

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'carvajalautotech_db',
        'USER': 'postgres',
        'PASSWORD': 'postgres',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}
```

## 🧪 Testing

```bash
python manage.py test
```

## 📊 Estructura del Proyecto

```
backend/
├── carvajalautotech/          # Configuración principal
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── apps/                      # Aplicaciones Django
│   ├── users/                 # Gestión de usuarios
│   ├── categories/            # Categorías de evaluación
│   ├── questions/             # Preguntas y respuestas
│   └── evaluations/           # Evaluaciones y resultados
├── requirements.txt           # Dependencias
├── manage.py                  # Script de gestión
└── create_initial_data.py     # Datos iniciales
```

## 🔒 Seguridad

- Autenticación JWT con tokens de acceso y renovación
- Permisos basados en roles (Estudiante/Admin)
- Validación de datos en todos los endpoints
- CORS configurado para desarrollo
- Filtrado de consultas por usuario

## 🚀 Despliegue

### Producción
1. Configurar `DEBUG=False`
2. Usar base de datos PostgreSQL en producción
3. Configurar variables de entorno seguras
4. Usar servidor WSGI (Gunicorn)
5. Configurar proxy reverso (Nginx)

### Docker (Opcional)
```bash
docker build -t carvajalautotech-backend .
docker run -p 8000:8000 carvajalautotech-backend
```

## 📝 Licencia

Este proyecto es parte de CarvajalAutoTech.
