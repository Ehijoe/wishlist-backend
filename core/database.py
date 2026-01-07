from typing import Annotated

from fastapi import Depends
from pymongo import AsyncMongoClient
from pymongo.server_api import ServerApi

from settings import settings


def get_db_client() -> AsyncMongoClient:
    client = AsyncMongoClient(
        settings.MONGO_CONNECTION_URI,
        server_api=ServerApi("1"),
        uuidrepresentation="standard",
    )
    return client

DBClient = Annotated[AsyncMongoClient, Depends(get_db_client)]
