from collections import deque

import numpy as np

from app.audio.audio_stream import AudioStream
from app.audio.vad_stream import SileroVAD


stream = AudioStream()

vad = SileroVAD()

stream.start()

buffer = deque(maxlen=16000)

print("Listening...")

while True:

    frame = stream.read()

    frame = frame.squeeze()

    buffer.extend(frame.tolist())

    if len(buffer) < 16000:

        continue

    audio = np.array(
        buffer,
        dtype=np.int16,
    )

    if vad.is_speech(audio):

        print("🟢 Speech")

    else:

        print("⚫ Silence")