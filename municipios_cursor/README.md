# Municipios (Flask + MySQL + MongoDB)

Proyecto base con **buenas prácticas**:

- Factory pattern (`create_app`)
- Blueprints (controladores)
- Config por variables de entorno (`.env`)
- MySQL con SQLAlchemy + migrations
- MongoDB con PyMongo (colección de auditoría)
- Vistas HTML con Bootstrap (Jinja2)

## Requisitos

- Python **3.12.x**
- MySQL (ej. 8.x) y MongoDB (ej. 6/7) corriendo local o en red

## Crear y activar entorno virtual (Windows / PowerShell)

En la carpeta `municipios_cursor`:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Si PowerShell no te deja activar el entorno:

```powershell
Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
```

## Variables de entorno

1) Copia el archivo de ejemplo:

```powershell
Copy-Item .env.example .env
```

2) Edita `.env` con tus credenciales/hosts.

Ejemplo (local):

- `MYSQL_DATABASE_URI=mysql+pymysql://root:password@localhost:3306/municipios?charset=utf8mb4`
- `MONGO_URI=mongodb://localhost:27017`
- `MONGO_DBNAME=municipios`

## Inicializar base de datos MySQL (migrations)

Con el entorno virtual activo:

```powershell
flask --app wsgi db init
flask --app wsgi db migrate -m "create municipios table"
flask --app wsgi db upgrade
```

> Nota: `db init` se ejecuta **una sola vez** (crea la carpeta `migrations/`).

## Arranque del servidor

```powershell
flask --app wsgi run --debug
```

Abrir en el navegador:

- `/` Inicio
- `/municipios` Listado (MySQL)
- `/municipios/crear` Formulario (guarda en MySQL y audita en Mongo)

## Rutas API (health)

- `GET /api/health` → estado básico
- `GET /api/health/db` → verifica conexión MySQL y ping a Mongo

## Estructura (MVC)

- **Modelos**: `app/models/`
  - MySQL: `app/models/mysql/municipio.py`
- **Vistas**: `app/templates/`
- **Controladores**: `app/controllers/`
- **Servicios**: `app/services/`
- **Repositorios**: `app/repositories/`

