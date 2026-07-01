"""
Speech-to-Text using OpenAI Whisper — runs fully local, no API key needed.

Usage:
    from app.stt.transcriber import Transcriber
    t = Transcriber()
    text = t.transcribe("recording.wav")
    text = t.transcribe_bytes(raw_audio_bytes)
"""
import os
import tempfile
import whisper
from loguru import logger
from app.config import settings


class Transcriber:
    def __init__(self):
        logger.info(f"Loading Whisper model '{settings.whisper_model}' on {settings.whisper_device}...")
        self._model = whisper.load_model(
            settings.whisper_model,
            device=settings.whisper_device,
        )
        logger.info("Whisper model loaded.")

    def transcribe(self, audio_path: str) -> str:
        """
        Transcribe an audio file at the given path.
        Returns plain text string.
        Supports: wav, mp3, m4a, webm, ogg, flac
        """
        logger.debug(f"Transcribing file: {audio_path}")
        result = self._model.transcribe(
            audio_path,
            language=settings.whisper_language,
            fp16=False,
        )
        text = result["text"].strip()
        logger.info(f"Transcription ({len(text)} chars): {text[:100]}")
        return text

    def transcribe_bytes(self, audio_bytes: bytes, suffix: str = ".wav") -> str:
        """
        Transcribe raw audio bytes.
        Saves to a temp file internally, then deletes it.
        """
        with tempfile.NamedTemporaryFile(suffix=suffix, delete=False) as f:
            f.write(audio_bytes)
            tmp_path = f.name
        try:
            return self.transcribe(tmp_path)
        finally:
            if os.path.exists(tmp_path):
                os.unlink(tmp_path)
