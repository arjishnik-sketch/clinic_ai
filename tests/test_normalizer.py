from app.normalizer.normalizer import (
    normalize_transcript,
    resolve_relative_date,
)


def test_normalizer():

    text = "Doctor Patil tomorrow my phone is 987-654-3210"

    cleaned = normalize_transcript(text)

    assert "Dr." in cleaned

    assert "9876543210" in cleaned


def test_relative_date():

    result = resolve_relative_date("tomorrow")

    assert len(result) == 10