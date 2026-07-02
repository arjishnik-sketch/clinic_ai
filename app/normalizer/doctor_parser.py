"""
Normalize doctor names.
"""

from difflib import get_close_matches


DOCTORS = [
    "Dr. Patil",
    "Dr. Sharma",
    "Dr. Joshi",
    "Dr. Kulkarni",
]


def normalize_doctor(text: str):

    cleaned = (
        text.lower()
        .replace(".", "")
        .replace(",", "")
    )

    # ---------- Exact Match ----------

    for doctor in DOCTORS:

        doctor_name = doctor.lower().replace("dr.", "").strip()

        if doctor_name in cleaned:
            return doctor

    # ---------- Fuzzy Word Match ----------

    doctor_names = [
        doctor.replace("Dr.", "").strip().lower()
        for doctor in DOCTORS
    ]

    words = cleaned.split()

    for word in words:

        match = get_close_matches(
            word,
            doctor_names,
            n=1,
            cutoff=0.7,
        )

        if match:

            matched = match[0]

            for doctor in DOCTORS:

                if matched == doctor.replace("Dr.", "").strip().lower():
                    return doctor

    return None