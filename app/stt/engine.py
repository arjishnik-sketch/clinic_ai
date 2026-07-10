from abc import ABC, abstractmethod


class STTEngine(ABC):
    """
    Base interface for every Speech-to-Text provider.

    Current:
        - Faster Whisper

    Future:
        - Whisper
        - Whisper Streaming
        - Nvidia Riva
        - Deepgram
        - Azure Speech
    """

    @abstractmethod
    def transcribe(self, audio_path: str) -> str:
        """
        Transcribe an audio file.
        """
        raise NotImplementedError

    @abstractmethod
    def transcribe_bytes(self, audio_bytes: bytes) -> str:
        """
        Transcribe raw WAV bytes.
        """
        raise NotImplementedError

    @abstractmethod
    def get_name(self) -> str:
        """
        Return provider name.
        """
        raise NotImplementedError