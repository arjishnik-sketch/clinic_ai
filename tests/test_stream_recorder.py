import numpy as np

from app.audio import MicrophoneRecorder

recorder = MicrophoneRecorder()

audio = recorder.record_stream()

print(audio.shape)

print(np.max(audio))