"""
Intent Router — maps LLM-extracted intent dicts to database actions.
Returns a natural-language confirmation string (TTS will speak this).

Usage:
    from app.actions.intent_router import handle_intent
    reply = await handle_intent({"intent": "book_appointment", "patient_name": "Ravi", ...})
"""
from loguru import logger
from app.database import repositories as repo

from app.actions.schedule_validator import (
    is_doctor_available
)

from app.actions.holiday_validator import (
    is_holiday
)

async def handle_intent(intent: dict) -> str:
    """
    Dispatch intent dict to the correct handler.
    Returns a spoken confirmation string.
    """
    action = (intent.get("intent") or "unknown").lower().strip()
    logger.info(f"Routing intent: '{action}'")

    handlers = {
        "book_appointment": _handle_book,
        "cancel":           _handle_cancel,
        "query":            _handle_query,
        "faq":              _handle_faq,
        "reschedule":       _handle_reschedule,
    }
    handler = handlers.get(action, _handle_unknown)
    return await handler(intent)


# ── Individual handlers ────────────────────────────────────────────────────────

async def _handle_book(intent: dict) -> str:

    name = intent.get("patient_name") or "Unknown Patient"
    phone = intent.get("phone") or ""

    date = intent.get("date") or "an unspecified date"
    time = intent.get("time") or "an unspecified time"

    doctor = intent.get("doctor") or "the doctor"
    
    if is_holiday(
        doctor,
        date
    ):

        return (
            f"{doctor} is unavailable on "
            f"{date} due to scheduled leave."
        )
    
    if not is_doctor_available(
            doctor,
            time
        ):

            return (
                f"{doctor} is unavailable "
                f"at {time}. "
                f"Please choose another slot."
            )

    notes = intent.get("notes") or ""

    available = await repo.is_slot_available(
        doctor,
        date,
        time
    )

    if not available:

        return (
            f"Sorry. {doctor} already has an appointment "
            f"on {date} at {time}. "
            f"Please choose another time."
        )

    patient_id = await repo.find_or_create_patient(
        name,
        phone
    )

    appt_id = await repo.create_appointment(
        patient_id,
        doctor,
        date,
        time,
        notes=notes
    )

    return (
        f"Appointment booked successfully. "
        f"Appointment ID {appt_id}. "
        f"{name} is scheduled with {doctor} "
        f"on {date} at {time}."
    )   

##

async def _handle_reschedule(
    intent: dict
) -> str:

    appt_id = intent.get("appointment_id")

    date = intent.get("date")

    time = intent.get("time")

    if not appt_id:

        return (
            "Please provide an appointment ID "
            "for rescheduling."
        )

    await repo.reschedule_appointment(
        appt_id,
        date,
        time
    )

    return (
        f"Appointment {appt_id} "
        f"has been rescheduled to "
        f"{date} at {time}."
    )

async def _handle_cancel(intent: dict) -> str:
    # TODO: Resolve appointment from patient name + date when appt_id is unavailable
    name = intent.get("patient_name") or "the patient"
    date = intent.get("date") or "that date"
    return (
        f"I can look up {name}'s appointment on {date} and cancel it. "
        "Please confirm the appointment ID to proceed."
    )


async def _handle_query(intent: dict) -> str:
    date = intent.get("date")
    appts = await repo.get_appointments(date)

    if not appts:
        suffix = f" on {date}" if date else ""
        return f"No scheduled appointments found{suffix}."

    # Return up to 5 appointments
    lines = []
    for a in appts[:5]:
        patient = await repo.get_patient(a["patient_id"])
        pname = patient["name"] if patient else f"Patient #{a['patient_id']}"
        lines.append(f"{a['time']} — {pname} with {a['doctor']}")

    header = f"Appointments{' on ' + date if date else ''}:"
    return header + "\n" + "\n".join(lines)

##

import json


async def _handle_faq(intent: dict) -> str:

    question = (
        intent.get("question")
        or intent.get("notes")
        or ""
    ).lower()

    with open(
        "configs/clinic_profile.json",
        "r",
        encoding="utf-8"
    ) as f:

        profile = json.load(f)

    if "timing" in question:
        return (
            f"Our clinic timings are "
            f"{profile['timings']}."
        )

    if "fee" in question:
        return (
            f"The consultation fee is "
            f"{profile['consultation_fee']} rupees."
        )

    if "address" in question:
        return (
            f"Our address is "
            f"{profile['address']}."
        )

    if "phone" in question:
        return (
            f"You can contact us on "
            f"{profile['phone']}."
        )

    return (
        "I couldn't find that information. "
        "Please contact the clinic directly."
    )

##

async def _handle_unknown(intent: dict) -> str:
    return (
        "I'm sorry, I didn't quite understand that. "
        "You can ask me to book, cancel, or query appointments."
    )
