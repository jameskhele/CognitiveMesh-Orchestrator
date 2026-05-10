import pytest
from fastapi.testclient import TestClient
from src.main import create_app

@pytest.fixture
def client():
    app = create_app()
    return TestClient(app)

def test_health_check(client):
    """Ensures baseline reachability of runtime environment."""
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"
    assert "timestamp" in response.json()

def test_api_docs_availability(client):
    """Validate interactive OpenAPI layer manifests properly."""
    response = client.get("/docs")
    assert response.status_code == 200
    assert "Swagger UI" in response.text
