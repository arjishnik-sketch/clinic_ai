import pytest

from app.actions.intent_router import handle_intent


@pytest.mark.asyncio
async def test_doctor_holiday():

    response = await handle_intent(
        {
            "intent": "book_appointment",
            "patient_name": "Arjish",
            "doctor": "Dr Patil",
            "date": "2026-07-05",
            "time": "11:00"
        }
    )

    assert "leave" in response.lower()