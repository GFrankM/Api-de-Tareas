from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.main import app
from app.database import Base, get_db

# Base de datos de prueba en memoria
engine = create_engine(
    "sqlite://",
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
)
TestingSession = sessionmaker(bind=engine, autocommit=False, autoflush=False)


def override_get_db():
    db = TestingSession()
    try:
        yield db
    finally:
        db.close()


app.dependency_overrides[get_db] = override_get_db
client = TestClient(app)


def setup_function():
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)


def register(email="test@correo.com", password="123456"):
    return client.post("/users/register", json={"email": email, "password": password})


def login(email="test@correo.com", password="123456"):
    return client.post("/users/login", data={"username": email, "password": password})


def auth_headers(email="test@correo.com"):
    register(email)
    token = login(email).json()["access_token"]
    return {"Authorization": f"Bearer {token}"}


def test_root():
    assert client.get("/").status_code == 200


def test_register_ok():
    r = register()
    assert r.status_code == 201
    assert r.json()["email"] == "test@correo.com"
    assert "password" not in r.json()


def test_register_duplicate_email():
    register()
    assert register().status_code == 400


def test_login_ok():
    register()
    r = login()
    assert r.status_code == 200
    assert "access_token" in r.json()


def test_login_wrong_password():
    register()
    assert login(password="incorrecta").status_code == 401


def test_tasks_requires_auth():
    assert client.get("/tasks/").status_code == 401


def test_create_and_list_tasks():
    h = auth_headers()
    r = client.post("/tasks/", json={"title": "Tarea 1"}, headers=h)
    assert r.status_code == 201
    assert r.json()["completed"] is False

    r = client.get("/tasks/", headers=h)
    assert r.status_code == 200
    assert len(r.json()) == 1


def test_update_task():
    h = auth_headers()
    task_id = client.post("/tasks/", json={"title": "Tarea"}, headers=h).json()["id"]
    r = client.put(f"/tasks/{task_id}", json={"completed": True}, headers=h)
    assert r.status_code == 200
    assert r.json()["completed"] is True
    assert r.json()["title"] == "Tarea"


def test_delete_task():
    h = auth_headers()
    task_id = client.post("/tasks/", json={"title": "Tarea"}, headers=h).json()["id"]
    assert client.delete(f"/tasks/{task_id}", headers=h).status_code == 204
    assert client.get(f"/tasks/{task_id}", headers=h).status_code == 404


def test_user_cannot_see_other_users_tasks():
    h1 = auth_headers("uno@correo.com")
    h2 = auth_headers("dos@correo.com")
    task_id = client.post("/tasks/", json={"title": "Privada"}, headers=h1).json()["id"]

    assert client.get(f"/tasks/{task_id}", headers=h2).status_code == 404
    assert client.get("/tasks/", headers=h2).json() == []