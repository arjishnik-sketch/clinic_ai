from app.normalizer import (
    clean_text,
    extract_phone,
    normalize_doctor,
    normalize_time,
    normalize_date,
)


def test_full_normalizer_pipeline():

    transcript = (
        "Hello Doctor Patil tomorrow around four in the evening "
        "my phone number is 987-654-3210"
    )

    cleaned = clean_text(transcript)

    assert cleaned == (
        "Hello Dr. Patil tomorrow around four in the evening "
        "my phone number is 987-654-3210"
    )

    doctor = normalize_doctor(cleaned)
    assert doctor == "Dr. Patil"

    phone = extract_phone(cleaned)
    assert phone == "9876543210"

    time = normalize_time(cleaned)
    assert time == "16:00"

    date = normalize_date(cleaned)

    assert date is not None
    assert len(date) == 10