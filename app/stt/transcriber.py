"""
AI Clinic OS
Offline Speech To Text

Uses Faster Whisper while keeping the same API as the
previous Transcriber class.

Compatible with:

- ServiceContainer
- STTFactory
- GUI
"""

import os
import tempfile

from faster_whisper import WhisperModel
from loguru import logger

from app.config import settings


class Transcriber:

    def __init__(self):

        logger.info(
            f"Loading Faster Whisper model '{settings.whisper_model}'..."
        )

        self.model = WhisperModel(
            settings.whisper_model,
            device="cpu",
            compute_type="int8",
        )

        logger.info("Faster Whisper ready.")

    def transcribe(
        self,
        audio_path: str,
    ) -> str:

        logger.debug(
            f"Transcribing: {audio_path}"
        )

        segments, info = self.model.transcribe(
            audio_path,
            beam_size=1,
            vad_filter=True,
            language=None,
        )

        text = ""

        for segment in segments:

            text += segment.text + " "

        text = text.strip()

        logger.info(
            f"Detected language: {info.language}"
        )

        logger.info(
            f"Transcript: {text}"
        )

        return text

    def transcribe_bytes(
        self,
        audio_bytes: bytes,
        suffix=".wav",
    ) -> str:

        with tempfile.NamedTemporaryFile(
            suffix=suffix,
            delete=False,
        ) as f:

            f.write(audio_bytes)

            path = f.name

        try:

            return self.transcribe(path)

        finally:

            if os.path.exists(path):

                os.unlink(path)
                