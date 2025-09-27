from sqlalchemy.orm import Session
from ..db import models
from ..schemas import schemas
from .auth_service import get_password_hash
from typing import List, Tuple, Optional, Dict, Any

def create_user(db: Session, user_in: schemas.UserCreate):
    # check exists
    existing = db.query(models.User).filter(models.User.username == user_in.username).first()
    if existing:
        raise ValueError("username already exists")
    hashed = get_password_hash(user_in.password)
    user = models.User(username=user_in.username, hashed_password=hashed, role=user_in.role or "user")
    db.add(user)
    db.commit()
    db.refresh(user)
    return user

def get_user_by_username(db: Session, username: str):
    return db.query(models.User).filter(models.User.username == username).first()

def get_user(db: Session, user_id: int):
    return db.query(models.User).filter(models.User.id == user_id).first()

def list_users(db: Session, skip: int = 0, limit: int = 100, search: Optional[str] = None) -> Tuple[List[Dict[str, Any]], int]:
    """
    Return (items, total) where each item is a dict: {id, username, role, created_at}.
    Supports optional case-insensitive search on username via `search`.
    """
    q = db.query(models.User)
    if search:
        # try ilike (case-insensitive) and fall back to contains if ilike fails
        try:
            q = q.filter(models.User.username.ilike(f"%{search}%"))
        except Exception:
            q = q.filter(models.User.username.contains(search))

    total = q.count()
    users = q.order_by(models.User.id).offset(skip).limit(limit).all()

    items = []
    for u in users:
        items.append({
            "id": u.id,
            "username": u.username,
            "role": u.role,
            "created_at": u.created_at,
        })

    return items, total