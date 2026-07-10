from pathlib import Path

import wave
import winsound
from piper.voice import PiperVoice


class PiperTTS:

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

    def speak(self, text: str):

        output = Path("temp.wav")

        with wave.open(str(output), "wb") as wav_file:

            self.voice.synthesize_wav(
                text,
                wav_file,
            )

        print("Generated:", output.resolve())
        print("Size:", output.stat().st_size, "bytes")

        winsound.PlaySound(
            str(output),
            winsound.SND_FILENAME,
        )

