# Modelo de datos de SIAL

## 1. Introduccion

SIAL utiliza SQLite y SQLAlchemy para administrar la informacion. La base de datos contiene tres entidades principales: Usuario, Solicitud e Historial.

## 2. Tabla Usuario

Nombre: `usuarios`

| Campo | Tipo | Descripcion |
|---|---|---|
| id | Integer | Identificador principal |
| nombre | String(120) | Nombre del usuario |
| email | String(150) | Correo electronico unico |
| password_hash | String(255) | Hash de la contrasena |
| rol | String(30) | Rol asignado |

Roles: administrador, revisor_legal y solicitante.

## 3. Tabla Solicitud

Nombre: `solicitudes`

| Campo | Tipo | Descripcion |
|---|---|---|
| id | String(36) | Identificador unico |
| titulo | String(150) | Titulo de la solicitud |
| tipo_documento | String(80) | Tipo de documento |
| descripcion | Text | Descripcion |
| solicitante | String(120) | Nombre del solicitante |
| estado | String(30) | Estado de la solicitud |
| urgencia | String(30) | Nivel de urgencia |
| riesgo | String(30) | Nivel de riesgo |
| prioridad | String(30) | Nivel de prioridad |
| fecha_creacion | DateTime | Fecha de creacion |
| usuario_id | Integer | Usuario que registro la solicitud |

## 4. Tabla Historial

Nombre: `historial`

| Campo | Tipo | Descripcion |
|---|---|---|
| id | Integer | Identificador del movimiento |
| solicitud_id | String(36) | Solicitud relacionada |
| usuario_id | Integer | Usuario responsable |
| accion | String(100) | Accion realizada |
| observaciones | Text | Detalles del movimiento |
| fecha | DateTime | Fecha del movimiento |

## 5. Relaciones

- Un usuario puede registrar varias solicitudes.
- Una solicitud puede contener varios movimientos de historial.
- Un usuario puede realizar varios movimientos.
- Los campos usuario_id admiten valores nulos.

## 6. Diagrama entidad-relacion

Relaciones principales:

- USUARIOS se relaciona con SOLICITUDES.
- USUARIOS se relaciona con HISTORIAL.
- SOLICITUDES se relaciona con HISTORIAL.

## 7. Consideraciones tecnicas

- Las contrasenas se almacenan mediante hashes.
- Los correos electronicos son unicos.
- Las fechas se generan utilizando UTC.
- La relacion entre Solicitud e Historial tiene eliminacion en cascada configurada en SQLAlchemy.
- La base de datos se administra mediante SQLAlchemy.
