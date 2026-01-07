from typing import Annotated

from fastapi import HTTPException, Cookie, Depends

from auth.utils import decode_jwt, generate_jwt
from auth.models import User
from core.database import DBClient
from settings import settings


def get_default_cookie_for_dev():
    if settings.ENVIRONMENT == "local":
        return generate_jwt("ehijoe@wishlist.org")
    return None


async def get_user_details(auth_token: Annotated[str | None, Cookie(default_factory=get_default_cookie_for_dev)], db_client: DBClient) -> User:
    if auth_token is None:
        raise HTTPException(status_code=401, detail="Please login again")

    email = decode_jwt(auth_token)

    db = db_client[settings.MONGO_DATABASE]
    collection = db["users"]

    user_document = await collection.find_one({"email": email}, max_time_ms=100)
    return User(user_document)


CurrentUser = Annotated[User, Depends(get_user_details)]
