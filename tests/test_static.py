from fastapi.testclient import TestClient

from main import app

client = TestClient(app)


def test_static_mount_serves_index():
    res = client.get("/static/index.html")
    assert res.status_code == 200
    assert "<title>Pulse Kit</title>" in res.text


def test_healthz_defaults_to_dev_sha(monkeypatch):
    monkeypatch.delenv("GIT_SHA", raising=False)
    assert client.get("/healthz").json()["sha"] == "dev"


def test_unknown_route_is_404():
    assert client.get("/api/nope").status_code == 404
