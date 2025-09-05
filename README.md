# 🚗 CarvajalAutoTech - Aplicación Móvil de Evaluaciones Automotrices

Aplicación móvil completa desarrollada con **Flutter** y **Django REST Framework** para evaluaciones automotrices con roles de estudiantes y administradores.

## 📱 Características Principales

### 👨‍🎓 **Estudiantes**
- ✅ Login seguro con JWT
- ✅ Selección de categorías de evaluación
- ✅ Exámenes tipo ICFES con 20 preguntas
- ✅ Temporizador de 30 minutos por examen
- ✅ Barra de progreso durante el examen
- ✅ Resultados inmediatos con puntaje y revisión detallada
- ✅ Historial de evaluaciones personales
- ✅ Interfaz moderna con gradientes y efectos visuales

### 👨‍💼 **Administradores**
- ✅ Dashboard con métricas clave
- ✅ Gestión completa de usuarios
- ✅ CRUD de categorías
- ✅ CRUD de preguntas y respuestas
- ✅ Tabla de resultados con filtros
- ✅ Estadísticas detalladas por categoría
- ✅ Asignación de categorías a estudiantes

## 🏗️ Arquitectura del Proyecto

```
carvajalautotech/
├── backend/                 # Django REST Framework
│   ├── carvajalautotech/    # Configuración principal
│   ├── apps/               # Aplicaciones Django
│   │   ├── users/          # Usuarios y autenticación
│   │   ├── categories/     # Categorías de evaluación
│   │   ├── questions/      # Preguntas y respuestas
│   │   └── evaluations/   # Evaluaciones y resultados
│   ├── requirements.txt    # Dependencias Python
│   └── manage.py           # Script de gestión
│
├── frontend/               # Aplicación Flutter
│   ├── lib/
│   │   ├── core/          # Configuración y temas
│   │   ├── models/        # Modelos de datos
│   │   ├── providers/     # Gestión de estado
│   │   ├── screens/       # Pantallas de la app
│   │   ├── widgets/       # Componentes reutilizables
│   │   └── utils/         # Utilidades
│   └── pubspec.yaml       # Dependencias Flutter
│
└── README.md              # Documentación
```

## 🚀 Instalación y Configuración

### 📋 Requisitos Previos

- **Python 3.8+**
- **Flutter 3.0+**
- **PostgreSQL 12+**
- **Node.js 16+** (opcional para desarrollo)

### 🔧 Backend (Django)

1. **Navegar al directorio backend**
```bash
cd backend
```

2. **Crear entorno virtual**
```bash
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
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

### 📱 Frontend (Flutter)

1. **Navegar al directorio frontend**
```bash
cd frontend
```

2. **Instalar dependencias**
```bash
flutter pub get
```

3. **Ejecutar aplicación**
```bash
flutter run
```

## 🔑 Credenciales por Defecto

- **Administrador**: `admin` / `admin123`
- **Estudiante**: `student` / `student123`

## 📚 API Endpoints

### 🔐 Autenticación
- `POST /api/token/` - Obtener token JWT
- `POST /api/token/refresh/` - Renovar token JWT
- `POST /api/users/login/` - Login personalizado

### 👥 Usuarios
- `GET /api/users/` - Listar usuarios (Admin)
- `POST /api/users/` - Crear usuario (Admin)
- `GET /api/users/me/` - Información del usuario actual
- `GET /api/users/students/` - Listar estudiantes (Admin)
- `GET /api/users/admins/` - Listar administradores (Admin)

### 📂 Categorías
- `GET /api/categories/` - Listar categorías
- `POST /api/categories/` - Crear categoría (Admin)
- `GET /api/categories/active/` - Categorías activas
- `GET /api/categories/{id}/statistics/` - Estadísticas de categoría

### ❓ Preguntas
- `GET /api/questions/` - Listar preguntas
- `POST /api/questions/` - Crear pregunta (Admin)
- `GET /api/questions/exam/` - Preguntas para examen
- `GET /api/questions/active/` - Preguntas activas
- `GET /api/questions/{id}/check_answer/` - Verificar respuesta

### 📊 Evaluaciones
- `GET /api/evaluations/evaluations/` - Listar evaluaciones
- `POST /api/evaluations/evaluations/` - Crear evaluación
- `GET /api/evaluations/evaluations/my_evaluations/` - Mis evaluaciones
- `POST /api/evaluations/evaluations/{id}/submit/` - Enviar evaluación
- `GET /api/evaluations/evaluations/statistics/` - Estadísticas (Admin)
- `GET /api/evaluations/evaluations/by_category/` - Por categoría (Admin)

### 📈 Resultados
- `GET /api/evaluations/results/` - Listar resultados

## 🎨 Características de Diseño

### 🎯 UI/UX Moderna
- **Gradientes visuales** en toda la aplicación
- **Efectos de sombra** y elevación
- **Animaciones fluidas** entre pantallas
- **Tema claro y oscuro** automático
- **Tipografía Poppins** para mejor legibilidad
- **Iconografía consistente** de Material Design

### 📱 Responsive Design
- **Adaptable a diferentes tamaños** de pantalla
- **Navegación intuitiva** con GoRouter
- **Componentes reutilizables** para consistencia
- **Feedback visual** en todas las interacciones

## 🔒 Seguridad

### 🛡️ Autenticación JWT
- **Tokens de acceso** con expiración de 24 horas
- **Tokens de renovación** con expiración de 7 días
- **Renovación automática** de tokens expirados
- **Almacenamiento seguro** en SharedPreferences

### 🔐 Permisos por Rol
- **Estudiantes**: Solo pueden acceder a sus evaluaciones
- **Administradores**: Acceso completo a todas las funcionalidades
- **Validación de permisos** en frontend y backend

## 📊 Funcionalidades Avanzadas

### ⏱️ Sistema de Temporizador
- **30 minutos** por examen
- **Barra de progreso** visual
- **Advertencias** de tiempo restante
- **Envío automático** al expirar

### 📈 Estadísticas Detalladas
- **Puntaje promedio** por categoría
- **Tasa de aprobación** general
- **Evaluaciones recientes** (últimos 7 días)
- **Gráficos interactivos** para administradores

### 🔍 Filtros y Búsqueda
- **Filtrado por categoría** y estado
- **Búsqueda por nombre** de usuario
- **Ordenamiento** por fecha y puntaje
- **Paginación** para grandes volúmenes

## 🧪 Testing

### Backend Testing
```bash
cd backend
python manage.py test
```

### Frontend Testing
```bash
cd frontend
flutter test
```

## 🚀 Despliegue

### Producción Backend
1. Configurar `DEBUG=False`
2. Usar base de datos PostgreSQL en producción
3. Configurar variables de entorno seguras
4. Usar servidor WSGI (Gunicorn)
5. Configurar proxy reverso (Nginx)

### Producción Frontend
1. Generar APK/IPA para producción
2. Configurar URLs de API para producción
3. Optimizar assets y recursos
4. Configurar Firebase (opcional)

## 📝 Licencia

Este proyecto es parte de CarvajalAutoTech y está destinado para uso educativo y comercial.

## 🤝 Contribución

1. Fork el proyecto
2. Crear una rama para tu feature (`git checkout -b feature/AmazingFeature`)
3. Commit tus cambios (`git commit -m 'Add some AmazingFeature'`)
4. Push a la rama (`git push origin feature/AmazingFeature`)
5. Abrir un Pull Request

## 📞 Soporte

Para soporte técnico o preguntas sobre el proyecto, contactar al equipo de desarrollo de CarvajalAutoTech.

---

**Desarrollado con ❤️ para CarvajalAutoTech**
