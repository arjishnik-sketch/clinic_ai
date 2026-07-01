import pytest

from app.database.migrations import run_migrations
from app.actions.intent_router import handle_intent


@pytest.mark.asyncio
async def test_booking_flow():

    await run_migrations()

    response = await handle_intent(
        {
            "intent": "book_appointment",
            "patient_name": "Arjish",
            "phone": "9999999999",
            "doctor": "Dr Patil",
            "date": "2026-07-01",
            "time": "16:00"
        }
    )

    assert "Appointment booked" in response