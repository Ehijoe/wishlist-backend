from typing import TypedDict


class User(TypedDict):
    email: str
    hashed_password: str
    is_active: bool
    created_at: int
    updated_at: int
