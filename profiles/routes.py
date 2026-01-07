from time import time

from fastapi import APIRouter, HTTPException

from auth.dependencies import CurrentUser
from core.schema import MessageResponse
from core.database import DBClient
from settings import settings

from profiles.schema import Profile
from profiles.models import Profile as ProfileModel

router = APIRouter(prefix="/profiles", tags=["Profiles"])


@router.post("")
async def create_profile(request: Profile, current_user: CurrentUser, db_client: DBClient) -> MessageResponse:
    """Create a new profile for the currently logged in user."""
    db = db_client[settings.MONGO_DATABASE]
    profiles_collection = db["profiles"]

    created_at = int(time())
    try:
        profile = await profiles_collection.find_one({"user_id": current_user.get("uid")})
        created_at = profile.get("created_at")
    except Exception:
        pass

    if await profiles_collection.count_documents({"slug": request.slug}) > 0:
        raise HTTPException(status_code=400, detail="Slug is already in use")

    profile_model = ProfileModel(
        user_id=current_user.get("uid"),
        name=request.name,
        bio=request.bio,
        tagline=request.tagline,
        slug=request.slug,
        created_at=created_at,
        updated_at=int(time()),
    )

    await profiles_collection.update_one(
        filter={"user_id": current_user.get("uid")},
        update={"$set": profile_model},
        upsert=True
    )

    return MessageResponse(message="Profile successfully created")


@router.get("")
async def get_my_profile(current_user: CurrentUser, db_client: DBClient) -> Profile:
    db = db_client[settings.MONGO_DATABASE]
    profiles_collection = db["profiles"]

    profile = await profiles_collection.find_one({
        "user_id": current_user.get("uid")
    })

    return profile


@router.get("/{profile_slug}")
async def get_profile(profile_slug: str, db_client: DBClient) -> Profile:
    db = db_client[settings.MONGO_DATABASE]
    profiles_collection = db["profiles"]

    profile = await profiles_collection.find_one({
        "slug": profile_slug
    })

    return profile
