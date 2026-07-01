"""
Voice API routes.

POST /api/voice/process   — Audio in → spoken WAV response out (full pipeline)
POST /api/voice/transcribe — Audio in → text transcript only
POST /api/voice/speak      — Text in → WAV audio out (TTS only)
"""
import uuid
from fastapi import APIRouter, UploadFile, File, HTTPException
from fastapi.responses import Response
from pydantic import BaseModel
from loguru import logger

from app.stt.transcriber import Transcriber
from app.llm.qwen_client import QwenClient
from app.tts.synthesizer import Synthesizer
from app.actions.intent_router import handle_intent
from app.database.repositories import log_interaction

router = APIRouter()

# These are loaded once at module import (lazy singletons)
_stt: Transcriber | None = None
_llm: QwenClient  | None = None
_tts: Synthesizer | None = None


def _get_stt() -> Transcriber:
    global _stt
    if _stt is None:
        _stt = Transcriber()
    return _stt


def _get_llm() -> QwenClient:
    global _llm
    if _llm is None:
        _llm = QwenClient()
    return _llm


def _get_tts() -> Synthesizer:
    global _tts
    if _tts is None:
        _tts = Synthesizer()
    return _tts


@router.post("/process", summary="Full pipeline: audio → spoken response")
async def process_voice(audio: UploadFile = File(..., description="WAV/MP3/WebM audio file")):
    """
    Full voice pipeline:
    1. Transcribe audio with Whisper
    2. Extract intent with Qwen
    3. Execute database action
    4. Return TTS audio (WAV)
    """
    session_id = str(uuid.uuid4())
    audio_bytes = await audio.read()

    if not audio_bytes:
        raise HTTPException(status_code=400, detail="Empty audio file received")

    # 1. STT
    transcript = _get_stt().transcribe_bytes(audio_bytes, suffix=".webm")
    logger.info(f"[{session_id[:8]}] STT: {transcript[:80]}")

    # 2. LLM intent extraction
    intent = await _get_llm().extract_intent(transcript)
    logger.info(f"[{session_id[:8]}] Intent: {intent}")

    # 3. Action
    reply_text = await handle_intent(intent)
    logger.info(f"[{session_id[:8]}] Reply: {reply_text[:80]}")

    # 4. Log
    await log_interaction(session_id, transcript, str(intent.get("intent")), reply_text)

    # 5. TTS
    audio_out = _get_tts().speak(reply_text)

    return Response(
        content=audio_out,
        media_type="audio/wav",
        headers={"X-Session-Id": session_id, "X-Transcript": transcript[:200]},
    )


@router.post("/transcribe", summary="Audio → transcript text only")
async def transcribe_only(audio: UploadFile = File(...)):
    audio_bytes = await audio.read()
    text = _get_stt().transcribe_bytes(audio_bytes, suffix=".webm")
    return {"transcript": text}


class SpeakRequest(BaseModel):
    text: str


@router.post("/speak", summary="Text → WAV audio (TTS only)")
async def speak(body: SpeakRequest):
    audio_bytes = _get_tts().speak(body.text)
    return Response(content=audio_bytes, media_type="audio/wav")
