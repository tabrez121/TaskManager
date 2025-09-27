from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from ..db import database, models
from ..schemas import schemas as sch
from ..services import user_service
from typing import List, Optional
from fastapi.security import OAuth2PasswordBearer
from jose import jwt
from ..core.config import settings

router = APIRouter(prefix="/users", tags=["users"])
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")

def get_current_user(db: Session = Depends(database.get_db), token: str = Depends(oauth2_scheme)):
    try:
        payload = jwt.decode(token, settings.SECRET_KEY, algorithms=[settings.ALGORITHM])
        username: str = payload.get("sub")
        if username is None:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid authentication credentials")
    except Exception:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid authentication credentials")
    user = user_service.get_user_by_username(db, username)
    if user is None:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="User not found")
    return user

@router.post("", response_model=sch.UserOut, status_code=status.HTTP_201_CREATED)
def create_user(user_in: sch.UserCreate, db: Session = Depends(database.get_db), current=Depends(get_current_user)):
    # only admin can create other users — allow creating self only (or admin)
    if current.role != "admin" and current.username != user_in.username:
        raise HTTPException(status_code=403, detail="Only admin can create other users")
    try:
        user = user_service.create_user(db, user_in)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    return user

@router.get("/me", response_model=sch.UserOut)
def read_me(current=Depends(get_current_user)):
    return current

@router.get("", response_model=sch.PaginatedUsers)
def list_users(skip: int = 0, limit: int = 100, q: Optional[str] = None, db: Session = Depends(database.get_db), current=Depends(get_current_user)):
    # only admin can list users
    if current.role != "admin":
        raise HTTPException(status_code=403, detail="Only admin can list users")

    result = user_service.list_users(db, skip=skip, limit=limit, search=q)
    if isinstance(result, tuple) and len(result) == 2:
        items, total = result
    else:
        items = result if isinstance(result, list) else []
        total = len(items)

    return {"items": items, "total": total}
