"""
AI Clinic OS
Continuous Audio Recorder

Version 2

This recorder continuously captures microphone audio using
InputStream instead of repeatedly calling sd.rec().

Public API remains compatible with the existing GUI.

Future:
- Silero VAD
- Streaming STT
- Telephony
"""

import io
import queue
import time
import wave

import numpy as np
import sounddevice as sd

from collections import deque

from app.audio.audio_stream import AudioStream
from app.audio.vad_stream import SileroVAD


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

        self.audio_queue = queue.Queue()

        self.is_recording = False

    ####################################################################
    # Stream Callback
    ####################################################################

    def record_stream(self):

        stream = AudioStream()

        vad = SileroVAD()

        stream.start()

        print("\n🎤 Waiting for speech...\n")

        rolling = deque(maxlen=16000)

        speech = []

        speaking = False

        silence_frames = 0

        while True:

            frame = stream.read()

            rolling.extend(
                frame.squeeze().tolist()
            )

            if len(rolling) < 16000:

                continue

            import numpy as np

            audio = np.array(
                rolling,
                dtype=np.int16,
            )

            speech_detected = vad.is_speech(audio)

            if speech_detected:

                if not speaking:

                    print("🟢 Speech started")

                speaking = True

                silence_frames = 0

                speech.append(frame.copy())

            elif speaking:

                silence_frames += 1

                speech.append(frame.copy())

                if silence_frames > 20:

                    print("🔴 Speech ended")

                    break

        stream.stop()

        if not speech:

            return None

        recording = np.concatenate(
            speech,
            axis=0,
        )

        import io
        import wave

        wav_buffer = io.BytesIO()

        with wave.open(wav_buffer, "wb") as wav:

            wav.setnchannels(self.channels)

            wav.setsampwidth(
                np.dtype(self.dtype).itemsize
            )

            wav.setframerate(
                self.samplerate
            )

            wav.writeframes(
                recording.tobytes()
            )

        return wav_buffer.getvalue()




    def _callback(
        self,
        indata,
        frames,
        time_info,
        status,
    ):

        if status:
            print(status)

        if self.is_recording:

            self.audio_queue.put(indata.copy())

    ####################################################################
    # Utilities
    ####################################################################

    def _calculate_volume(
        self,
        audio,
    ):

        return float(np.abs(audio).mean())

    def _to_wav_bytes(
        self,
        audio,
    ):

        wav_buffer = io.BytesIO()

        with wave.open(wav_buffer, "wb") as wav:

            wav.setnchannels(self.channels)

            wav.setsampwidth(
                np.dtype(self.dtype).itemsize
            )

            wav.setframerate(
                self.samplerate
            )

            wav.writeframes(
                audio.astype(self.dtype).tobytes()
            )

        return wav_buffer.getvalue()

    ####################################################################
    # Fixed Length Recording
    ####################################################################

    def record(
        self,
        seconds=5,
    ):

        print(f"\n🎤 Recording for {seconds} seconds...\n")

        recording = sd.rec(
            int(seconds * self.samplerate),
            samplerate=self.samplerate,
            channels=self.channels,
            dtype=self.dtype,
        )

        sd.wait()

        print("✅ Recording complete.\n")

        return self._to_wav_bytes(recording)

    ####################################################################
    # Continuous Recording
    ####################################################################

    def record_until_silence(

        self,

        threshold=250,

        silence_duration=1.2,

        min_speech_duration=0.5,

        max_duration=30,

    ):

        print("\n🎤 Listening...\n")

        self.is_recording = True

        speech_detected = False

        silence_start = None

        start_time = time.time()

        collected_audio = []

        with sd.InputStream(

            samplerate=self.samplerate,

            channels=self.channels,

            dtype=self.dtype,

            callback=self._callback,

        ):

            while True:

                try:

                    chunk = self.audio_queue.get(timeout=0.1)

                except queue.Empty:

                    continue

                collected_audio.append(chunk)

                volume = self._calculate_volume(chunk)

                if volume > threshold:

                    if not speech_detected:

                        speech_detected = True

                        print("🗣 Speech detected.")

                    silence_start = None

                else:

                    if speech_detected:

                        if silence_start is None:

                            silence_start = time.time()

                        elif time.time() - silence_start > silence_duration:

                            print("🛑 End of speech.")

                            break

                if time.time() - start_time > max_duration:

                    print("⏱ Maximum duration reached.")

                    break

        self.is_recording = False

        if len(collected_audio) == 0:

            print("⚠ No audio captured.")

            return b""

        recording = np.concatenate(

            collected_audio,

            axis=0,

        )

        duration = len(recording) / self.samplerate

        print(f"🎙 Recorded {duration:.2f} seconds")

        if duration < min_speech_duration:

            print("⚠ Recording too short.")

        print("✅ Recording complete.\n")

        return self._to_wav_bytes(recording)
    
    