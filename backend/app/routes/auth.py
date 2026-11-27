from pathlib import Path

from fastapi import APIRouter, Depends, Form, Request, HTTPException
from fastapi.responses import RedirectResponse
from fastapi.templating import Jinja2Templates
from pwdlib import PasswordHash
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Usuario

router = APIRouter()
BASE_DIR = Path(__file__).resolve().parents[1]
templates = Jinja2Templates(directory=BASE_DIR / "templates")
password_hash = PasswordHash.recommended()

@router.get("/login", include_in_schema=False)
def pagina_login(request: Request):
    if request.session.get("usuario_id"):
        return RedirectResponse("/", status_code=303)

    return templates.TemplateResponse(
        request=request,
        name="login.html",
        context={"error": None},
    )


@router.post("/login", include_in_schema=False)
def iniciar_sesion(
    request: Request,
    email: str = Form(...),
    password: str = Form(...),
    db: Session = Depends(get_db),
):
    correo = email.strip().lower()
    usuario = db.query(Usuario).filter(Usuario.email == correo).first()

    if not usuario or not password_hash.verify(
        password, usuario.password_hash
    ):
        return templates.TemplateResponse(
            request=request,
            name="login.html",
            context={"error": "Correo o contraseña incorrectos."},
            status_code=401,
        )

    # Credenciales correctas: guardar la sesión
    request.session.clear()
    request.session["usuario_id"] = usuario.id

    # Enviar al usuario a la pantalla correspondiente
    if usuario.rol == "solicitante":
        destino = "/mis-solicitudes"
    else:
        destino = "/"

    return RedirectResponse(destino, status_code=303)

@router.post("/logout", include_in_schema=False)
def cerrar_sesion(request: Request):
    request.session.clear()
    return RedirectResponse("/login", status_code=303)

def obtener_usuario_actual(
    request: Request,
    db: Session = Depends(get_db),
):
    usuario_id = request.session.get("usuario_id")

    if not usuario_id:
        raise HTTPException(
            status_code=401,
            detail="Debes iniciar sesión."
        )

    usuario = db.query(Usuario).filter(
        Usuario.id == usuario_id
    ).first()

    if not usuario:
        request.session.clear()
        raise HTTPException(
            status_code=401,
            detail="Sesión no válida."
        )

    return usuario


def requiere_roles(*roles_permitidos):
    def verificar_rol(
        usuario: Usuario = Depends(obtener_usuario_actual),
    ):
        if usuario.rol not in roles_permitidos:
            raise HTTPException(
                status_code=403,
                detail="No tienes permisos para realizar esta acción."
            )

        return usuario

    return verificar_rol
