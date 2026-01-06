from fastapi import APIRouter

from core.schema import MessageResponse

from profiles.schema import Profile

router = APIRouter(prefix="/profiles")


@router.post("/")
async def create_profile(request: Profile) -> MessageResponse:
    """Create a new profile for the currently logged in user."""
    return MessageResponse(message="Coming soon.")


@router.get("/")
async def get_profile() -> Profile:
    return Profile(
        name="John Doe",
        tagline="A generic person",
        bio="Hi! I'm John Doe, just your average Joe for testing this app."
    )
