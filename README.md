# Todo API

API REST para gestionar tareas personales, construida con **FastAPI**. Cada usuario se registra, inicia sesión con JWT y administra únicamente sus propias tareas.

## Tecnologías

- Python 3
- FastAPI
- SQLAlchemy (SQLite)
- JWT (python-jose) y hash de contraseñas con bcrypt
- Pytest
- SQLAlchemy con PostgreSQL (SQLite para pruebas)
- Docker y Docker Compose

## Funcionalidades

- Registro e inicio de sesión de usuarios
- Autenticación con token JWT
- CRUD completo de tareas (crear, listar, ver, editar y borrar)
- Cada usuario solo accede a sus propias tareas
- Documentación automática con Swagger

## Documentación de la API

![Swagger](docs/swagger.png)

## Instalación

```bash
git clone https://github.com/GFrankM/Api-de-Tareas.git
cd todo-api
python -m venv venv
venv\Scripts\activate      # en Windows
pip install -r requirements.txt
```

Crea un archivo `.env` basado en `.env.example` y define tu `SECRET_KEY`. Puedes generar una con:

```bash
python -c "import secrets; print(secrets.token_hex(32))"
```

## Ejecución

```bash
uvicorn app.main:app --reload
```
### Con Docker

```bash
docker compose up --build
```

La API quedará en `http://127.0.0.1:8000/docs`.

Abre `http://127.0.0.1:8000/docs` para probar la API.

## 10 pruebas automatizadas con pytest (registro, login, CRUD y aislamiento entre usuarios)

```bash
pytest
```

## Endpoints principales

| Método | Ruta | Descripción |
|---|---|---|
| POST | `/users/register` | Registrar usuario |
| POST | `/users/login` | Iniciar sesión |
| GET | `/tasks/` | Listar tus tareas |
| POST | `/tasks/` | Crear tarea |
| GET | `/tasks/{id}` | Ver una tarea |
| PUT | `/tasks/{id}` | Editar tarea |
| DELETE | `/tasks/{id}` | Borrar tarea |

## Autor

Frank, [GitHub](https://github.com/GFrankM)