from abc import ABC, abstractmethod


class VoiceEngine(ABC):
    """
    Base interface for every Text-to-Speech provider.

    Every voice provider (IndicTTS, Piper, Kokoro,
    ElevenLabs, OpenAI, etc.) must inherit this class.
    """

    @abstractmethod
    def speak(self, text: str) -> None:
        """
        Convert text into speech.
        """
        raise NotImplementedError

    @abstractmethod
    def stop(self) -> None:
        """
        Stop speaking immediately.
        """
        raise NotImplementedError

    @abstractmethod
    def is_speaking(self) -> bool:
        """
        Returns True while audio is playing.
        """
        raise NotImplementedError

    @abstractmethod
    def get_name(self) -> str:
        """
        Returns provider name.
        """
        raise NotImplementedError