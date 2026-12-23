from fastapi.testclient import TestClient

import app as app_module
from app import app


client = TestClient(app)


def test_health_reports_model_status():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_triage_predicts_a_category():
    response = client.post(
        "/triage",
        json={"text": "I was charged twice for my monthly subscription"},
    )
    assert response.status_code == 200
    assert response.json()["category"] == "billing"
    assert 0 <= response.json()["confidence"] <= 1


def test_triage_rejects_short_text():
    response = client.post("/triage", json={"text": "help"})
    assert response.status_code == 422


def test_ready_when_model_is_loaded():
    assert client.get("/ready").status_code == 200


def test_missing_model_returns_503(monkeypatch, tmp_path):
    monkeypatch.setattr(app_module, "model", None)
    monkeypatch.setattr(app_module, "MODEL_PATH", tmp_path / "missing.joblib")
    assert client.get("/health").status_code == 200
    assert client.get("/ready").status_code == 503
    response = client.post("/triage", json={"text": "I cannot log in"})
    assert response.status_code == 503


def test_metrics_record_requests_and_predictions():
    client.post("/triage", json={"text": "I was charged twice this month"})
    client.get("/no-such-page")
    body = client.get("/metrics").text
    assert 'triage_predictions_total{category="billing"}' in body
    assert 'method="POST",path="/triage",status="200"' in body
    assert 'path="unmatched",status="404"' in body
    assert "no-such-page" not in body
