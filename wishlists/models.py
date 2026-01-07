from typing import List, TypedDict
from uuid import UUID


class Item(TypedDict):
    name: str
    description: str
    link: str
    price: int
    item_id: UUID


class Wishlist(TypedDict):
    title: str
    description: str
    slug: str
    items: List[Item]
    tags: List[str]
    owner_id: UUID
