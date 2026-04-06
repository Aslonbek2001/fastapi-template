# 🚀 FastAPI Modular Monolith Template

A production-ready FastAPI backend template built with **Feature-Based Modular Architecture**, **DDD-inspired layering**, and **Dockerized environment**.

---

## 📌 Overview

This template is designed for building scalable backend applications such as:

* Educational platforms (Courses, Tests, Books)
* SaaS applications
* AI-powered backends
* API-first systems

It provides a clean and reusable foundation for real-world FastAPI projects.

---

## 🏗️ Architecture

This project follows:

* **Modular Monolith**
* **Feature-Based Structure**
* **Layered Architecture**
* **DDD-inspired design**

Each module is structured as:

```
domain/
application/
infrastructure/
presentation/
```

### Layers

* **domain** → Business rules and core logic
* **application** → Use cases and orchestration
* **infrastructure** → Database and external services
* **presentation** → API endpoints

---

## 📁 Project Structure

```
app/
├── config/           # Settings (dev / prod)
├── shared/           # Common utilities (DB, logging, exceptions)
├── modules/          # Feature modules
│   ├── auth/
│   ├── users/
│   ├── courses/
│   ├── enrollments/
│   ├── books/
│   ├── articles/
│   ├── tests/
│   └── notifications/
├── bootstrap/        # App wiring (routers, containers)
└── main.py           # Entry point

docker/
scripts/
alembic/
```

---

## ⚙️ Tech Stack

* FastAPI
* SQLAlchemy
* Alembic
* PostgreSQL
* Pydantic Settings
* Docker

---

## 🔐 Features

* Modular architecture
* Environment-based config (dev / prod)
* Global exception handling
* Structured logging
* Database migrations (Alembic)
* Dockerized setup
* Scalable feature modules

---

## 🐳 Docker Setup

### Run development environment:

```
docker compose -f docker/compose/docker-compose.dev.yml up --build
```

---

## ⚙️ Environment Variables

Example `.env.dev`:

```
APP_ENV=dev

DB_HOST=postgres
DB_PORT=5432
DB_NAME=app_db
DB_USER=postgres
DB_PASSWORD=postgres
```

---

## 🗄️ Database Migrations

Create migration:

```
alembic revision --autogenerate -m "init"
```

Apply migrations:

```
alembic upgrade head
```

---

## 🧠 Development Workflow

1. Create a module inside `modules/`
2. Define:

   * domain
   * application
   * infrastructure
   * presentation
3. Register router in `bootstrap/routers.py`
4. Use services via `containers.py`


---

## 📦 Purpose

This template is built to:

* speed up backend development
* enforce clean architecture
* be reused across multiple projects
* support production-level systems

---

## 🧑‍💻 Author

Built for scalable FastAPI development.

---