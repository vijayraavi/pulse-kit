"""In-memory item store for Pulse Kit."""

_items: list[dict] = []
_next_id = 1


def list_items() -> list[dict]:
    return list(_items)


def add_item(title: str) -> dict:
    global _next_id
    item = {"id": _next_id, "title": title, "done": False}
    _items.append(item)
    _next_id += 1
    return item


def get_item(item_id: int) -> dict | None:
    for item in _items:
        if item["id"] == item_id:
            return item
    return None


def reset() -> None:
    global _next_id
    _items.clear()
    _next_id = 1
