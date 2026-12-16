"""Stats API: GET /api/stats. Shipped WITHOUT tests on purpose (Day 9 Step 4)."""

from fastapi import APIRouter
from pydantic import BaseModel

import store

router = APIRouter(prefix="/api/stats", tags=["stats"])


class Stats(BaseModel):
    total: int
    done: int
    open: int
    percent_done: float


def compute_stats(items: list[dict]) -> dict:
    total = len(items)
    done = sum(1 for i in items if i["done"])
    percent = round(done / total * 100, 1) if total else 0.0
    return {"total": total, "done": done, "open": total - done, "percent_done": percent}


@router.get("", response_model=Stats)
def get_stats() -> dict:
    return compute_stats(store.list_items())
