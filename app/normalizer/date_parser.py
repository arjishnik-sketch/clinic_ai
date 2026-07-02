"""
Resolve relative dates.
"""

from datetime import date, timedelta


def normalize_date(text: str):

    today = date.today()

    lower = text.lower()

    if "today" in lower:
        return today.isoformat()

    if "tomorrow" in lower:
        return (today + timedelta(days=1)).isoformat()

    if "day after tomorrow" in lower:
        return (today + timedelta(days=2)).isoformat()

    return None