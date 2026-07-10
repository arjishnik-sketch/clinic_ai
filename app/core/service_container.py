"""
AI Clinic OS
Service Container

This class is responsible for constructing every
service used by the application.

Nothing else should instantiate services directly.
"""

from app.audio import MicrophoneRecorder
from app.voice import VoiceFactory
from app.stt.factory import STTFactory
from app.engine import IntentEngine


class ServiceContainer:

    def __init__(self):

        # Audio

        self.audio = MicrophoneRecorder()

        # Speech To Text

        self.stt = STTFactory.create()

        # AI Brain

        self.intent = IntentEngine()

        # Voice

        self.voice = VoiceFactory.create()