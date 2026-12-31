from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_claim_submission():
    response = client.post(
        "/claims/analyze",
        json={
            "claim_id": "CL-1001",
            "claim_packet": "A sudden pipe burst damaged my kitchen floor."
        }
    )
    assert response.status_code == 200
    assert response.json()["claim_id"] == "CL-1001"


def test_invalid_claim():
    response = client.post(
        "/claims/analyze",
        json={"claim_id": "", "claim_packet": "short"}
    )
    assert response.status_code == 422
