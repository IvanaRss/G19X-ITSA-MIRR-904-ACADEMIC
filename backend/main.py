
from datetime import datetime, timezone
from enum import Enum
from uuid import uuid4
import os

from starlette.middleware.sessions import SessionMiddleware
from app.routes.auth import (
    router as auth_router,
    obtener_usuario_actual,
    requiere_roles,
)
from fastapi import FastAPI, HTTPException, Depends
from pydantic import BaseModel, Field
from sqlalchemy.orm import Session

from app.database import Base, engine, get_db
from app import models

from pathlib import Path
from fastapi import Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
app = FastAPI(
    title="SIAL - Sistema Inteligente de Aprobaciones Legales",
    description="API para gestionar solicitudes de aprobación de documentos legales.",
    version="0.2.0",
)

SECRET_KEY = os.getenv("SECRET_KEY")
if not SECRET_KEY or len(SECRET_KEY) < 40:
    raise RuntimeError("SECRET_KEY no est? configurada correctamente.")

app.add_middleware(
    SessionMiddleware,
    secret_key=SECRET_KEY,
    same_site="lax",
    https_only=False,
)

app.include_router(auth_router)


@app.on_event("startup")
def iniciar_base_datos():
    Base.metadata.create_all(bind=engine)

BASE_DIR = Path(__file__).resolve().parent / "app"

app.mount(
    "/static",
    StaticFiles(directory=BASE_DIR / "static"),
    name="static"
)

templates = Jinja2Templates(directory=BASE_DIR / "templates")

class Estado(str, Enum):
    PENDIENTE = "pendiente"
    EN_REVISION = "en_revision"
    APROBADA = "aprobada"
    RECHAZADA = "rechazada"


class SolicitudCrear(BaseModel):
    titulo: str = Field(min_length=3, max_length=150)
    tipo_documento: str = Field(min_length=2, max_length=80)
    urgencia: str = Field(pattern="^(baja|media|alta)$")
    descripcion: str = Field(min_length=5, max_length=1000)
    solicitante: str = Field(min_length=2, max_length=120)

class DecisionSolicitud(BaseModel):
    estado: Estado
    observaciones: str = Field(min_length=3, max_length=1000)


def convertir_solicitud(solicitud):
    return {
        "id": solicitud.id,
        "titulo": solicitud.titulo,
        "tipo_documento": solicitud.tipo_documento,
        "urgencia": solicitud.urgencia,
        "descripcion": solicitud.descripcion,
        "solicitante": solicitud.solicitante,
        "estado": solicitud.estado,
        "riesgo": solicitud.riesgo,
        "prioridad": solicitud.prioridad,
        "fecha_creacion": solicitud.fecha_creacion,
        "historial": [
            {
                "accion": movimiento.accion,
                "observaciones": movimiento.observaciones,
                "fecha": movimiento.fecha,
            }
            for movimiento in solicitud.historial
        ],
    }


@app.get("/", include_in_schema=False)
def inicio(
    request: Request,
    usuario=Depends(requiere_roles("administrador", "revisor_legal")),
):
    return templates.TemplateResponse(
        request=request,
        name="dashboard.html",
               context={
            "usuario": usuario,
            "rol": usuario.rol,
            "nombre": usuario.nombre,
        }
    )
@app.get("/nueva-solicitud", include_in_schema=False)
def pagina_nueva_solicitud(
    request: Request,
    usuario=Depends(requiere_roles("administrador", "solicitante")),
):
    return templates.TemplateResponse(
        request=request,
        name="nueva_solicitud.html",
        context={
            "usuario": usuario,
            "rol": usuario.rol,
            "nombre": usuario.nombre,
        }
    )
@app.get("/gestion-solicitudes", include_in_schema=False)
def pagina_solicitudes(
    request: Request,
    usuario=Depends(requiere_roles("administrador", "revisor_legal")),
):
    return templates.TemplateResponse(
        request=request,
        name="solicitudes.html",
        context={}
    )

@app.get("/revision-legal", include_in_schema=False)
def pagina_revision(
    request: Request,
    usuario=Depends(requiere_roles("administrador", "revisor_legal")),
):
    return templates.TemplateResponse(
        request=request,
        name="revision_legal.html",
        context={}
    )


@app.get("/historial", include_in_schema=False)
def pagina_historial(
    request: Request,
    usuario=Depends(requiere_roles("administrador", "revisor_legal")),
):
    return templates.TemplateResponse(
        request=request,
        name="historial.html",
        context={}
    )
@app.get("/mis-solicitudes", include_in_schema=False)
def pagina_mis_solicitudes(
    request: Request,
    usuario=Depends(requiere_roles("solicitante")),
):
    return templates.TemplateResponse(
        request=request,
        name="mis_solicitudes.html",
        context={
            "usuario": usuario,
            "rol": usuario.rol,
            "nombre": usuario.nombre,
        }
    )
@app.get("/api/historial")
def listar_historial(
    usuario=Depends(requiere_roles("administrador", "revisor_legal")),
    db: Session = Depends(get_db),
):
    movimientos = (
        db.query(models.Historial)
        .order_by(models.Historial.fecha.desc())
        .all()
    )

    return [
        {
            "solicitud_id": movimiento.solicitud_id,
            "documento": movimiento.solicitud.titulo,
            "solicitante": movimiento.solicitud.solicitante,
            "accion": movimiento.accion,
            "observaciones": movimiento.observaciones,
            "fecha": movimiento.fecha,
        }
        for movimiento in movimientos
    ]
