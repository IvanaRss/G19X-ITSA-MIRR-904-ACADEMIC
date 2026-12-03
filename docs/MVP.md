# MVP - Sistema Inteligente de Aprobaciones Legales (SIAL)

## 1. Objetivo

Desarrollar una aplicación web para gestionar solicitudes de aprobación de documentos legales, mediante el registro, consulta, revisión, toma de decisiones y seguimiento de movimientos, incorporando autenticación, control de acceso por roles y clasificación basada en reglas de riesgo y prioridad.

## 2. Alcance del MVP

### 2.1. Registro de solicitudes
- Registrar nuevas solicitudes.
- Capturar título, tipo de documento, descripción y urgencia.
- Asociar cada solicitud con el usuario que la registra.
- Generar un identificador único.
- Asignar un estado inicial pendiente.
- Almacenar la información en la base de datos.

### 2.2. Gestión de solicitudes
- Consultar las solicitudes registradas según los permisos del usuario.
- Consultar las solicitudes propias.
- Buscar y filtrar solicitudes.
- Consultar los detalles de cada solicitud.
- Visualizar el estado, riesgo y prioridad.

### 2.3. Autenticación y control de acceso
- Iniciar y cerrar sesión.
- Proteger las rutas que requieren autenticación.
- Manejar contraseñas mediante almacenamiento de hashes.
- Diferenciar los roles administrador, revisor legal y solicitante.
- Restringir las operaciones de acuerdo con los permisos de cada rol.

### 2.4. Revisión legal
- Consultar solicitudes para revisión.
- Revisar la información registrada.
- Aprobar o rechazar solicitudes mediante el rol autorizado.
- Registrar observaciones relacionadas con la decisión.
- Evitar decisiones duplicadas sobre solicitudes ya resueltas.

### 2.5. Clasificación de riesgo y prioridad
- Analizar el tipo de documento y su descripción mediante reglas y palabras clave.
- Clasificar el riesgo en niveles bajo, medio y alto.
- Determinar la prioridad considerando el riesgo y la urgencia.
- Mostrar los resultados de la clasificación en la aplicación.

La clasificación implementada es basada en reglas; no utiliza un modelo de inteligencia artificial entrenado.

### 2.6. Historial de movimientos
- Registrar la creación de solicitudes.
- Registrar las decisiones de aprobación o rechazo.
- Asociar los movimientos con el usuario que realizó la acción.
- Consultar las acciones, observaciones y fechas registradas.

### 2.7. Panel principal
- Visualizar información general de las solicitudes.
- Consultar los registros disponibles según los permisos.
- Dar seguimiento a los estados de las solicitudes.

## 3. Flujo principal

1. El usuario inicia sesión.
2. El solicitante registra una solicitud.
3. La aplicación almacena la información y la asocia con el usuario.
4. Se realiza la clasificación basada en reglas para determinar riesgo y prioridad.
5. La solicitud queda registrada con estado pendiente.
6. El revisor legal consulta y analiza la solicitud.
7. El revisor aprueba o rechaza la solicitud y registra observaciones.
8. La aplicación actualiza el estado.
9. La decisión y el usuario responsable quedan registrados en el historial.

## 4. Tecnologías utilizadas

- Python 3.12.
- FastAPI.
- SQLAlchemy.
- SQLite.
- HTML.
- CSS.
- JavaScript.
- Jinja2.
- Git y GitHub.
- Pytest y HTTPX para pruebas automatizadas.

## 5. Estado de implementación

El proyecto cuenta con funcionalidades de autenticación, control de acceso por roles, registro y consulta de solicitudes, revisión legal, aprobación y rechazo, historial de movimientos y clasificación basada en reglas para riesgo y prioridad.

Se desarrollaron pruebas automatizadas para verificar el registro de solicitudes, la consulta de registros inexistentes, la prevención de decisiones duplicadas, la validación de decisiones, la autenticación y los permisos por rol.

## 6. Fuera del alcance de esta versión

- Firma electrónica avanzada.
- Integraciones con plataformas externas.
- Modelo de inteligencia artificial entrenado.
- Automatización avanzada de flujos legales.
- Integración con servicios externos de notificaciones.

## 7. Resultado del MVP

Se cuenta con una aplicación web para gestionar el proceso básico de aprobación de documentos legales, desde el registro y clasificación de solicitudes hasta su revisión, resolución y consulta del historial de movimientos, con autenticación y permisos diferenciados por rol.
