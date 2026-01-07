from typing import TypedDict
from uuid import UUID


class User(TypedDict):
    email: str
    uid: UUID
    hashed_password: str
    is_active: bool
    created_at: int
    updated_at: int
