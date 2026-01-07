from typing import TypedDict
from uuid import UUID


class Profile(TypedDict):
    name: str
    slug: str
    tagline: str
    bio: str
    user_id: UUID
    created_at: int
    updated_at: int
