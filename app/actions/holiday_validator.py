import json


def is_holiday(
    doctor: str,
    appointment_date: str
) -> bool:

    with open(
        "configs/doctor_holidays.json",
        "r",
        encoding="utf-8"
    ) as f:

        holidays = json.load(f)

    return (
        doctor in holidays
        and
        appointment_date in holidays[doctor]
    )