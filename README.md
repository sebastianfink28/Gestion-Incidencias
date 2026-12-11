# Gestión de incidencias

API REST para registrar y administrar incidencias, hecha con Python, FastAPI y SQLAlchemy.

## Cómo ejecutarlo

    pip install -r requirements.txt
    uvicorn main:app --reload

Documentación interactiva: http://127.0.0.1:8000/docs

Por defecto usa SQLite. Para PostgreSQL, definir la variable de entorno:

    DATABASE_URL=postgresql+psycopg2://usuario:clave@localhost:5432/incidencias

## Endpoints

| Método | Ruta | Acción |
|---|---|---|
| POST | /incidencias | Crear |
| GET | /incidencias?estado=abierta | Listar y filtrar |
| GET | /incidencias/{id} | Consultar |
| PATCH | /incidencias/{id} | Cambiar estado |
| DELETE | /incidencias/{id} | Borrar |

## Pruebas

    python -m pytest
