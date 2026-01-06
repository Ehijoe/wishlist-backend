from typing import List

from pydantic import BaseModel


class Item(BaseModel):
    name: str
    price: int
    link: str
    description: str


class WishList(BaseModel):
    title: str
    description: str
    items: List[Item]
    tags: List[str]
