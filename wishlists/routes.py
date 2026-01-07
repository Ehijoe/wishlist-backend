from typing import List
from fastapi import APIRouter, HTTPException
from uuid import uuid4, UUID

from auth.dependencies import CurrentUser
from core.database import DBClient
from core.schema import MessageResponse
from settings import settings

from wishlists.schema import WishListMetadata, WishList, CreateItemRequest
from wishlists.models import Wishlist as WishListModel, Item as ItemModel

router = APIRouter(prefix="/wishlists", tags=["Wishlists"])


@router.post("")
async def create_wishlist(user: CurrentUser, request: WishListMetadata, db_client: DBClient) -> MessageResponse:
    db = db_client[settings.MONGO_DATABASE]
    wishlists_collection = db["wishlists"]

    if await wishlists_collection.count_documents({"slug": request.slug, "owner_id": user.get("uid")}) > 0:
        raise HTTPException(status_code=400, detail="Slug is already in use")

    wishlist = WishListModel(
        **request.dict(),
        owner_id=user.get("uid"),
        items=[],
    )

    await wishlists_collection.insert_one(wishlist)

    return MessageResponse(message="Wishlist is successfully created")


@router.get("")
async def get_wishlists(user: CurrentUser, db_client: DBClient) -> List[WishListMetadata]:
    # TODO: Add pagination
    db = db_client[settings.MONGO_DATABASE]
    wishlists_collection = db["wishlists"]

    wishlists = wishlists_collection.find({"owner_id": user.get("uid")})
    return await wishlists.to_list()


@router.get("/{user_slug}/{wishlist_slug}")
async def get_wishlist(profile_slug: str, wishlist_slug: str, db_client: DBClient) -> WishList:
    db = db_client[settings.MONGO_DATABASE]
    wishlists_collection = db["wishlists"]
    profiles_collection = db["profiles"]

    try:
        profile = await profiles_collection.find_one({"slug": profile_slug})
        wishlist = await wishlists_collection.find_one(
            {"slug": wishlist_slug, "owner_id": profile.get("user_id")}
        )
    except Exception as e:
        raise HTTPException(status_code=404, detail="Wishlist not found") from e

    return wishlist


@router.post("/{wishlist_slug}/items")
async def add_item(wishlist_slug: str, user: CurrentUser, db_client: DBClient, request: CreateItemRequest) -> MessageResponse:
    db = db_client[settings.MONGO_DATABASE]
    wishlists_collection = db["wishlists"]

    item = ItemModel(
        **request.dict(),
        item_id=uuid4(),
    )

    await wishlists_collection.update_one(
        filter={"owner_id": user.get("uid"), "slug": wishlist_slug},
        update={"$push": {"items": item}}
    )

    return MessageResponse(message="Item added successfully")


@router.delete("/{wishlist_slug}/items/{item_id}")
async def delete_item(wishlist_slug: str, user: CurrentUser, db_client: DBClient, item_id: UUID):
    db = db_client[settings.MONGO_DATABASE]
    wishlists_collection = db["wishlists"]

    await wishlists_collection.update_one(
        filter={"owner_id": user.get("uid"), "slug": wishlist_slug},
        update={"$pull": {"items.item_id": item_id}}
    )

    return MessageResponse(message="Item added successfully")
