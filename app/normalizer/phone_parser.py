"""
Extract phone numbers from transcript.
"""

import re


def extract_phone(text: str):

    match = re.search(r'(\+?\d[\d\s\-]{8,}\d)', text)

    if not match:
        return None

    phone = re.sub(r"\D", "", match.group())

    if len(phone) >= 10:
        return phone

    return None