import os
import yagmail
from itsdangerous import URLSafeTimedSerializer, BadSignature, SignatureExpired
from database import db
from models.personaModel import Persona
from models.usuarioModel import Usuario

RESET_SALT = "password-reset-v1"

def _serializer():
    from app import api
    return URLSafeTimedSerializer(api.config["SECRET_KEY"])

def solicitar_recuperacion(correo):
    persona = Persona.query.filter_by(correo=correo).first()
    # Respuesta genérica para no revelar qué correos tienen cuenta.
    if not persona or not persona.usuarios:
        return
    usuario = persona.usuarios[0]
    token = _serializer().dumps(usuario.idUsuario, salt=RESET_SALT)
    base = os.getenv("FRONTEND_URL", "http://localhost:5173").rstrip("/")
    link = f"{base}/restablecer-contrasena?token={token}"
    remitente, clave = os.getenv("USERNAME_CORREO"), os.getenv("PASSWORD_CORREO")
    if not remitente or not clave:
        raise RuntimeError("Configura USERNAME_CORREO y PASSWORD_CORREO en .env")
    yagmail.SMTP(user=remitente, password=clave, host="smtp.gmail.com", port=465).send(
        to=correo, subject="Recuperación de contraseña",
        contents=f"Solicitaste cambiar tu contraseña. El enlace vence en 30 minutos: {link}"
    )

def restablecer_contrasena(token, nueva_password):
    try:
        user_id = _serializer().loads(token, salt=RESET_SALT, max_age=1800)
    except SignatureExpired:
        return {"error": "El enlace venció. Solicita uno nuevo."}, 400
    except BadSignature:
        return {"error": "El enlace no es válido."}, 400
    usuario = db.session.get(Usuario, int(user_id))
    if not usuario:
        return {"error": "Usuario no encontrado."}, 404
    usuario.setPassword(nueva_password)
    db.session.commit()
    return {"mensaje": "Contraseña actualizada. Ya puedes iniciar sesión."}, 200
