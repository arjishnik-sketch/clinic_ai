"""
Voice Factory

This module is responsible for creating the active
Text-to-Speech provider.

No other part of the application should directly create
PiperTTS, IndicTTS, Kokoro, etc.

Always use:

voice = VoiceFactory.create()
"""

from app.tts.piper import PiperTTS


class VoiceFactory:

    @staticmethod
    def create():

        return PiperTTS()