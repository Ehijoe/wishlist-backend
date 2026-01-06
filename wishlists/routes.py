from fastapi import APIRouter

router = APIRouter(prefix="/wishlists")


@router.post("/")
async def create_wishlist():
    return None
