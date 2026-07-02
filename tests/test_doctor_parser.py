from app.normalizer.doctor_parser import normalize_doctor


def test_exact():

    assert normalize_doctor(
        "I want Dr Patil"
    ) == "Dr. Patil"


def test_patel():

    assert normalize_doctor(
        "I want Dr Patel"
    ) == "Dr. Patil"


def test_patle():

    assert normalize_doctor(
        "I want Dr Patle"
    ) == "Dr. Patil"


def test_only_surname():

    assert normalize_doctor(
        "Patel tomorrow"
    ) == "Dr. Patil"