"""Unit tests for LLM client (HTTP mocked)."""
import json
import pytest
from unittest.mock import AsyncMock, patch


@pytest.mark.asyncio
async def test_extract_intent_book():
    expected = {
        "intent": "book_appointment",
        "patient_name": "Ravi",
        "date": "2025-07-01",
        "time": "10:00",
        "doctor": "Dr. Sharma",
        "notes": None,
    }

    from app.llm.qwen_client import QwenClient
    client = QwenClient()

    with patch.object(client, "chat", new=AsyncMock(return_value=json.dumps(expected))):
        result = await client.extract_intent(
            "Book appointment for Ravi with Dr. Sharma on 1st July at 10am"
        )

    assert result["intent"] == "book_appointment"
    assert result["patient_name"] == "Ravi"
    assert result["date"] == "2025-07-01"


@pytest.mark.asyncio
async def test_extract_intent_invalid_json():
    from app.llm.qwen_client import QwenClient
    client = QwenClient()

    with patch.object(client, "chat", new=AsyncMock(return_value="Sorry, I don't understand.")):
        result = await client.extract_intent("xyzzy foo bar")

    assert result["intent"] == "unknown"
    assert "raw" in result
