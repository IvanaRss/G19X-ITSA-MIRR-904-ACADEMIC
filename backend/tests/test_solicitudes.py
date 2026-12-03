import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool
from pwdlib import PasswordHash

from app.database import Base, get_db
from app.models import Usuario
from main import app


TEST_PASSWORD = "PruebaSegura123!"


@pytest.fixture
def client():
    # Base de datos temporal independiente de sial.db
    test_engine = create_engine(
        "sqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )

    TestingSessionLocal = sessionmaker(
        autocommit=False,
        autoflush=False,
        bind=test_engine,
    )

    Base.metadata.create_all(bind=test_engine)

    def override_get_db():
        db = TestingSessionLocal()
        try:
            yield db
        finally:
            db.close()

    app.dependency_overrides[get_db] = override_get_db

    # Crear usuarios ficticios para las pruebas
    db = TestingSessionLocal()
    hasher = PasswordHash.recommended()

    usuarios = [
        Usuario(
            nombre="Administrador de prueba",
            email="admin.prueba@sial.test",
            password_hash=hasher.hash(TEST_PASSWORD),
            rol="administrador",
        ),
        Usuario(
            nombre="Revisor de prueba",
            email="revisor.prueba@sial.test",
            password_hash=hasher.hash(TEST_PASSWORD),
            rol="revisor_legal",
        ),
        Usuario(
            nombre="Solicitante de prueba",
            email="solicitante.prueba@sial.test",
            password_hash=hasher.hash(TEST_PASSWORD),
            rol="solicitante",
        ),
    ]

    db.add_all(usuarios)
    db.commit()
    db.close()

    test_client = TestClient(app)

    yield test_client

    test_client.close()
    app.dependency_overrides.clear()
    Base.metadata.drop_all(bind=test_engine)
    test_engine.dispose()


def iniciar_sesion(client, email):
    respuesta = client.post(
        "/login",
        data={
            "email": email,
            "password": TEST_PASSWORD,
        },
        follow_redirects=False,
    )
    assert respuesta.status_code == 303


def crear_solicitud(client):
    iniciar_sesion(client, "solicitante.prueba@sial.test")

    return client.post(
        "/solicitudes",
        json={
            "titulo": "Contrato de prueba",
            "tipo_documento": "Contrato",
            "urgencia": "alta",
            "descripcion": "Documento de prueba para verificar el funcionamiento.",
            "solicitante": "Solicitante de prueba",
        },
    )


def test_crear_solicitud_responde_201(client):
    respuesta = crear_solicitud(client)

    assert respuesta.status_code == 201
    assert respuesta.json()["riesgo"] == "medio"
    assert respuesta.json()["prioridad"] == "alta"


def test_consultar_solicitud_inexistente_responde_404(client):
    iniciar_sesion(client, "revisor.prueba@sial.test")

    respuesta = client.get("/solicitudes/no-existe")

    assert respuesta.status_code == 404


def test_decidir_dos_veces_responde_409(client):
    creacion = crear_solicitud(client)
    assert creacion.status_code == 201

    solicitud_id = creacion.json()["id"]

    iniciar_sesion(client, "revisor.prueba@sial.test")

    primera = client.patch(
        f"/solicitudes/{solicitud_id}/decision",
        json={
            "estado": "aprobada",
            "observaciones": "Primera decisión de prueba.",
        },
    )

    segunda = client.patch(
        f"/solicitudes/{solicitud_id}/decision",
        json={
            "estado": "rechazada",
            "observaciones": "Segunda decisión de prueba.",
        },
    )

    assert primera.status_code == 200
    assert segunda.status_code == 409


def test_decision_invalida_responde_422(client):
    creacion = crear_solicitud(client)
    assert creacion.status_code == 201

    solicitud_id = creacion.json()["id"]

    iniciar_sesion(client, "revisor.prueba@sial.test")

    respuesta = client.patch(
        f"/solicitudes/{solicitud_id}/decision",
        json={
            "estado": "en_revision",
            "observaciones": "Estado no permitido.",
        },
    )

    assert respuesta.status_code == 422


def test_sin_sesion_responde_401(client):
    respuesta = client.post(
        "/solicitudes",
        json={
            "titulo": "Solicitud sin sesión",
            "tipo_documento": "Contrato",
            "urgencia": "media",
            "descripcion": "Prueba de acceso sin iniciar sesión.",
            "solicitante": "Usuario sin sesión",
        },
    )

    assert respuesta.status_code == 401


def test_solicitante_no_puede_decidir_responde_403(client):
    creacion = crear_solicitud(client)
    assert creacion.status_code == 201

    solicitud_id = creacion.json()["id"]

    iniciar_sesion(client, "solicitante.prueba@sial.test")

    respuesta = client.patch(
        f"/solicitudes/{solicitud_id}/decision",
        json={
            "estado": "aprobada",
            "observaciones": "Intento de decisión no autorizado.",
        },
    )

    assert respuesta.status_code == 403
