"""Items API router."""

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field, StrictBool

from store import add_item, list_items, update_item

router = APIRouter(prefix="/api/items")


class ItemCreateRequest(BaseModel):
    title: str = Field(min_length=1, max_length=200)


class ItemUpdateRequest(BaseModel):
    done: StrictBool


class ItemResponse(BaseModel):
    id: int
    title: str
    done: bool


def fetch_items() -> list[dict]:
    return list_items()


def create_item(title: str) -> dict:
    return add_item(title)


def update_item_done(item_id: int, done: bool) -> dict:
    try:
        return update_item(item_id, done=done)
    except KeyError:
        raise HTTPException(status_code=404, detail="Item not found") from None


@router.get("", response_model=list[ItemResponse])
def get_items() -> list[dict]:
    return fetch_items()


@router.post("", response_model=ItemResponse, status_code=201)
def post_item(payload: ItemCreateRequest) -> dict:
    return create_item(payload.title)


@router.patch("/{item_id:int}", response_model=ItemResponse)
def patch_item(item_id: int, payload: ItemUpdateRequest) -> dict:
    """Update an item's completion status and return the updated item."""
    return update_item_done(item_id, payload.done)
