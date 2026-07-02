"""
Normalizes Whisper transcripts before sending them to the LLM.
"""

import re
from datetime import date, timedelta


def normalize_transcript(text: str) -> str:
    """
    Clean up common Whisper output before it reaches the LLM.
    """

    # Remove extra spaces
    text = " ".join(text.split())

    # Remove commas from phone numbers
    text = re.sub(r"(\d)[-, ](\d)", r"\1\2", text)

    # Standardize doctor titles
    text = text.replace("Doctor", "Dr.")
    text = text.replace("Dr ", "Dr. ")

    return text


def resolve_relative_date(text: str) -> str:
    """
    Convert simple relative dates into ISO format.
    """

    today = date.today()

    lower = text.lower()

    if "day after tomorrow" in lower:
        return (today + timedelta(days=2)).isoformat()

    if "tomorrow" in lower:
        return (today + timedelta(days=1)).isoformat()

    if "today" in lower:
        return today.isoformat()

    return ""