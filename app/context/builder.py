"""
Build structured context before sending anything to the LLM.
"""

from app.normalizer import (
    clean_text,
    extract_phone,
    normalize_doctor,
    normalize_time,
    normalize_date,
)


def build_context(transcript: str) -> dict:
    """
    Converts raw Whisper transcript into structured context.
    """

    cleaned = clean_text(transcript)

    return {
        "raw_transcript": transcript,
        "clean_transcript": cleaned,
        "doctor": normalize_doctor(cleaned),
        "phone": extract_phone(cleaned),
        "time": normalize_time(cleaned),
        "date": normalize_date(cleaned),
    }