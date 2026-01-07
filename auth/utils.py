from typing import Optional

import jwt

from passlib.context import CryptContext

from settings import settings

pwd_context = CryptContext(
    schemes=["pbkdf2_sha256", "des_crypt"],

    deprecated="auto",
)


def hash_password(password: str) -> str:
    return pwd_context.hash(password)


def verify_password(password: str, hashed_password: str) -> bool:
    return pwd_context.verify(password, hashed_password)


def generate_jwt(email: str) -> str:
    return jwt.encode(
        {"email": email},
        key=settings.JWT_SECRET,
        algorithm=settings.JWT_ALGORITHM,
    )


def decode_jwt(auth_token: str) -> Optional[str]:
    try:
        payload = jwt.decode(
            jwt=auth_token,
            key=settings.JWT_SECRET,
            verify=True,
            algorithms=[settings.JWT_ALGORITHM],
        )
    except jwt.DecodeError:
        return None
    return payload.get("email")
