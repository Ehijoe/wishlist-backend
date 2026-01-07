from typing import List
from uuid import UUID

from pydantic import BaseModel


class Item(BaseModel):
    name: str
    price: int
    link: str
    description: str
    item_id: UUID


class CreateItemRequest(BaseModel):
    name: str
    price: int
    link: str
    description: str


class WishListMetadata(BaseModel):
    title: str
    description: str
    slug: str
    tags: List[str]


class WishList(WishListMetadata):
    items: List[Item]
