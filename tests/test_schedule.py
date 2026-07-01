import pytest

from app.actions.intent_router import handle_intent


@pytest.mark.asyncio
async def test_invalid_time():

    response = await handle_intent(
        {
            "intent": "book_appointment",
            "patient_name": "Arjish",
            "doctor": "Dr Patil",
            "date": "2026-07-01",
            "time": "02:00"
        }
    )

    assert "unavailable" in response.lower()