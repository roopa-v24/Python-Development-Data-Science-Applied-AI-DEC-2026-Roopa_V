# Unit 5.20 — Project Structure and Environment Variables · CLASSWORK PROJECT

Upsynz · An initiative by Xoptooz · Module 5: Backend Development and REST API Development · Week 5

This folder is a complete, professionally structured FastAPI project that combines everything from
Module 5: routers, Pydantic schemas, SQLAlchemy models, PostgreSQL, password hashing, JWT login,
role checks, CORS, settings from environment variables, and automated tests.

## Learning objectives
- Organise a FastAPI project into routers, models, schemas, database and config
- Read settings and secrets from environment variables with pydantic-settings
- Use .env, .env.example and .gitignore correctly
- Run automated tests with pytest and TestClient

## Project structure

```
5.20_Classwork_Project/
├── app/
│   ├── main.py          create the app, CORS, include routers, lifespan (create tables)
│   ├── config.py        Settings class — reads environment variables and .env
│   ├── database.py      engine, SessionLocal, Base, get_db dependency
│   ├── models.py        SQLAlchemy models: User, Course
│   ├── schemas.py       Pydantic schemas: UserCreate/UserOut, CourseCreate/Update/Out, Token
│   ├── security.py      hashing (pwdlib), JWT (PyJWT), get_current_user, require_admin
│   └── routers/
│       ├── auth.py      /auth/register, /auth/token, /auth/me
│       └── courses.py   /courses CRUD (public read, login to write, admin to delete)
├── tests/test_api.py    pytest + TestClient tests for the whole API
├── .env.example         template for your .env (commit this)
├── .gitignore           keeps .env, .venv and databases out of Git
└── requirements.txt
```

## How to run

```bash
cd 5.20_Classwork_Project
python -m venv .venv
.venv\Scripts\activate            # Windows   (macOS/Linux: source .venv/bin/activate)
pip install -r requirements.txt

copy .env.example .env             # macOS/Linux: cp .env.example .env
# edit .env: set DATABASE_URL (PostgreSQL) and a real SECRET_KEY

fastapi dev app/main.py            # or: uvicorn app.main:app --reload
```

Open http://127.0.0.1:8000/docs, then:

1. `POST /auth/register` — the **first** user becomes an admin.
2. Click **Authorize**, log in with that email and password.
3. Create, list, update and delete courses. Register a second user and see the 403 responses.

No PostgreSQL yet? Leave `DATABASE_URL` unset — `config.py` falls back to a local SQLite file.

## Run the tests

```bash
pytest -v                                   # SQLite test database
TEST_DATABASE_URL=postgresql+psycopg://postgres:YOUR_PASSWORD@localhost:5432/upsynz_api pytest -v
```

## Practice exercises (solutions are in the code — find them!)

1. Where is the database URL read from? → `app/config.py` (`Settings.database_url`), used in `app/database.py`.
2. Which file would you change to add a `students` resource? → new model in `models.py`, schemas in
   `schemas.py`, a new `routers/students.py`, and `app.include_router(...)` in `main.py`.
3. Switch to SQLite without changing code → set `DATABASE_URL=sqlite:///./course_api.db` in `.env`.
4. Why does `tests/test_api.py` set `DATABASE_URL` before importing the app? → settings and the engine
   are created at import time; the tests must point them at a test database first.
5. Generate a strong secret → `python -c "import secrets; print(secrets.token_hex(32))"`.

## Quick check
1. **Which file creates the FastAPI app and includes the routers?**  
   Answer: app/main.py.
2. **Where do secrets like SECRET_KEY live?**  
   Answer: In environment variables / the .env file — never in code or Git.
3. **Why commit .env.example but not .env?**  
   Answer: .env holds real secrets; .env.example only shows which variables are needed.
4. **What does APIRouter(prefix='/courses') do?**  
   Answer: Adds /courses to every route in that router and groups them.
5. **How can the same code use SQLite locally and PostgreSQL in production?**  
   Answer: By reading DATABASE_URL from the environment.

## Summary
- Split code by responsibility: main, config, database, models, schemas, security, routers.
- Settings come from the environment via pydantic-settings.
- Commit .env.example, never .env.
- Tests use TestClient and a separate test database.

© 2026 Upsynz. All rights reserved.
