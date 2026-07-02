"""
Basic transcript cleanup.
"""

import re


def clean_text(text: str) -> str:
    """
    General cleanup before any parsing.
    """

    text = " ".join(text.split())

    text = text.replace("Doctor", "Dr.")
    text = text.replace("Dr ", "Dr. ")

    text = re.sub(r"\s+", " ", text)

    return text.strip()