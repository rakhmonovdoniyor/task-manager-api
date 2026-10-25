import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.main import app
from app.database import Base, get_db

engine = create_engine(
    "sqlite://",
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
)
TestingSession = sessionmaker(bind=engine, autoflush=False, autocommit=False)


def override_get_db():
    db = TestingSession()
    try:
        yield db
    finally:
        db.close()


app.dependency_overrides[get_db] = override_get_db


@pytest.fixture(autouse=True)
def clean_db():
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)
    yield


client = TestClient(app)


def auth_headers(username="ali", password="secret123"):
    """Ro'yxatdan o'tadi, login qiladi va Authorization header qaytaradi."""
    client.post("/register", json={"username": username, "password": password})
    r = client.post("/login", data={"username": username, "password": password})
    return {"Authorization": f"Bearer {r.json()['access_token']}"}


# ---------- Auth ----------
def test_register_and_login():
    r = client.post("/register", json={"username": "ali", "password": "secret123"})
    assert r.status_code == 201
    assert "password" not in r.json()
    r = client.post("/login", data={"username": "ali", "password": "secret123"})
    assert r.status_code == 200
    assert r.json()["token_type"] == "bearer"


def test_register_duplicate_username():
    client.post("/register", json={"username": "ali", "password": "secret123"})
    r = client.post("/register", json={"username": "ali", "password": "other123"})
    assert r.status_code == 400


def test_login_wrong_password():
    client.post("/register", json={"username": "ali", "password": "secret123"})
    r = client.post("/login", data={"username": "ali", "password": "xato"})
    assert r.status_code == 401


def test_tasks_require_token():
    assert client.get("/tasks").status_code == 401
    assert client.post("/tasks", json={"title": "A"}).status_code == 401


def test_invalid_token_rejected():
    r = client.get("/tasks", headers={"Authorization": "Bearer yolgon.token.bor"})
    assert r.status_code == 401


# ---------- Tasks ----------
def test_create_task():
    h = auth_headers()
    r = client.post("/tasks", json={"title": "Python o'rganish"}, headers=h)
    assert r.status_code == 201
    assert r.json()["completed"] is False


def test_create_task_validation_error():
    h = auth_headers()
    assert client.post("/tasks", json={"title": ""}, headers=h).status_code == 422


def test_list_and_filter_tasks():
    h = auth_headers()
    client.post("/tasks", json={"title": "A"}, headers=h)
    t2 = client.post("/tasks", json={"title": "B"}, headers=h).json()
    client.patch(f"/tasks/{t2['id']}", json={"completed": True}, headers=h)

    assert len(client.get("/tasks", headers=h).json()) == 2
    done = client.get("/tasks", params={"completed": True}, headers=h).json()
    assert len(done) == 1 and done[0]["title"] == "B"


def test_get_task_not_found():
    h = auth_headers()
    assert client.get("/tasks/999", headers=h).status_code == 404


def test_update_task_partial():
    h = auth_headers()
    t = client.post("/tasks", json={"title": "Eski", "description": "tavsif"}, headers=h).json()
    r = client.patch(f"/tasks/{t['id']}", json={"title": "Yangi"}, headers=h)
    assert r.status_code == 200
    assert r.json()["title"] == "Yangi"
    assert r.json()["description"] == "tavsif"


def test_delete_task():
    h = auth_headers()
    t = client.post("/tasks", json={"title": "O'chiriladi"}, headers=h).json()
    assert client.delete(f"/tasks/{t['id']}", headers=h).status_code == 204
    assert client.get(f"/tasks/{t['id']}", headers=h).status_code == 404


# ---------- Egalik ----------
def test_users_only_see_own_tasks():
    h1 = auth_headers("ali")
    h2 = auth_headers("vali")
    t = client.post("/tasks", json={"title": "Alining vazifasi"}, headers=h1).json()

    assert client.get("/tasks", headers=h2).json() == []
    assert client.get(f"/tasks/{t['id']}", headers=h2).status_code == 404
    assert client.patch(f"/tasks/{t['id']}", json={"title": "X"}, headers=h2).status_code == 404
    assert client.delete(f"/tasks/{t['id']}", headers=h2).status_code == 404
    # Alida esa hali bor
    assert client.get(f"/tasks/{t['id']}", headers=h1).status_code == 200
