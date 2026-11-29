from fastapi.testclient import TestClient

from main import app
from store import reset

client = TestClient(app)


def setup_function() -> None:
    reset()


def test_post_item_and_list_items_success() -> None:
    create_res = client.post("/api/items", json={"title": "Buy milk"})
    assert create_res.status_code == 201
    assert create_res.json() == {"id": 1, "title": "Buy milk", "done": False}

    list_res = client.get("/api/items")
    assert list_res.status_code == 200
    assert list_res.json() == [{"id": 1, "title": "Buy milk", "done": False}]


def test_post_item_with_empty_title_returns_422() -> None:
    res = client.post("/api/items", json={"title": ""})
    assert res.status_code == 422
