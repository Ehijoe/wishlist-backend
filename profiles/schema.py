from pydantic import BaseModel


class Profile(BaseModel):
    name: str
    tagline: str
    bio: str
    slug: str
