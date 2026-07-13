import re


DOCTORS = {
    "patil": "Dr. Patil",
    "patel": "Dr. Patil",
    "fatim": "Dr. Fatim",
    "fatima": "Dr. Fatim",
    "sharma": "Dr. Sharma",
}


def extract_doctor(text: str):

    text = text.lower()

    for keyword, doctor in DOCTORS.items():

        if re.search(rf"\b{keyword}\b", text):

            return doctor

    return None