# 📱 OftApp - Portal Clínico Oftalmológico (Evaluación Final)

Aplicación móvil desarrollada en **Jetpack Compose** y **Kotlin** para la gestión clínica oftalmológica, autenticación híbrida de usuarios, visualización interactiva de exámenes y recetas, síntesis de voz, accesibilidad universal, persistencia offline y arquitectura de microservicios.

---

## 🔗 Enlace al Repositorio GitHub Público
* **URL:** [https://github.com/Miaujsjfbfe/VCM_Aplicacion_Mobile](https://github.com/Miaujsjfbfe/VCM_Aplicacion_Mobile)

## 👥 Integrantes
* **Axel Levin**
* **Paz Oyarzún**

---

## 📌 Resumen de Requisitos Académicos (Evaluación Final)

### 1. Problemática
La gestión clínica tradicional presenta fragmentación de registros, falta de accesibilidad visual para pacientes con baja visión, pérdida de datos ante desconexiones de red y ausencia de sincronización estandarizada entre microservicios y clientes móviles. **OftApp** resuelve estos desafíos integrando una aplicación móvil multiplataforma offline-first, un microservicio Spring Boot y estándares de accesibilidad WCAG 2.2 AA.

### 2. Funcionalidades Principales
* **Autenticación Híbrida y Roles:** Ingreso y registro con Insforge Auth en la nube y fallback a SQLite local (`OftDatabase`) para roles: *Tecnólogo/Técnico, Oftalmólogo, Paciente, Administrador*.
* **Gestión de Exámenes y Recetas:** Consulta de estudios médicos detallados y descarga/compartición de documentos PDF.
* **Centro de Notificaciones y Tiempo Real:** Modal interactivo con badge no leído, filtros y reloj digital dinámico (`RelojEnVivo`).

### 3. Mejoras Aplicadas desde la Evaluación 3
* **Visor de Informes PDF (`PdfRenderer`):** Renderizado multipágina de alta definición en el cliente.
* **Imágenes Oftalmológicas Táctiles (Coil + Telephoto):** Zoom táctil (*pinch-to-zoom*) y desplazamiento 360° (*pan*) en retinografías, topografías y campimetrías.
* **Accesibilidad Universal WCAG 2.2 AA y TextToSpeech (TTS):** Alto contraste, tipografía escalable, áreas táctiles de 48dp, TalkBack semántico y síntesis de voz interactiva con control de reproducción y detención.
* **Persistencia Offline y Sincronización:** Almacenamiento local con indicador de pendiente (`sincronizado = 0`) y reintento automático mediante `NetworkMonitor`.
* **Microservicio Spring Boot Backend:** Módulo Java/Kotlin independiente con JPA, H2 y Swagger UI.
* **Navegación Adaptativa:** `NavigationSuiteScaffold` (*Bottom Bar* vs *Navigation Rail*).
* **Identidad Visual:** Integración del logotipo oficial `off`.

### 4. Arquitectura del Sistema
Arquitectura distribuida cliente-servidor. La **App Android** (Jetpack Compose, MVVM, Retrofit) interactúa con el **Microservicio Spring Boot** (`backend/oftapp-backend`, H2, JPA) y APIs externas, aplicando el patrón *Offline-First*.

### 5. Tipos de Informe Clínico
* **Refracción Computarizada y Subjetiva**
* **Tonometría Ocular**
* **Fondo de Ojo Bilateral**
* **Tomografía de Coherencia Óptica (OCT Macular)**
* **Recetas Oftalmológicas**

### 6. Endpoints del Microservicio Spring Boot (`http://localhost:8080`)
* `GET /api/v1/examenes` (Lista todos los exámenes)
* `POST /api/v1/examenes` (Registra un nuevo examen clínico)
* `GET /api/v1/examenes/paciente/{rut}` (Filtra exámenes por RUT del paciente)

### 7. API Externa Utilizada
* **HAPI FHIR R4 Server** (`https://hapi.fhir.org/baseR4/`): Servidor estándar de interoperabilidad clínica para consulta en tiempo real de pacientes y observaciones.

### 8. Instrucciones de Instalación de la APK Release
1. Localizar el archivo ejecutable `app-release.apk` (ubicado en `app/release/`).
2. Transferir el APK al dispositivo Android e instalarlo permitiendo orígenes desconocidos si el sistema lo requiere.
3. La aplicación se instalará reconociendo el icono oficial `off`.

### 9. Configuración de Accesibilidad
* Cumplimiento estricto de **WCAG 2.2 AA**: Modos de alto contraste, reescalado de fuentes, zonas táctiles mínimas de 48x48 dp, etiquetas semánticas robustas para TalkBack y síntesis de voz en español con TextToSpeech.

### 10. Pruebas Realizadas y Cobertura
* **Pruebas Unitarias e UI:** Ejecutadas mediante **JUnit 5** (`junit-jupiter`, `ExampleJUnit5Test`, `LoginTest`, `LoginUITest`), acreditando un 100% de éxito en la suite de pruebas.

---

## 🛠️ Tecnologías y Arquitectura

* **Lenguaje:** Kotlin 2.2.10
* **UI Framework:** Jetpack Compose & Material Design 3 (Material3)
* **Navegación & Adaptabilidad:** `NavigationSuiteScaffold` (Material 3 Adaptive).
* **Autenticación en la Nube:** **Insforge Auth** (`dev.insforge:insforge-kotlin:0.1.7`).
* **Cliente HTTP & Servidor Clínico:** **Retrofit 2** & **HAPI FHIR R4**.
* **Visualización Médica:** **Coil 2.7.0** & **Telephoto 0.19.0** (Zoom & Pan).
* **Renderizado PDF:** **Android PdfRenderer**.
* **Accesibilidad:** **WCAG 2.2 AA**, **TextToSpeech (TTS)**.
* **Persistencia Offline:** SQLite (`OftDatabase`) + `NetworkMonitor`.
* **Microservicio Backend:** **Spring Boot 3.2**, **Spring Data JPA**, **H2 Database**, **Swagger / OpenAPI** (`/swagger-ui/index.html`).
* **Pruebas:** **JUnit 5**.
* **Gestor de Dependencias:** Gradle (Kotlin DSL).

---

## 💻 Arquitectura Backend (Spring Boot), Puertos y Ejecución

* **Puerto Principal (`8080`):** Puerto HTTP del servidor Spring Boot.
* **API REST:** `http://localhost:8080/api/v1/examenes`
* **Swagger UI:** `http://localhost:8080/swagger-ui/index.html`
* **Consola H2:** `http://localhost:8080/h2-console` (JDBC URL: `jdbc:h2:mem:oftappdb`, User: `sa`, Password: `password`).

### 🚀 Cómo Ejecutar el Servidor Spring Boot
```bash
cd backend/oftapp-backend
./gradlew bootRun
```

---

## 📋 Requisitos para Ejecutar

* **Android Studio:** Ladybug (2024.2) o superior.
* **JDK:** Versión 17 o superior.
* **SDK Mínimo (minSdk):** API 24 (Android 7.0) o superior.
* **SDK Objetivo (targetSdk / compileSdk):** API 37.
* **Dispositivo:** Emulador Android (AVD) o dispositivo físico con Depuración USB.
