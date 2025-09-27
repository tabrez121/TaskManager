from passlib.context import CryptContext
from datetime import datetime, timedelta
from jose import jwt
from ..core.config import settings

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def _truncate_password_to_72_bytes(password: str) -> str:
    """
    bcrypt limits password to 72 bytes. Truncate safely on UTF-8 byte boundary.
    """
    b = password.encode("utf-8")
    if len(b) <= 72:
        return password
    truncated = b[:72]
    # decode ignoring incomplete trailing bytes so result is valid utf-8
    return truncated.decode("utf-8", "ignore")

def get_password_hash(password: str) -> str:
    pw = _truncate_password_to_72_bytes(password)
    return pwd_context.hash(pw)

def verify_password(plain_password: str, hashed_password: str) -> bool:
    pw = _truncate_password_to_72_bytes(plain_password)
    return pwd_context.verify(pw, hashed_password)

def create_access_token(data: dict, expires_delta: timedelta = None):
    to_encode = data.copy()
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, settings.SECRET_KEY, algorithm=settings.ALGORITHM)
    return encoded_jwt
