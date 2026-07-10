"""
Simple microphone recorder.

Records audio from the default microphone and
returns raw WAV bytes.
"""

import io
import wave

import time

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
    
    def record_until_silence(
        self,
        threshold=300,
        silence_duration=1.5,
        max_duration=30,
    ):

        print("\n🎤 Listening...\n")

        chunk_duration = 0.25  # seconds
        chunk_size = int(chunk_duration * self.samplerate)

        audio_chunks = []

        silence_start = None

        start_time = time.time()

        while True:

            chunk = sd.rec(
                chunk_size,
                samplerate=self.samplerate,
                channels=self.channels,
                dtype=self.dtype,
            )

            sd.wait()

            audio_chunks.append(chunk)

            volume = np.abs(chunk).mean()

            # User is speaking
            if volume > threshold:

                silence_start = None

            else:

                if silence_start is None:

                    silence_start = time.time()

                elif time.time() - silence_start > silence_duration:

                    print("🛑 Silence detected.")
                    break

            if time.time() - start_time > max_duration:

                print("⏱ Maximum recording time reached.")
                break

        print("✅ Recording complete.\n")

        recording = np.concatenate(audio_chunks, axis=0)

        wav_buffer = io.BytesIO()

        with wave.open(wav_buffer, "wb") as wav:

            wav.setnchannels(self.channels)
            wav.setsampwidth(np.dtype(self.dtype).itemsize)
            wav.setframerate(self.samplerate)

            wav.writeframes(recording.tobytes())

        return wav_buffer.getvalue()



