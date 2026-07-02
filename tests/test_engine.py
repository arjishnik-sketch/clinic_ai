import pytest

from app.database.migrations import run_migrations
from app.engine import IntentEngine


@pytest.mark.asyncio
async def test_engine():

    await run_migrations()

    engine = IntentEngine()

    result = await engine.process_text(
        "Book an appointment with Dr Patil tomorrow at 4 PM. My name is Arjish."
    )

    print(result)

    assert result is not None

    assert "status" in result

    assert "intent" in result