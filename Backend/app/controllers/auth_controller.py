from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from ..db import database
from ..services import user_service, auth_service
from ..schemas import schemas
from fastapi.security import OAuth2PasswordRequestForm
from datetime import timedelta
from jose import jwt
from ..core.config import settings

router = APIRouter(prefix="/auth", tags=["auth"])

@router.post("/login", response_model=schemas.Token)
def login_for_access_token(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(database.get_db)):
    user = user_service.get_user_by_username(db, form_data.username)
    if not user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Incorrect username or password")
    if not auth_service.verify_password(form_data.password, user.hashed_password):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Incorrect username or password")
    access_token_expires = timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = auth_service.create_access_token(data={"sub": user.username}, expires_delta=access_token_expires)
    return {"access_token": access_token, "token_type": "bearer"}

@router.get("/me", response_model=schemas.UserOut)
def me(db: Session = Depends(database.get_db), token: str = Depends(OAuth2PasswordRequestForm)):  # we will implement differently below
    # We will not use OAuth2PasswordRequestForm here. Instead, client should call via token dependency in controllers that use oauth2_scheme.
    raise HTTPException(status_code=501, detail="Use /users/me via authenticated request")
