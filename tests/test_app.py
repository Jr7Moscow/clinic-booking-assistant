import os
import uuid
from datetime import datetime, timedelta

os.environ["CLINIC_DB"] = "/tmp/clinic_assistant_test.db"

from fastapi.testclient import TestClient

from app import main


client = TestClient(main.app)


def test_health():
    response = client.get("/api/health")
    assert response.status_code == 200
    assert response.json()["providers"] == ["gemini", "openai"]


def test_retrieval():
    assert main.retrieve("What are your hours?")
    assert main.retrieve("ما هي مواعيد العيادة؟")


def test_chat_requires_session_key():
    response = client.post("/api/chat", json={"question": "What are your hours?"})
    assert response.status_code == 200
    assert response.json()["mode"] == "configure_required"


def test_chat_no_evidence():
    response = client.post(
        "/api/chat",
        json={"question": "MRI surgery"},
        headers={"X-Provider-Key": "test-key"},
    )
    assert response.status_code == 200
    assert response.json()["mode"] == "no_evidence"


def test_gemini_provider(monkeypatch):
    def fake_post(*args, **kwargs):
        assert "generativelanguage.googleapis.com" in args[0]
        assert kwargs["headers"]["Authorization"] == "Bearer test-key"
        return type(
            "Response",
            (),
            {
                "status_code": 200,
                "json": lambda self: {
                    "choices": [{"message": {"content": "The clinic is open Sunday through Thursday."}}]
                },
            },
        )()

    monkeypatch.setattr(main.httpx, "post", fake_post)
    response = client.post(
        "/api/chat",
        json={"question": "What are your hours?", "provider": "gemini"},
        headers={"X-Provider-Key": "test-key"},
    )
    assert response.status_code == 200
    assert response.json()["mode"] == "ai"


def test_openai_provider(monkeypatch):
    def fake_post(*args, **kwargs):
        assert "api.openai.com" in args[0]
        return type(
            "Response",
            (),
            {
                "status_code": 200,
                "json": lambda self: {
                    "choices": [{"message": {"content": "The clinic is open Sunday through Thursday."}}]
                },
            },
        )()

    monkeypatch.setattr(main.httpx, "post", fake_post)
    response = client.post(
        "/api/chat",
        json={"question": "What are your hours?", "provider": "openai"},
        headers={"X-Provider-Key": "test-key"},
    )
    assert response.status_code == 200
    assert response.json()["provider"] == "openai"


def test_validation():
    response = client.post(
        "/api/book",
        json={"patient": "Test", "slot": "2020-01-01T09:00:00"},
    )
    assert response.status_code == 422


def test_double_booking():
    day = datetime.now() + timedelta(days=1)
    while day.weekday() in (4, 5):
        day += timedelta(days=1)
    slot = day.replace(hour=10, minute=0, second=0, microsecond=0).isoformat()
    main.DB = main.ROOT / ("test_" + uuid.uuid4().hex + ".db")
    try:
        first = client.post(
            "/api/book", json={"patient": "A", "slot": slot}
        )
        second = client.post(
            "/api/book", json={"patient": "B", "slot": slot}
        )
        assert first.status_code == 201
        assert second.status_code == 409
    finally:
        main.DB.unlink(missing_ok=True)
