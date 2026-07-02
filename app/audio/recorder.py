"""
Simple microphone recorder.

Records audio from the default microphone and
returns raw WAV bytes.
"""

import io
import wave

import sounddevice as sd
import numpy as np


class MicrophoneRecorder:

    def __init__(
        self,
        samplerate=16000,
        channels=1,
        dtype="int16",
    ):
        self.samplerate = samplerate
        self.channels = channels
        self.dtype = dtype

    def record(self, seconds=5):

        print(f"\n🎤 Listening for {seconds} seconds...\n")

        recording = sd.rec(
            int(seconds * self.samplerate),
            samplerate=self.samplerate,
            channels=self.channels,
            dtype=self.dtype,
        )

        sd.wait()

        print("✅ Recording complete.\n")

        wav_buffer = io.BytesIO()

        with wave.open(wav_buffer, "wb") as wav:

            wav.setnchannels(self.channels)
            wav.setsampwidth(np.dtype(self.dtype).itemsize)
            wav.setframerate(self.samplerate)

            wav.writeframes(recording.tobytes())

        return wav_buffer.getvalue()