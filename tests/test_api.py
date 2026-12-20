from fastapi.testclient import TestClient

from main import app

client = TestClient(app)


def test_health_returns_ok():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_items_returns_three_items():
    response = client.get("/items")
    assert response.status_code == 200
    items = response.json()["items"]
    assert len(items) == 3
    assert items[0]["name"] == "Docker Image"
