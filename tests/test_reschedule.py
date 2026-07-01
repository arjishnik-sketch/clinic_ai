import pytest

from app.database.migrations import run_migrations
from app.database import repositories as repo


@pytest.mark.asyncio
async def test_reschedule():

    await run_migrations()

    patient_id = await repo.find_or_create_patient(
        "Arjish",
        "9999999999"
    )

    appt_id = await repo.create_appointment(
        patient_id,
        "Dr Patil",
        "2026-07-01",
        "16:00"
    )

    await repo.reschedule_appointment(
        appt_id,
        "2026-07-02",
        "17:00"
    )

    appt = await repo.get_appointment_by_id(
        appt_id
    )

    assert appt["date"] == "2026-07-02"
    assert appt["time"] == "17:00"