import pytest

from app.llm.qwen_client import QwenClient


@pytest.mark.asyncio
async def test_ollama():

    client = QwenClient()

    response = await client.chat(
        "Reply with ONLY the word READY."
    )

    print(response)

    assert "READY" in response.upper()