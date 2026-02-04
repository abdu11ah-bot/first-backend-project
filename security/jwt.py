from datetime import datetime, timedelta
from jose import JWTError, jwt
from core.config import settings

def create_access_token(data: dict, expires_delta: timedelta | None = None) -> str:
    to_endode = data.copy()
    expires = datetime.utcnow() + (expires_delta if expires_delta else timedelta(minutes=15))
    to_endode.update({"exp": expires})
    
    return jwt.encode(to_endode, settings.SECRET_KEY, algorithm=settings.ALGORITHM)

def decode_access_token(token: str) -> dict | None:
    try:
        payload = jwt.decode(token, settings.SECRET_KEY, algorithms=[settings.ALGORITHM])
        return payload
    except JWTError:
        return None

