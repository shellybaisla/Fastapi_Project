# Task Management API

![Python](https://img.shields.io/badge/Python-3.13-3776AB?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-0.141-009688?logo=fastapi&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-4169E1?logo=postgresql&logoColor=white)

A REST API for managing personal tasks, built with FastAPI and PostgreSQL. Users sign up, log in with JWT authentication, and create, update and delete their own tasks. Each user's tasks are kept separate from everyone else's.

## Features

- **JWT authentication.** Tokens expire after 30 minutes.
- **Secure passwords.** Passwords are hashed with Argon2.
- **Per-user tasks.** Users can only see and change their own tasks.
- **Login rate limiting.** Each IP gets 3 login attempts per minute.
- **Layered architecture.** Code is split into routes, controllers, services, repositories and models.
- **Database migrations** with Alembic.

## Tech Stack

**Backend:** FastAPI · Uvicorn · Pydantic v2
**Database:** PostgreSQL · SQLAlchemy 2.0 · Alembic
**Security:** PyJWT · pwdlib (Argon2) · slowapi

## Endpoints

| Method | Endpoint           | Description            | Auth |
| ------ | ------------------ | ---------------------- | :--: |
| POST   | `/auth/register`   | Register a new user    |      |
| POST   | `/auth/login`      | Log in and get a JWT   |      |
| GET    | `/users/is_auth`   | Get the current user   |  ✓   |
| POST   | `/tasks`           | Create a task          |  ✓   |
| GET    | `/tasks`           | List your tasks        |  ✓   |
| GET    | `/tasks/{task_id}` | Get a task             |  ✓   |
| PUT    | `/tasks/{task_id}` | Update a task          |  ✓   |
| DELETE | `/tasks/{task_id}` | Delete a task          |  ✓   |

Protected endpoints need this header: `Authorization: Bearer <token>`

## Getting Started

**Prerequisites:** Python 3.10+ and PostgreSQL

```bash
git clone <your-repository-url>
cd api_folder_structure

python -m venv env
.\env\Scripts\Activate.ps1        # Windows
source env/bin/activate           # macOS / Linux

pip install -r requirements.txt
pip install slowapi
```

Create a `.env` file in the project root:

```env
DB_CONNECTION="postgresql://<user>:<password>@localhost:5432/<database>"
SECRET_KEY="<long-random-secret>"
ALGORITHM="HS256"
EXP_TIME=30
```

The app creates the database tables when it starts. On a fresh database, also run `alembic stamp head`.

## Run

```bash
uvicorn app.main:app --reload
```

The API runs at **http://127.0.0.1:8000**.

## API Documentation

- **Swagger UI:** http://127.0.0.1:8000/docs
- **ReDoc:** http://127.0.0.1:8000/redoc

## Project Structure

```
app/
├── api/v1/         # Route definitions (auth, users, tasks)
├── controllers/    # Request handling
├── services/       # Business logic
├── repositories/   # Database queries
├── models/         # SQLAlchemy models
├── schemas/        # Pydantic schemas
└── core/           # Config, database, security, rate limiting
migrations/         # Alembic migrations
```
