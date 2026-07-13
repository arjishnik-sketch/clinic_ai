from app.audio.audio_stream import AudioStream

stream = AudioStream()

stream.start()

print("Listening...")

while True:

    frame = stream.read()

    print(frame.shape)