"""Items API router."""

from fastapi import APIRouter
from pydantic import BaseModel, Field

from store import add_item, list_items

router = APIRouter(prefix="/api/items")


class ItemCreateRequest(BaseModel):
    title: str = Field(min_length=1, max_length=200)


class ItemResponse(BaseModel):
    id: int
    title: str
    done: bool


def fetch_items() -> list[dict]:
    return list_items()


def create_item(title: str) -> dict:
    return add_item(title)


@router.get("", response_model=list[ItemResponse])
def get_items() -> list[dict]:
    return fetch_items()


@router.post("", response_model=ItemResponse, status_code=201)
def post_item(payload: ItemCreateRequest) -> dict:
    return create_item(payload.title)
