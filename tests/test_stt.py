"""Unit tests for STT transcriber (Whisper model mocked)."""
import pytest
from unittest.mock import patch, MagicMock


@patch("app.stt.transcriber.whisper.load_model")
def test_transcribe_returns_clean_text(mock_load):
    mock_model = MagicMock()
    mock_model.transcribe.return_value = {"text": "  Book appointment for Ravi  "}
    mock_load.return_value = mock_model

    from app.stt.transcriber import Transcriber
    t = Transcriber()
    result = t.transcribe("fake_audio.wav")

    assert result == "Book appointment for Ravi"
    mock_model.transcribe.assert_called_once()


@patch("app.stt.transcriber.whisper.load_model")
def test_transcribe_bytes(mock_load, tmp_path):
    mock_model = MagicMock()
    mock_model.transcribe.return_value = {"text": "Hello clinic"}
    mock_load.return_value = mock_model

    from app.stt.transcriber import Transcriber
    t = Transcriber()
    result = t.transcribe_bytes(b"fake audio data", suffix=".wav")

    assert result == "Hello clinic"
