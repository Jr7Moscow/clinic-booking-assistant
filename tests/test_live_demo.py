import os
from datetime import datetime, timedelta

os.environ["CLINIC_DB"] = "/tmp/clinic_assistant_live_demo.db"

from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_demo_chat_data_is_grounded():
    response = client.post(
        "/api/chat",
        json={"question": "Which dentist is available?", "provider": "gemini"},
    )
    assert response.status_code == 200
    assert response.json()["mode"] in {"configure_required", "no_evidence"}


def test_demo_booking_flow():
    day = datetime.now() + timedelta(days=2)
    while day.weekday() in (4, 5):
        day += timedelta(days=1)
    slot = day.replace(hour=11, minute=30, second=0, microsecond=0)

    booked = client.post(
        "/api/book",
        json={"patient": "Demo Patient", "slot": slot.isoformat()},
    )
    assert booked.status_code == 201
    assert booked.json()["status"] == "confirmed"
