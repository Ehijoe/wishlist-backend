from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pymongo.errors import ConnectionFailure

from core.database import DBClient
from auth.routes import router as auth_router
from profiles.routes import router as profiles_router
from wishlists.routes import router as wishlists_router
from settings import settings

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=[settings.FRONTEND_URL],
    allow_methods=["*"],
    allow_headers=["*"],
    allow_credentials=True,
)

app.include_router(auth_router)
app.include_router(profiles_router)
app.include_router(wishlists_router)

@app.get("/status")
async def get_status(db_client: DBClient):
    external_dependencies = {
        "mongodb": "inactive"
    }
    try:
        server_details = await db_client.server_info()
        external_dependencies["mongodb"] = "active"
    except ConnectionFailure:
        pass
    return {
        "status": "active",
        "external_dependencies": server_details,
    }
