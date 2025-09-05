# 🚗 CarvajalAutoTech - Aplicación Móvil

Aplicación móvil Flutter para evaluaciones automotrices de CarvajalAutoTech.

## 📱 Características

- **Autenticación de usuarios** (Estudiantes y Administradores)
- **Evaluaciones por categorías** con preguntas múltiples
- **Panel de administración** para gestionar contenido
- **Historial de evaluaciones** y resultados
- **Interfaz moderna** y responsive
- **Tema personalizable** con colores de marca

## 🛠️ Requisitos Previos

- **Flutter SDK** 3.0.0 o superior
- **Dart SDK** 3.0.0 o superior
- **Android Studio** o **VS Code** con extensiones Flutter
- **Git** para control de versiones
- **Android SDK** para desarrollo Android
- **Xcode** (solo para desarrollo iOS en macOS)

## 🚀 Instalación

### 1. Clonar el repositorio
```bash
git clone <url-del-repositorio>
cd carvajalautotech/frontend
```

### 2. Instalar dependencias
```bash
flutter pub get
```

### 3. Descargar fuentes Poppins
Debes descargar las fuentes Poppins desde [Google Fonts](https://fonts.google.com/specimen/Poppins) y colocarlas en la carpeta `assets/fonts/`:

- `Poppins-Regular.ttf`
- `Poppins-Medium.ttf`
- `Poppins-SemiBold.ttf`
- `Poppins-Bold.ttf`

### 4. Configurar el backend
Asegúrate de que el backend Django esté ejecutándose y configurado correctamente. La aplicación se conectará a `http://localhost:8000` por defecto.

## 🔧 Configuración

### Variables de entorno
Crea un archivo `.env` en la raíz del proyecto frontend:

```env
# Configuración del backend
BACKEND_URL=http://localhost:8000
API_TIMEOUT=30000

# Configuración de la aplicación
APP_NAME=CarvajalAutoTech
APP_VERSION=1.0.0
```

### Configuración de Android
Para desarrollo Android, asegúrate de tener configurado:

1. **Android SDK** con API level 21 o superior
2. **Gradle** configurado correctamente
3. **Permisos** en `android/app/src/main/AndroidManifest.xml`

### Configuración de iOS
Para desarrollo iOS (solo en macOS):

1. **Xcode** instalado y configurado
2. **CocoaPods** instalado
3. **Simulador iOS** configurado

## 🏃‍♂️ Ejecutar la aplicación

### Modo desarrollo
```bash
# Ejecutar en modo debug
flutter run

# Ejecutar en modo release
flutter run --release

# Ejecutar en dispositivo específico
flutter run -d <device-id>
```

### Construir APK
```bash
# APK de debug
flutter build apk --debug

# APK de release
flutter build apk --release

# APK dividido por arquitectura
flutter build apk --split-per-abi
```

### Construir para iOS
```bash
# Solo en macOS
flutter build ios --release
```

## 📁 Estructura del Proyecto

```
lib/
├── core/                    # Funcionalidades core
│   ├── api_client.dart     # Cliente HTTP
│   ├── constants/          # Constantes de la app
│   └── theme/              # Temas y estilos
├── models/                  # Modelos de datos
├── providers/               # State management
├── screens/                 # Pantallas de la UI
│   ├── admin/              # Pantallas de administrador
│   ├── login/              # Pantalla de login
│   └── student/            # Pantallas de estudiante
└── main.dart               # Punto de entrada

assets/
├── images/                  # Imágenes de la app
├── icons/                   # Iconos SVG/PNG
└── fonts/                   # Fuentes personalizadas
```

## 🎨 Temas y Estilos

La aplicación utiliza un sistema de temas personalizable definido en `lib/core/theme/app_theme.dart`:

- **Colores primarios**: Azul corporativo
- **Colores secundarios**: Naranja para acentos
- **Tipografía**: Fuente Poppins
- **Componentes**: Material Design 3

## 🔐 Autenticación

La aplicación soporta dos tipos de usuarios:

### Estudiante
- Acceso a categorías de evaluación
- Realizar evaluaciones
- Ver historial personal
- Ver resultados

### Administrador
- Gestionar usuarios
- Crear/editar categorías
- Administrar preguntas
- Ver estadísticas del sistema
- Gestionar resultados

## 📊 Estado de la Aplicación

La aplicación utiliza **Provider** para el manejo del estado:

- `AuthProvider`: Autenticación y sesión
- `CategoryProvider`: Gestión de categorías
- `QuestionProvider`: Gestión de preguntas
- `EvaluationProvider`: Gestión de evaluaciones

## 🌐 API y Backend

La aplicación se conecta al backend Django a través de:

- **Base URL**: Configurable en `lib/core/api_client.dart`
- **Endpoints**: REST API estándar
- **Autenticación**: JWT tokens
- **Manejo de errores**: Interceptores HTTP

## 🧪 Testing

### Ejecutar tests
```bash
# Tests unitarios
flutter test

# Tests de integración
flutter test integration_test/

# Tests con coverage
flutter test --coverage
```

### Estructura de tests
```
test/
├── unit/                   # Tests unitarios
├── widget/                 # Tests de widgets
└── integration/            # Tests de integración
```

## 📱 Características de la UI

- **Responsive design** para diferentes tamaños de pantalla
- **Dark/Light theme** automático
- **Animaciones fluidas** y transiciones
- **Accesibilidad** con soporte para lectores de pantalla
- **Internacionalización** preparada para múltiples idiomas

## 🚨 Solución de Problemas

### Errores comunes

1. **Dependencias no encontradas**
   ```bash
   flutter clean
   flutter pub get
   ```

2. **Fuentes no cargadas**
   - Verifica que las fuentes Poppins estén en `assets/fonts/`
   - Ejecuta `flutter clean` y `flutter pub get`

3. **Errores de compilación Android**
   - Verifica que Android SDK esté configurado
   - Ejecuta `flutter doctor` para diagnosticar

4. **Problemas de conexión con el backend**
   - Verifica que el backend esté ejecutándose
   - Revisa la URL en `api_client.dart`

### Comandos útiles
```bash
# Diagnosticar problemas
flutter doctor

# Limpiar cache
flutter clean

# Actualizar dependencias
flutter pub upgrade

# Ver dispositivos disponibles
flutter devices

# Ver logs en tiempo real
flutter logs
```

## 📈 Próximas Características

- [ ] **Modo offline** con sincronización
- [ ] **Notificaciones push** para recordatorios
- [ ] **Analytics** y métricas de uso
- [ ] **Modo oscuro** personalizable
- [ ] **Soporte para tablets** optimizado
- [ ] **Exportar resultados** en PDF
- [ ] **Gamificación** con badges y puntos

## 🤝 Contribución

1. Fork el proyecto
2. Crea una rama para tu feature (`git checkout -b feature/AmazingFeature`)
3. Commit tus cambios (`git commit -m 'Add some AmazingFeature'`)
4. Push a la rama (`git push origin feature/AmazingFeature`)
5. Abre un Pull Request

## 📄 Licencia

Este proyecto está bajo la Licencia MIT. Ver el archivo `LICENSE` para más detalles.

## 📞 Soporte

- **Email**: soporte@carvajalautotech.com
- **Documentación**: [Wiki del proyecto]
- **Issues**: [GitHub Issues]

## 🙏 Agradecimientos

- **Flutter Team** por el framework
- **Material Design** por los componentes
- **Google Fonts** por las fuentes Poppins
- **Comunidad Flutter** por el soporte

---

**Desarrollado con ❤️ por el equipo de CarvajalAutoTech**
