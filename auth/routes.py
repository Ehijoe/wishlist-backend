from time import time
from uuid import uuid4

from fastapi import APIRouter, Response, HTTPException

from core.schema import MessageResponse
from core.database import DBClient
from settings import settings

from auth.schema import LoginRequest, SignupRequest
from auth.utils import hash_password, generate_jwt, verify_password
from auth.models import User

router = APIRouter(prefix="/auth", tags=["Authentication"])


@router.post("/login")
async def login(request: LoginRequest, response: Response, db_client: DBClient) -> MessageResponse:
    db = db_client[settings.MONGO_DATABASE]
    collection = db["users"]

    user: User = await collection.find_one({"email": request.email})

    if user is None or not verify_password(request.password, user["hashed_password"]):
        raise HTTPException(status_code=401, detail="")

    auth_token = generate_jwt(email=request.email)
    response.set_cookie(
        "auth_token",
        auth_token,
        max_age=settings.AUTH_TOKEN_EXPIRY,
        httponly=True
    )
    return {
        "message": "Logged in successfully"
    }


@router.post("/signup")
async def signup(request: SignupRequest, response: Response, db_client: DBClient) -> MessageResponse:
    if request.password != request.password_confirm:
        raise HTTPException(
            detail="Password does not match confirmation",
            status_code=400,
        )

    hashed_password = hash_password(request.password)

    db = db_client[settings.MONGO_DATABASE]
    collection = db["users"]

    if await collection.count_documents({"email": request.email}) > 0:
        raise HTTPException(status_code=400, detail="Email already registered")

    await collection.insert_one(User(
        email=request.email,
        hashed_password=hashed_password,
        uid=uuid4(),
        is_active=True,
        created_at=int(time()),
        updated_at=int(time()),
    ))

    auth_token = generate_jwt(request.email)

    response.set_cookie(
        "auth_token",
        auth_token,
        max_age=settings.AUTH_TOKEN_EXPIRY,
        httponly=True,
    )

    return MessageResponse(message="Signed up successfully")
