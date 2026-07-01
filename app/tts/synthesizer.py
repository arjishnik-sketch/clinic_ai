"""
Text-to-Speech using Piper — runs fully local, no API key needed.
Install: https://github.com/rhasspy/piper/releases
Place voice files in: models/piper/

Usage:
    from app.tts.synthesizer import Synthesizer
    s = Synthesizer()
    audio_bytes = s.speak("Your appointment is confirmed for Monday at 10 AM.")
    s.speak_to_file("Hello.", "output.wav")
"""
import os
import subprocess
import tempfile
from loguru import logger
from app.config import settings


class Synthesizer:
    def __init__(self):
        self._voice = settings.piper_voice
        self._models_dir = settings.models_dir
        logger.info(f"TTS synthesizer ready — voice: {self._voice}")

    def _voice_model_path(self) -> str:
        """Returns the path to the .onnx voice model file."""
        return os.path.join(self._models_dir, "piper", f"{self._voice}.onnx")

    def speak(self, text: str) -> bytes:
        """
        Convert text to WAV audio bytes using Piper.
        Returns raw WAV bytes ready to stream or save.
        """
        with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as f:
            out_path = f.name

        try:
            model_path = self._voice_model_path()
            cmd = [
                "piper",
                "--model", model_path,
                "--output_file", out_path,
            ]
            result = subprocess.run(
                cmd,
                input=text.encode("utf-8"),
                capture_output=True,
            )
            if result.returncode != 0:
                err = result.stderr.decode()
                logger.error(f"Piper error: {err}")
                raise RuntimeError(f"Piper TTS failed: {err}")

            with open(out_path, "rb") as f:
                return f.read()

        except FileNotFoundError:
            logger.error("'piper' binary not found on PATH. Run installer/setup.py.")
            raise
        finally:
            if os.path.exists(out_path):
                os.unlink(out_path)

    def speak_to_file(self, text: str, output_path: str) -> str:
        """Write spoken WAV to output_path and return the path."""
        audio = self.speak(text)
        with open(output_path, "wb") as f:
            f.write(audio)
        logger.debug(f"TTS audio written to {output_path}")
        return output_path
