"""
Data access layer — all database queries live here.
Import and call these from action handlers and API routes.

Usage:
    from app.database import repositories as repo
    appt_id = await repo.create_appointment(1, "Dr. Sharma", "2025-07-01", "10:00")
    appts   = await repo.get_appointments("2025-07-01")
"""
from loguru import logger
from app.database.connection import get_db

# Slot Availability

async def is_slot_available(
    doctor: str,
    date: str,
    time: str
) -> bool:

    db = await get_db("appointments")

    cursor = await db.execute(
        """
        SELECT id
        FROM appointments
        WHERE doctor = ?
        AND date = ?
        AND time = ?
        AND status = 'scheduled'
        """,
        (doctor, date, time)
    )

    row = await cursor.fetchone()

    return row is None

# ── Appointments ──────────────────────────────────────────────────────────────

async def create_appointment(
    patient_id: int,
    doctor: str,
    date: str,
    time: str,
    appointment_type: str = "consultation",
    notes: str = "",
) -> int:
    ##
    
    """Insert a new appointment. Returns the new appointment ID."""
    db = await get_db("appointments")
    cursor = await db.execute(
        """
        INSERT INTO appointments
        (
            patient_id,
            doctor,
            date,
            time,
            appointment_type,
            notes
        )
        VALUES
        (?, ?, ?, ?, ?, ?)
        """,
        (
            patient_id,
            doctor,
            date,
            time,
            appointment_type,
            notes
        ),
    )
    await db.commit()
    logger.info(f"Created appointment #{cursor.lastrowid} for patient {patient_id}")
    return cursor.lastrowid


async def get_appointments(date: str | None = None, status: str = "scheduled") -> list[dict]:
    """
    Return appointments, optionally filtered by date.
    date: "YYYY-MM-DD" or None for all future appointments.
    """
    db = await get_db("appointments")
    if date:
        cursor = await db.execute(
            "SELECT * FROM appointments WHERE date=? AND status=? ORDER BY time",
            (date, status),
        )
    else:
        cursor = await db.execute(
            "SELECT * FROM appointments WHERE status=? ORDER BY date, time",
            (status,),
        )
    rows = await cursor.fetchall()
    return [dict(r) for r in rows]


async def get_appointment_by_id(appt_id: int) -> dict | None:
    db = await get_db("appointments")
    cursor = await db.execute("SELECT * FROM appointments WHERE id=?", (appt_id,))
    row = await cursor.fetchone()
    return dict(row) if row else None


async def cancel_appointment(appt_id: int) -> bool:
    db = await get_db("appointments")
    await db.execute(
        "UPDATE appointments SET status='cancelled' WHERE id=?", (appt_id,)
    )
    await db.commit()
    logger.info(f"Cancelled appointment #{appt_id}")
    return True

##

async def reschedule_appointment(
    appt_id: int,
    new_date: str,
    new_time: str
) -> bool:

    db = await get_db("appointments")

    await db.execute(
        """
        UPDATE appointments
        SET date = ?,
            time = ?
        WHERE id = ?
        """,
        (
            new_date,
            new_time,
            appt_id
        )
    )

    await db.commit()

    return True

##
async def complete_appointment(appt_id: int) -> bool:
    db = await get_db("appointments")
    await db.execute(
        "UPDATE appointments SET status='completed' WHERE id=?", (appt_id,)
    )
    await db.commit()
    return True


async def mark_reminded(appt_id: int, timestamp: str) -> None:
    db = await get_db("appointments")
    await db.execute(
        "UPDATE appointments SET reminded_at=? WHERE id=?", (timestamp, appt_id)
    )
    await db.commit()


# ── Patients ──────────────────────────────────────────────────────────────────

##

async def find_or_create_patient(
    name: str,
    phone: str = ""
) -> int:

    db = await get_db("patients")

    if phone:

        cursor = await db.execute(
            """
            SELECT id
            FROM patients
            WHERE phone = ?
            """,
            (phone,)
        )

    else:

        cursor = await db.execute(
            """
            SELECT id
            FROM patients
            WHERE name = ?
            """,
            (name,)
        )

    row = await cursor.fetchone()

    if row:
        return row["id"]

    cursor = await db.execute(
        """
        INSERT INTO patients
        (name, phone)
        VALUES (?, ?)
        """,
        (name, phone)
    )

    await db.commit()

    logger.info(
        f"Created new patient: {name} ({phone}) "
        f"→ ID {cursor.lastrowid}"
    )

    return cursor.lastrowid

##

async def get_patient(patient_id: int) -> dict | None:
    db = await get_db("patients")
    cursor = await db.execute("SELECT * FROM patients WHERE id=?", (patient_id,))
    row = await cursor.fetchone()
    return dict(row) if row else None


# ── Logs ──────────────────────────────────────────────────────────────────────

async def log_interaction(
    session_id: str,
    transcript: str,
    intent: str,
    response: str,
) -> None:
    db = await get_db("logs")
    await db.execute(
        "INSERT INTO interaction_logs (session_id, transcript, intent, response) VALUES (?,?,?,?)",
        (session_id, transcript, intent, response),
    )
    await db.commit()
