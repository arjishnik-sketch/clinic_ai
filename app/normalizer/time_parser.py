"""
Normalize common spoken times.
"""

import re

TIME_WORDS = {
    "one": 1,
    "two": 2,
    "three": 3,
    "four": 4,
    "five": 5,
    "six": 6,
    "seven": 7,
    "eight": 8,
    "nine": 9,
    "ten": 10,
    "eleven": 11,
    "twelve": 12,
}


def normalize_time(text: str):

    lower = text.lower()

    # Handle "4 pm"
    match = re.search(r"\b(\d{1,2})\s*(am|pm)\b", lower)

    if match:

        hour = int(match.group(1))

        if match.group(2) == "pm" and hour != 12:
            hour += 12

        return f"{hour:02d}:00"

    # Handle "four in the evening"
    for word, value in TIME_WORDS.items():

        if re.search(rf"\b{word}\b", lower):

            if (
                "evening" in lower
                or "afternoon" in lower
                or "pm" in lower
            ):
                if value != 12:
                    value += 12

            return f"{value:02d}:00"

    return None