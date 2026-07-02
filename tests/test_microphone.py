from app.audio import MicrophoneRecorder
from app.stt.transcriber import Transcriber


def test_microphone():

    recorder = MicrophoneRecorder()

    audio = recorder.record(20)

    transcriber = Transcriber()

    text = transcriber.transcribe_bytes(audio)

    print("\n============================")
    print(text)
    print("============================")