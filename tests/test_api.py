from fastapi.testclient import TestClient
from customer_360_analytics_revenue_insights.api import app

client = TestClient(app)


def test_health_endpoint():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_analyze_endpoint_returns_domain_result():
    response = client.post("/analyze", json={"records": [{"customer_id":"c1","amount":10,"order_date":"2026-12-01","channel":"web"}]})
    assert response.status_code == 200
    assert "result" in response.json()
    assert response.json()["result"] is not None


def test_invalid_payload_returns_422():
    response = client.post("/analyze", json={"records": "not-a-list"})
    assert response.status_code == 422