def calcular_riesgo_prioridad(tipo_documento, descripcion, urgencia):
    texto = f"{tipo_documento} {descripcion}".lower()

    palabras_alto_riesgo = [
        "demanda",
        "litigio",
        "incumplimiento",
        "sancion",
        "sanción",
        "penal",
        "indemnizacion",
        "indemnización",
        "rescisión",
        "rescision",
        "terminación",
        "terminacion",
        "confidencial",
        "datos personales",
        "propiedad intelectual"
    ]

    palabras_riesgo_medio = [
        "contrato",
        "convenio",
        "obligacion",
        "obligación",
        "pago",
        "plazo",
        "renovacion",
        "renovación",
        "responsabilidad",
        "juridico",
        "jurídico"
    ]

    if any(palabra in texto for palabra in palabras_alto_riesgo):
        riesgo = "alto"
    elif (
        any(palabra in texto for palabra in palabras_riesgo_medio)
        or tipo_documento.lower() in ["contrato", "convenio", "documento jurídico"]
    ):
        riesgo = "medio"
    else:
        riesgo = "bajo"

    if riesgo == "alto" or urgencia == "alta":
        prioridad = "alta"
    elif riesgo == "medio" or urgencia == "media":
        prioridad = "media"
    else:
        prioridad = "baja"

    return riesgo, prioridad


@app.post("/solicitudes", status_code=201)
def crear_solicitud(
    datos: SolicitudCrear,
    usuario=Depends(requiere_roles("administrador", "solicitante")),
    db: Session = Depends(get_db),
):
    riesgo, prioridad = calcular_riesgo_prioridad(
        datos.tipo_documento,
        datos.descripcion,
        datos.urgencia
    )

    solicitud = models.Solicitud(
        id=str(uuid4()),
        titulo=datos.titulo,
        tipo_documento=datos.tipo_documento,
        descripcion=datos.descripcion,
        solicitante=usuario.nombre,
        usuario_id=usuario.id,
        estado=Estado.PENDIENTE.value,
        urgencia=datos.urgencia,
        riesgo=riesgo,
        prioridad=prioridad,
    )

    db.add(solicitud)
    db.flush()

    movimiento = models.Historial(
        solicitud_id=solicitud.id,
        usuario_id=usuario.id,
        accion="Solicitud creada",
        observaciones="Registro inicial",
    )

    db.add(movimiento)
    db.commit()
    db.refresh(solicitud)

    return convertir_solicitud(solicitud)


@app.get("/solicitudes")
def listar_solicitudes(
    usuario=Depends(requiere_roles("administrador", "revisor_legal")),
    db: Session = Depends(get_db),
):
    solicitudes = (
        db.query(models.Solicitud)
        .order_by(models.Solicitud.fecha_creacion.desc())
        .all()
    )

    return [convertir_solicitud(s) for s in solicitudes]

@app.get("/api/mis-solicitudes")
def listar_mis_solicitudes(
    usuario=Depends(requiere_roles("solicitante")),
    db: Session = Depends(get_db),
):
    solicitudes = (
        db.query(models.Solicitud)
        .filter(models.Solicitud.usuario_id == usuario.id)
        .order_by(models.Solicitud.fecha_creacion.desc())
        .all()
    )

    return [convertir_solicitud(s) for s in solicitudes]
@app.get("/solicitudes/{solicitud_id}")
def consultar_solicitud(
    solicitud_id: str,
    usuario=Depends(requiere_roles("administrador", "revisor_legal")),
    db: Session = Depends(get_db),
):
    solicitud = db.query(models.Solicitud).filter(
        models.Solicitud.id == solicitud_id
    ).first()

    if solicitud is None:
        raise HTTPException(
            status_code=404,
            detail="Solicitud no encontrada"
        )

    return convertir_solicitud(solicitud)


@app.patch("/solicitudes/{solicitud_id}/decision")
def decidir_solicitud(
    solicitud_id: str,
    decision: DecisionSolicitud,
    usuario=Depends(requiere_roles("revisor_legal")),    db: Session = Depends(get_db),
):
    solicitud = db.query(models.Solicitud).filter(
        models.Solicitud.id == solicitud_id
    ).first()

    if solicitud is None:
        raise HTTPException(
            status_code=404,
            detail="Solicitud no encontrada"
        )

    if solicitud.estado in (
        Estado.APROBADA.value,
        Estado.RECHAZADA.value
    ):
        raise HTTPException(
            status_code=409,
            detail="La solicitud ya tiene una decisión final"
        )

    if decision.estado not in (
        Estado.APROBADA,
        Estado.RECHAZADA
    ):
        raise HTTPException(
            status_code=422,
            detail="La decisión debe ser aprobada o rechazada"
        )

    solicitud.estado = decision.estado.value

    movimiento = models.Historial(
    solicitud_id=solicitud.id,
    usuario_id=usuario.id,
    accion=f"Solicitud {decision.estado.value}",
    observaciones=decision.observaciones,
)
    db.add(movimiento)
    db.commit()
    db.refresh(solicitud)

    return convertir_solicitud(solicitud)
