import queue
import sounddevice as sd
import numpy as np


class AudioStream:

    def __init__(
        self,
        samplerate=16000,
        channels=1,
        block_duration=0.03,
    ):

        self.samplerate = samplerate
        self.channels = channels

        self.block_size = int(
            samplerate * block_duration
        )

        self.queue = queue.Queue()

        self.stream = None

    def _callback(
        self,
        indata,
        frames,
        time,
        status,
    ):

        if status:
            print(status)

        self.queue.put(
            indata.copy()
        )

    def start(self):

        self.stream = sd.InputStream(
            samplerate=self.samplerate,
            channels=self.channels,
            blocksize=self.block_size,
            dtype="int16",
            callback=self._callback,
        )

        self.stream.start()

    def stop(self):

        if self.stream:

            self.stream.stop()
            self.stream.close()

    def read(self):

        return self.queue.get()