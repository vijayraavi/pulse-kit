from fastapi.testclient import TestClient

from main import app
from store import reset, update_item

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


def test_update_item_changes_title() -> None:
    create_res = client.post("/api/items", json={"title": "Buy milk"})
    assert create_res.status_code == 201

    updated = update_item(1, title="Buy oat milk")

    assert updated["title"] == "Buy oat milk"


def test_patch_item_marks_done() -> None:
    client.post("/api/items", json={"title": "Buy milk"})

    res = client.patch("/api/items/1", json={"done": True})
    assert res.status_code == 200
    assert res.json() == {"id": 1, "title": "Buy milk", "done": True}


def test_patch_item_unknown_id_returns_404() -> None:
    client.post("/api/items", json={"title": "Buy milk"})

    not_found = client.patch("/api/items/999", json={"done": True})
    assert not_found.status_code == 404


def test_patch_item_with_invalid_done_returns_422() -> None:
    client.post("/api/items", json={"title": "Buy milk"})

    bad_body = client.patch("/api/items/1", json={"done": "yes"})
    assert bad_body.status_code == 422


def test_patch_item_with_missing_done_returns_422() -> None:
    client.post("/api/items", json={"title": "Buy milk"})

    res = client.patch("/api/items/1", json={})

    assert res.status_code == 422
