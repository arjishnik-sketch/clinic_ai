import numpy as np

from silero_vad import (
    load_silero_vad,
    get_speech_timestamps,
)


class SileroVAD:

    def __init__(self):

        self.model = load_silero_vad()

    def is_speech(
        self,
        audio: np.ndarray,
        sample_rate=16000,
    ):

        if audio.ndim > 1:

            audio = audio.squeeze()

        audio = audio.astype(np.float32)

        if np.max(np.abs(audio)) > 1:

            audio /= 32768.0

        timestamps = get_speech_timestamps(
            audio,
            self.model,
            sampling_rate=sample_rate,
        )

        return len(timestamps) > 0