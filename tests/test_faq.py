import pytest

from app.actions.intent_router import handle_intent


@pytest.mark.asyncio
async def test_timings_faq():

    response = await handle_intent(
        {
            "intent": "faq",
            "question": "What are your timings?"
        }
    )

    assert "09:00-19:00" in response