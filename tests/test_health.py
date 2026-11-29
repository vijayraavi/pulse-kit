from fastapi.testclient import TestClient

from main import app

client = TestClient(app)


def test_healthz_returns_ok_and_sha(monkeypatch):
    monkeypatch.setenv("GIT_SHA", "abc1234")
    res = client.get("/healthz")
    assert res.status_code == 200
    assert res.json() == {"status": "ok", "sha": "abc1234"}


def test_index_serves_html():
    res = client.get("/")
    assert res.status_code == 200
    assert "Pulse Kit" in res.text
