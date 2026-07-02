import pytest

from app.database.migrations import run_migrations
from app.engine import IntentEngine
from app.stt.transcriber import Transcriber


@pytest.mark.asyncio
async def test_voice_pipeline():

    await run_migrations()

    transcriber = Transcriber()

    transcript = transcriber.transcribe(
        "tests/audio/booking.wav"
    )

    print("\n================ TRANSCRIPT ================")
    print(transcript)

    engine = IntentEngine()

    result = await engine.process_text(
        transcript
    )

    print("\n================ RESULT ====================")
    print(result)

    assert result is not None
    assert "status" in result