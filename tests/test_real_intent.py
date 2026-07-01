import pytest

from app.llm.qwen_client import QwenClient


@pytest.mark.asyncio
async def test_real_intent():

    client = QwenClient()

    intent = await client.extract_intent(
        "Book an appointment for Arjish with Dr Patil tomorrow at 4 PM"
    )

    print(intent)

    assert intent["intent"] == "book_appointment"