import pytest

from app.database.migrations import run_migrations
from app.stt.transcriber import Transcriber
from app.llm.qwen_client import QwenClient
from app.actions.intent_router import handle_intent


@pytest.mark.asyncio
async def test_voice_pipeline():

    await run_migrations()

    transcript = (
        "Book an appointment for Arjish "
        "with Dr Patil tomorrow at 4 PM"
    )

    client = QwenClient()

    intent = await client.extract_intent(
        transcript
    )

    response = await handle_intent(
        intent
    )

    print(intent)
    print(response)

    assert "booked" in response.lower()