from fastapi.testclient import TestClient

import main

client = TestClient(main.app)


def test_index_returns_app_user(monkeypatch):
    monkeypatch.setenv("APP_USER", "ana")
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["user"] == "ana"


def test_index_without_app_user_says_unknown(monkeypatch):
    monkeypatch.delenv("APP_USER", raising=False)
    assert client.get("/").json()["user"] == "unknown"


def test_index_returns_message():
    assert client.get("/").json()["message"] == main.MESSAGE


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}
