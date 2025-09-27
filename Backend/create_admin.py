# create_admin.py
from app.db import models
from app.services.auth_service import get_password_hash
from app.db.database import SessionLocal, engine

# ensure tables exist
models.Base.metadata.create_all(bind=engine)

db = SessionLocal()
try:
    existing = db.query(models.User).filter(models.User.username == "admin").first()
    if existing:
        print("admin already exists (id={})".format(existing.id))
    else:
        admin_password = "adminpass"  # change to a secure password
        u = models.User(
            username="admin",
            hashed_password=get_password_hash(admin_password),
            role="admin"
        )
        db.add(u)
        db.commit()
        print("admin created with username='admin'")
finally:
    db.close()
