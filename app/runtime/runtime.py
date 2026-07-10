import asyncio

from app.stt.factory import STTFactory
from app.engine import IntentEngine
from app.voice import VoiceFactory
from app.speech import SpeechPlanner


class ClinicRuntime:

    def __init__(self):

        self.stt = STTFactory.create()

        self.engine = IntentEngine()

        self.voice = VoiceFactory.create()

        self.planner = SpeechPlanner()

    def process_audio(
        self,
        audio: bytes,
    ):

        transcript = self.stt.transcribe_bytes(audio)

        result = asyncio.run(
            self.engine.process_text(
                transcript
            )
        )

        if result["status"] == "completed":

            intent = result["intent"]["intent"]

            filler = self.planner.plan(
                intent
            )

            self.voice.speak(filler)

            self.voice.speak(
                result["response"]
            )

        return transcript, result