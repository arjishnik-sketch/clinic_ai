from app.stt.transcriber import Transcriber


class STTFactory:

    @staticmethod
    def create():
        return Transcriber()