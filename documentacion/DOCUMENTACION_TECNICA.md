# Documentación técnica de SIAL

**Proyecto:** Sistema Inteligente de Aprobaciones Legales
**Versión:** 0.2.0
**Fecha:** Noviembre de 2026
**Empresa:** PluriOne S.A. de C.V.

## 1. Introducción

SIAL es una aplicación web orientada a gestionar solicitudes de aprobación de documentos legales. Permite registrar solicitudes, administrar su revisión, registrar decisiones y conservar un historial de actividades.

## 2. Objetivo general

Desarrollar una aplicación web para gestionar el proceso de aprobación de documentos legales mediante el registro de solicitudes, el control de acceso por roles, la revisión documental y el seguimiento de decisiones.

## 3. Tecnologías utilizadas

| Tecnología | Función |
|---|---|
| Python 3.12.1 | Lenguaje del backend |
| FastAPI | Framework web |
| SQLite | Base de datos |
| SQLAlchemy | Acceso a datos |
| HTML | Estructura de interfaces |
| CSS | Diseño visual |
| JavaScript | Interactividad |
| Jinja2 | Plantillas dinámicas |
| Uvicorn | Servidor de desarrollo |

## 4. Arquitectura

SIAL utiliza una arquitectura cliente-servidor organizada en tres capas:

- **Presentación:** interfaces web para los usuarios.
- **Lógica de negocio:** procesamiento de solicitudes, validaciones y permisos mediante FastAPI.
- **Datos:** almacenamiento de usuarios, solicitudes e historial mediante SQLite y SQLAlchemy.

## 5. Roles de usuario

### Administrador
Tiene acceso al panel principal, creación y gestión de solicitudes, revisión legal e historial.

### Revisor legal
Puede consultar solicitudes, realizar revisiones, aprobar o rechazar documentos y consultar el historial.

### Solicitante
Puede registrar solicitudes y consultar el seguimiento de sus propias solicitudes.

## 6. Funcionalidades implementadas

### 6.1 Autenticación
Inicio y cierre de sesión mediante manejo de sesiones.

### 6.2 Panel principal
Presenta las opciones de navegación disponibles según el rol.

### 6.3 Registro de solicitudes
Permite capturar título, tipo de documento, descripción y nivel de urgencia.

### 6.4 Gestión de solicitudes
Permite consultar las solicitudes registradas y revisar su información.

### 6.5 Revisión legal
Permite registrar decisiones de aprobación o rechazo y sus observaciones.

### 6.6 Priorización
Clasifica las solicitudes en niveles de urgencia baja, media y alta. La versión actual utiliza una clasificación basada en reglas sencillas, no un modelo de inteligencia artificial entrenado.

### 6.7 Historial
Conserva información de las acciones realizadas, usuarios responsables, observaciones y fechas.

### 6.8 Mis solicitudes
Permite al solicitante consultar sus propios registros y estados.

## 7. Flujo de operación

1. El usuario inicia sesión.
2. El solicitante registra una solicitud.
3. La aplicación almacena la información.
4. El revisor legal consulta la solicitud.
5. El revisor aprueba o rechaza el documento.
6. La aplicación actualiza el estado.
7. La acción queda registrada en el historial.
8. El solicitante consulta el resultado.

## 8. Pruebas funcionales

Durante la revisión se realizaron las siguientes comprobaciones:

| Prueba | Resultado |
|---|---|
| Compilación de Python | Correcto |
| Registro de rutas principales | Correcto |
| Acceso a inicio de sesión | HTTP 200 |
| Cierre de sesión | HTTP 303 |
| Acceso por roles | Probado |
| Creación de solicitudes | Correcto |
| Consulta de solicitudes propias | Correcto |
| Aprobación y rechazo | Correcto |
| Consulta del historial | Probado |
| Visualización de fecha y hora | Correcto |

## 9. Seguridad

La aplicación incorpora autenticación, manejo de sesiones, control de acceso por roles, validación de información y registro de actividades.

Para un entorno de producción se requiere complementar estas medidas con HTTPS, administración segura de secretos y controles adicionales de seguridad.

## 10. Limitaciones

La versión 0.2.0 no incorpora todavía:

- Modelo de inteligencia artificial entrenado.
- Detección automática de cuellos de botella.
- Firma electrónica avanzada.
- Integraciones con plataformas externas.
- Notificaciones automatizadas.
- Reportes avanzados.
- Interfaz completa de administración de usuarios.

## 11. Trabajo futuro

Se propone incorporar análisis inteligente de documentos, automatización de notificaciones, reportes de seguimiento y mecanismos de firma electrónica.

## 12. Conclusión

SIAL permite organizar el proceso de aprobación de documentos legales mediante el registro de solicitudes, el control de acceso por roles, la revisión documental y el historial de actividades.

Las pruebas realizadas permitieron comprobar las principales operaciones de la aplicación. La estructura desarrollada constituye una base para futuras mejoras y ampliaciones.
