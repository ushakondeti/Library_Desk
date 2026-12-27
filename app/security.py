from datetime import datetime, timedelta, timezone
from re import sub

import jwt
from pwdlib import PasswordHash
from app.config import Settings

ALGORITHM = "HS256"
password_hash = PasswordHash.recommended() # Argon2

def hash_password(password: str) -> str:
    return password_hash.hash(password)

def verify_password(plain: str, hashed: str) -> bool:
    return password_hash.verify(plain, hashed)

def create_access_token(user_id: int) -> str:
    expire = datetime.now(timezone.utc) + timedelta(minutes=Settings().access_token_minutes)
    payload = {"sub": str(user_id), "exp": expire}
    return jwt.encode(payload, Settings().secret_key, algorithm=ALGORITHM)

def decode_access_token(token: str)-> int | None:
    """Return the user id inside the token, or None if the token is invalid or expired."""
    try:
        payload = jwt.decode(token, Settings().secret_key, algorithms=[ALGORITHM])
        return int(payload["sub"])
    except (jwt.InvalidTokenError, KeyError, ValueError):
        return None