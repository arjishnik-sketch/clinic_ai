from pathlib import Path
import wave
import winsound

from piper.voice import PiperVoice

from app.voice.engine import VoiceEngine


class PiperTTS(VoiceEngine):

    def __init__(self):

        model = Path(
            "models/piper/en_US-lessac-medium.onnx"
        )

        config = Path(
            "models/piper/en_US-lessac-medium.onnx.json"
        )

        self.voice = PiperVoice.load(
            model,
            config_path=config,
        )

        self.output_file = Path("temp.wav")
        self._speaking = False

    def speak(self, text: str) -> None:

        self._speaking = True

        with wave.open(str(self.output_file), "wb") as wav_file:

            self.voice.synthesize_wav(
                text,
                wav_file,
            )

        winsound.PlaySound(
            str(self.output_file),
            winsound.SND_FILENAME,
        )

        self._speaking = False

    def stop(self) -> None:

        winsound.PlaySound(
            None,
            winsound.SND_PURGE,
        )

        self._speaking = False

    def is_speaking(self) -> bool:

        return self._speaking

    def get_name(self) -> str:

        return "Piper"