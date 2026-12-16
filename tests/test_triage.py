from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_health_check():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_triage_401_auth_error():
    payload = {
        "customer_name": "Acme Corp",
        "endpoint": "POST /v1/payments",
        "raw_log": "2026-12-16T09:12:44Z [ERROR] POST /v1/payments HTTP/1.1 401 Unauthorized",
    }
    response = client.post("/triage", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert data["status_code"] == 401
    assert data["error_category"] == "Authentication Failure"
    assert "Acme Corp" in data["customer_response_draft"]
    assert "Bearer" in data["sample_curl"]


def test_triage_429_rate_limit():
    payload = {
        "customer_name": "Globex",
        "endpoint": "POST /v1/webhooks",
        "raw_log": "HTTP/1.1 429 Too Many Requests - Retry-After: 30",
    }
    response = client.post("/triage", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert data["status_code"] == 429
    assert data["error_category"] == "Rate Limit Exceeded"
    assert "backoff" in data["recommended_fix"].lower()


def test_triage_fallback_500():
    payload = {
        "customer_name": "Initech",
        "endpoint": "POST /v1/orders",
        "raw_log": "Unhandled upstream timeout exception",
    }
    response = client.post("/triage", json=payload)
    assert response.status_code == 200
    assert response.json()["status_code"] == 500
