# Inicio local (Windows / PowerShell)

## Supabase
1. Crea un proyecto Supabase. En **Project Settings > Database** copia los datos de conexión PostgreSQL al `.env` (si tu red no conecta por IPv6, usa el pooler Session de Supabase y sus host/puerto/usuario).
2. En **Project Settings > API** copia Project URL y la publishable/anon key. No pongas `service_role` en frontend ni la compartas.
3. En **Storage**, crea el bucket público `fotosUsuarios` para que funcionen las URLs de perfil. Nunca pongas claves reales en Git.
4. Crea `.env` copiando `.env.example` y reemplazando todos los valores de ejemplo.

## Backend
Desde la carpeta `GestionUsuariosSENABackend-master`:
```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
python app.py
```
La API queda en `http://localhost:5000`. `app.py` crea las tablas al arrancar. Gmail requiere verificación en dos pasos y contraseña de aplicación.

## Frontend
Desde la carpeta del frontend (la que contiene `package.json`):
```powershell
npm install
Copy-Item .env.example .env
npm run dev
```
Abre la URL que indique Vite, normalmente `http://localhost:5173`.

## Postman
- Registro: `POST http://localhost:5000/api/usuarios`, Body > form-data: `identificacion`, `nombres`, `apellidos`, `correo`, `username`, `tipo` (Aprendiz o Instructor); opcional `fileFoto` tipo File.
- Login: `POST /api/auth/login`, JSON `{ "username": "usuario", "password": "clave recibida por correo" }`.
- Solicitar recuperación: `POST /api/auth/forgot-password`, JSON `{ "correo": "tu_correo@gmail.com" }`. Revisa correo y copia el token del enlace.
- Cambiar clave: `POST /api/auth/reset-password`, JSON `{ "token": "TOKEN_DEL_ENLACE", "password": "NuevaClave123" }`. El enlace vence en 30 minutos.
- Usuarios protegidos: `GET /api/usuarios`, Authorization > Bearer Token, pega `tokenAcceso` del login.

La clave anterior nunca se devuelve en API. Para la demo, confirma primero que conexión PostgreSQL, bucket y correo estén configurados; no es posible incluir tus secretos privados en estos archivos.
