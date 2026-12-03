from uuid import uuid4
from secrets import token_urlsafe

from pwdlib import PasswordHash

from app.database import SessionLocal
from app.models import Usuario, Solicitud, Historial
from app.clasificacion import calcular_riesgo_prioridad


USUARIOS_DEMO = [
    {
        "nombre": "Administrador Demo",
        "email": "admin.demo@sial.local",
        "rol": "administrador",
    },
    {
        "nombre": "Revisor Demo",
        "email": "revisor.demo@sial.local",
        "rol": "revisor_legal",
    },
    {
        "nombre": "Solicitante Demo",
        "email": "solicitante.demo@sial.local",
        "rol": "solicitante",
    },
]

SOLICITUDES_DEMO = [
    {
        "titulo": "DEMO SIAL - Contrato de prueba",
        "tipo_documento": "Contrato",
        "descripcion": (
            "Se identifico un posible incumplimiento "
            "de obligaciones contractuales."
        ),
        "urgencia": "alta",
        "riesgo": "alto",
        "prioridad": "alta",
    },
    {
        "titulo": "DEMO SIAL - Convenio de prueba",
        "tipo_documento": "Convenio",
        "descripcion": (
            "Convenio con obligaciones y plazos de cumplimiento."
        ),
        "urgencia": "media",
        "riesgo": "medio",
        "prioridad": "media",
    },
    {
        "titulo": "DEMO SIAL - Politica informativa",
        "tipo_documento": "Politica",
        "descripcion": (
            "Documento informativo de caracter general."
        ),
        "urgencia": "baja",
        "riesgo": "bajo",
        "prioridad": "baja",
    },
]


def main():
    db = SessionLocal()
    hasher = PasswordHash.recommended()
    credenciales_nuevas = []

    try:
        usuarios = {}

        for datos in USUARIOS_DEMO:
            usuario = (
                db.query(Usuario)
                .filter(Usuario.email == datos["email"])
                .first()
            )

            if usuario:
                if usuario.rol != datos["rol"]:
                    raise ValueError(
                        f"El usuario {datos['email']} "
                        "ya existe con otro rol."
                    )
                print(f"Usuario existente: {datos['email']}")
            else:
                password = token_urlsafe(18)

                usuario = Usuario(
                    nombre=datos["nombre"],
                    email=datos["email"],
                    password_hash=hasher.hash(password),
                    rol=datos["rol"],
                )

                db.add(usuario)
                credenciales_nuevas.append(
                    (datos["email"], password)
                )
                print(f"Usuario preparado: {datos['email']}")

            usuarios[datos["rol"]] = usuario

        db.flush()

        solicitante = usuarios["solicitante"]

        for datos in SOLICITUDES_DEMO:
            riesgo, prioridad = calcular_riesgo_prioridad(
                datos["tipo_documento"],
                datos["descripcion"],
                datos["urgencia"],
            )

            existente = (
                db.query(Solicitud)
                .filter(Solicitud.titulo == datos["titulo"])
                .first()
            )

            if existente:
                existente.riesgo = riesgo
                existente.prioridad = prioridad
                print(f"Solicitud actualizada: {datos['titulo']}")
                continue

            solicitud = Solicitud(
                id=str(uuid4()),
                titulo=datos["titulo"],
                tipo_documento=datos["tipo_documento"],
                descripcion=datos["descripcion"],
                solicitante=solicitante.nombre,
                usuario_id=solicitante.id,
                estado="pendiente",
                urgencia=datos["urgencia"],
                riesgo=riesgo,
                prioridad=prioridad,
            )

            db.add(solicitud)
            db.flush()

            movimiento = Historial(
                solicitud_id=solicitud.id,
                usuario_id=solicitante.id,
                accion="Solicitud creada",
                observaciones=(
                    "Registro de demostracion generado por seed.py"
                ),
            )

            db.add(movimiento)
            print(f"Solicitud preparada: {datos['titulo']}")

        db.commit()

        print("\nDatos de demostracion preparados correctamente.")

        if credenciales_nuevas:
            print("\nCREDENCIALES DE LOS USUARIOS NUEVOS:")
            for email, password in credenciales_nuevas:
                print(f"Correo: {email}")
                print(f"Contrasena: {password}")
                print("---")
            print("Guarda estas contrasenas en un lugar seguro.")
            print("No las compartas ni las publiques en GitHub.")
        else:
            print("No se crearon usuarios nuevos.")

    except Exception as error:
        db.rollback()
        print("No se pudieron preparar los datos:", type(error).__name__)
        raise

    finally:
        db.close()


if __name__ == "__main__":
    main()
