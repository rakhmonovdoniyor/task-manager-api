# Task Manager API

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?logo=fastapi&logoColor=white)
![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-D71F00?logo=sqlalchemy&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-003B57?logo=sqlite&logoColor=white)
![Tests](https://img.shields.io/badge/tests-pytest-0A9EDC?logo=pytest&logoColor=white)

A RESTful task management API built with **FastAPI**, **SQLAlchemy** and **SQLite**. Users register, log in with JWT authentication, and manage their own tasks. Each user can only see and modify their own data.

Interactive API documentation (Swagger UI) is generated automatically at `/docs`.

## Features

- **JWT authentication**: registration, login and token-based access (tokens expire after 30 minutes)
- **Secure password storage**: passwords are hashed with bcrypt and never stored in plain text
- **Per-user data isolation**: users can only read and change their own tasks
- **Full task CRUD**: create, read, partially update (`PATCH`) and delete tasks
- **Input validation**: request data is validated with Pydantic and invalid input returns `422` errors
- **Filtering and pagination**: `?completed=true`, `skip` and `limit` query parameters
- **Automated tests**: pytest suite running against a separate in-memory database
- **Auto-generated docs**: Swagger UI at `/docs`

## Tech Stack

| Layer | Technology |
|---|---|
| Framework | FastAPI |
| ORM | SQLAlchemy |
| Database | SQLite |
| Validation | Pydantic |
| Auth | JWT, bcrypt |
| Testing | pytest |
| Server | Uvicorn |

## Getting Started

### Installation

```bash
# 1. Clone the repository
git clone https://github.com/rakhmonovdoniyor/task-manager-api.git
cd task-manager-api

# 2. Create and activate a virtual environment
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt
```

### Configuration

Set the `SECRET_KEY` environment variable used to sign JWT tokens:

```bash
export SECRET_KEY="your-long-random-secret"   # Windows (PowerShell): $env:SECRET_KEY="..."
```

> **Note:** `app/auth.py` contains a default key for local development only. Always set your own `SECRET_KEY` outside of development.

### Run the server

```bash
uvicorn app.main:app --reload
```

Open <http://127.0.0.1:8000/docs> in your browser to explore and try the API.

## Authentication Flow

1. Create an account with `POST /register`.
2. Log in with `POST /login` to receive an access token.
3. Send the token in the `Authorization` header on all `/tasks` requests:

```
Authorization: Bearer <your_token>
```

In Swagger UI, you can also use the **Authorize** button to apply the token to all requests.

## API Endpoints

| Method | Endpoint | Description | Auth required |
|---|---|---|---|
| `POST` | `/register` | Register a new user | No |
| `POST` | `/login` | Log in and receive a JWT token | No |
| `POST` | `/tasks` | Create a new task | Yes |
| `GET` | `/tasks` | List your tasks (supports filtering and pagination) | Yes |
| `GET` | `/tasks/{id}` | Get a single task | Yes |
| `PATCH` | `/tasks/{id}` | Partially update a task | Yes |
| `DELETE` | `/tasks/{id}` | Delete a task | Yes |

### Query parameters for `GET /tasks`

| Parameter | Description | Example |
|---|---|---|
| `completed` | Filter by completion status | `/tasks?completed=true` |
| `skip` | Number of items to skip | `/tasks?skip=10` |
| `limit` | Maximum number of items to return | `/tasks?limit=20` |

## Running Tests

Tests use a separate in-memory database, so your development data is never touched.

```bash
pytest -v
```

## Project Structure

```
task-manager-api/
├── app/
│   ├── main.py        # API endpoints
│   ├── models.py      # SQLAlchemy models
│   ├── schemas.py     # Pydantic schemas
│   ├── auth.py        # Password hashing, JWT creation and verification
│   └── database.py    # Database connection and session
├── tests/
│   └── test_tasks.py  # API tests
└── requirements.txt
```

## Roadmap

- [ ] Alembic database migrations
- [ ] Refresh tokens
- [ ] Docker support
- [ ] PostgreSQL support

## Author

**Doniyor Rakhmonov**
GitHub: [@rakhmonovdoniyor](https://github.com/rakhmonovdoniyor)
