# Documentacion tecnica de SIAL

**Proyecto:** Sistema Inteligente de Aprobaciones Legales
**Version:** 0.2.0
**Fecha:** Diciembre de 2026
**Empresa:** PluriOne S.A. de C.V.

## 1. Introduccion

SIAL es una aplicacion web orientada a gestionar solicitudes de aprobacion de documentos legales. Permite registrar solicitudes, administrar su revision, registrar decisiones y conservar un historial de actividades.

## 2. Objetivo general

Desarrollar una aplicacion web para gestionar el proceso de aprobacion de documentos legales mediante el registro de solicitudes, el control de acceso por roles, la revision documental y el seguimiento de decisiones.

## 3. Tecnologias utilizadas

| Tecnologia | Funcion |
|---|---|
| Python 3.12.1 | Lenguaje del backend |
| FastAPI | Framework web |
| SQLite | Base de datos |
| SQLAlchemy | Acceso a datos |
| HTML | Estructura de interfaces |
| CSS | Diseno visual |
| JavaScript | Interactividad |
| Jinja2 | Plantillas dinamicas |
| Uvicorn | Servidor de desarrollo |
| pytest | Ejecucion de pruebas automatizadas |
| HTTPX | Cliente para pruebas HTTP |

## 4. Arquitectura

SIAL utiliza una arquitectura cliente-servidor organizada en tres capas:

- **Presentacion:** interfaces web para los usuarios.
- **Logica de negocio:** procesamiento de solicitudes, validaciones y permisos mediante FastAPI.
- **Datos:** almacenamiento de usuarios, solicitudes e historial mediante SQLite y SQLAlchemy.

## 5. Roles de usuario

### Administrador

Tiene acceso a las funciones administrativas habilitadas para su rol.

### Revisor legal

Puede consultar solicitudes, realizar revisiones, aprobar o rechazar documentos y consultar el historial.

### Solicitante

Puede registrar solicitudes y consultar el seguimiento de sus propias solicitudes.

## 6. Funcionalidades implementadas

### 6.1 Autenticacion

Inicio y cierre de sesion mediante manejo de sesiones.

### 6.2 Panel principal

Presenta las opciones de navegacion disponibles segun el rol.

### 6.3 Registro de solicitudes

Permite capturar titulo, tipo de documento, descripcion y nivel de urgencia.

### 6.4 Gestion de solicitudes

Permite consultar las solicitudes registradas y revisar su informacion.

### 6.5 Revision legal

Permite registrar decisiones de aprobacion o rechazo y sus observaciones.

### 6.6 Clasificacion de riesgo y prioridad

La aplicacion incorpora un mecanismo de clasificacion automatica basado en reglas que analiza el tipo de documento, su descripcion y el nivel de urgencia seleccionado.

Las solicitudes reciben una clasificacion de riesgo (bajo, medio o alto) y un nivel de prioridad (bajo, medio o alto).

La prioridad se determina considerando el nivel de riesgo y la urgencia de la solicitud. Este mecanismo utiliza reglas predefinidas y no un modelo de inteligencia artificial entrenado.

### 6.7 Historial

Conserva informacion de las acciones realizadas, usuarios responsables, observaciones y fechas.

### 6.8 Mis solicitudes

Permite al solicitante consultar sus propios registros y estados.

## 7. Flujo de operacion

1. El usuario inicia sesion.
2. El solicitante registra una solicitud.
3. La aplicacion almacena la informacion.
4. El sistema clasifica el riesgo y la prioridad.
5. El revisor legal consulta la solicitud.
6. El revisor aprueba o rechaza el documento.
7. La aplicacion actualiza el estado.
8. La accion queda registrada en el historial.
9. El solicitante consulta el resultado.

## 8. Pruebas funcionales

Durante la revision se realizaron las siguientes comprobaciones:

| Prueba | Resultado |
|---|---|
| Compilacion de Python | Correcto |
| Registro de rutas principales | Correcto |
| Acceso a inicio de sesion | HTTP 200 |
| Cierre de sesion | HTTP 303 |
| Acceso por roles | Probado |
| Creacion de solicitudes | Correcto |
| Consulta de solicitudes propias | Correcto |
| Aprobacion y rechazo | Correcto |
| Consulta del historial | Probado |
| Visualizacion de fecha y hora | Correcto |

### 8.1 Pruebas automatizadas

Se implementaron seis pruebas automatizadas utilizando pytest y el cliente de pruebas de FastAPI.

| Prueba | Resultado |
|---|---|
| Creacion de solicitudes | Correcto |
| Consulta de solicitud inexistente (404) | Correcto |
| Prevencion de decisiones duplicadas (409) | Correcto |
| Validacion de decisiones incorrectas (422) | Correcto |
| Acceso sin sesion (401) | Correcto |
| Restriccion de permisos por rol (403) | Correcto |

**Resultado:** 6 pruebas aprobadas.

## 9. Seguridad

La aplicacion incorpora autenticacion, manejo de sesiones, control de acceso por roles, validacion de informacion y registro de actividades.

Las contrasenas se almacenan mediante hashes. Para un entorno de produccion se requiere complementar estas medidas con HTTPS, administracion segura de secretos y controles adicionales de seguridad.

## 10. Limitaciones

La version 0.2.0 no incorpora todavia:

- Modelo de inteligencia artificial entrenado.
- Deteccion automatica de cuellos de botella.
- Firma electronica avanzada.
- Integraciones con plataformas externas.
- Notificaciones automatizadas.
- Reportes avanzados.
- Interfaz completa de administracion de usuarios.

## 11. Trabajo futuro

Se propone incorporar analisis inteligente de documentos, automatizacion de notificaciones, reportes de seguimiento y mecanismos de firma electronica.

## 12. Conclusion

SIAL permite organizar el proceso de aprobacion de documentos legales mediante el registro de solicitudes, el control de acceso por roles, la clasificacion basada en reglas, la revision documental y el historial de actividades.

Las pruebas realizadas permitieron comprobar las principales operaciones de la aplicacion. La estructura desarrollada constituye una base para futuras mejoras y ampliaciones.
