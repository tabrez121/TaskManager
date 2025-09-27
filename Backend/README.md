# create + activate venv (one time)
python -m venv venv
.\venv\Scripts\Activate.ps1

# install dependencies (if you have requirements.txt)
pip install -r requirements.txt
# or basic deps
pip install fastapi uvicorn sqlalchemy pydantic==2.* passlib[bcrypt] python-jose[cryptography] python-dotenv

# create DB tables and admin
python create_admin.py

# run dev server
uvicorn app.main:app --reload --port 8000


       ----or----

# Task Manager — Backend

This is the FastAPI backend for the Task Manager project.

## Features
- REST API for users and tasks
- JWT-based authentication
- Role-based access control (user / admin)
- Server-side pagination and search
- SQLite by default (configurable via `DATABASE_URL`)
- Prime-ready JSON responses with creator/assignee names

---

## Quick start (Windows)

> These instructions assume you're on Windows and will use a Python venv. If you use macOS / Linux, substitute `source venv/bin/activate` for the venv activation step.

### 1. Prerequisites
- Python 3.11+ installed and available on PATH
- Node (only for frontend) — not required for backend-only work
- `git` (optional)

### 2. Create & activate virtual environment

Open PowerShell (or CMD) in the `Backend` directory:

PowerShell:
```powershell
cd C:\path\to\TaskManager\Backend
python -m venv venv
.\venv\Scripts\Activate.ps1    # PowerShell
# or
.\venv\Scripts\activate.bat    # CMD

----------------------------------------------------------


# create_admin.py
"""
Create DB tables (if missing) and seed a development admin user.

Usage:
  - python create_admin.py
  - Edit ADMIN_USERNAME / ADMIN_PASSWORD below before running in production.
"""

from app.db import models
from app.db.database import engine, SessionLocal
from app.services.auth_service import get_password_hash

ADMIN_USERNAME = "admin"
ADMIN_PASSWORD = "adminpass"   # change to something secure for any non-dev use
ADMIN_ROLE = "admin"

def create_tables():
    models.Base.metadata.create_all(bind=engine)
    print("Database tables created/verified.")

def create_admin():
    db = SessionLocal()
    try:
        existing = db.query(models.User).filter(models.User.username == ADMIN_USERNAME).first()
        if existing:
            print(f"Admin user already exists: username='{ADMIN_USERNAME}' (id={existing.id})")
            return
        hashed = get_password_hash(ADMIN_PASSWORD)
        admin = models.User(username=ADMIN_USERNAME, hashed_password=hashed, role=ADMIN_ROLE)
        db.add(admin)
        db.commit()
        db.refresh(admin)
        print(f"Admin created: username='{ADMIN_USERNAME}' password='{ADMIN_PASSWORD}' id={admin.id}")
    finally:
        db.close()

if __name__ == "__main__":
    create_tables()
    create_admin()
