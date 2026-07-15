from fastapi.testclient import TestClient

from src.api import app

client = TestClient(app)


def test_health_endpoint():

    response = client.get("/health")

    assert response.status_code == 200

    data = response.json()

    assert data["status"] == "healthy"


def test_customers_endpoint():

    response = client.get("/customers")

    assert response.status_code == 200

    data = response.json()

    assert "count" in data

    assert "data" in data


def test_sync_endpoint(monkeypatch):

    def mock_fetch_users():

        return []

    monkeypatch.setattr(
        "src.api.fetch_users",
        mock_fetch_users,
    )

    response = client.post("/sync")

    assert response.status_code == 200

    data = response.json()

    assert data["message"] == ("Synchronization completed")

    assert data["records"] == 0
