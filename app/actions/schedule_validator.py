import json


def is_doctor_available(
    doctor: str,
    appointment_time: str
) -> bool:

    with open(
        "configs/doctors.json",
        "r",
        encoding="utf-8"
    ) as f:

        doctors = json.load(f)

    if doctor not in doctors:
        return False

    start = doctors[doctor]["start"]
    end = doctors[doctor]["end"]

    return start <= appointment_time <= end