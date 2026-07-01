"""
Database migrations — run once at startup to create all tables.

Called automatically by app/api/server.py on startup.
Can also be run standalone:
    python -c "import asyncio; from app.database.migrations import run_migrations; asyncio.run(run_migrations())"
"""
from loguru import logger
from app.database.connection import get_db


APPOINTMENTS_DDL = """
CREATE TABLE IF NOT EXISTS appointments (

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    patient_id INTEGER NOT NULL,

    doctor TEXT NOT NULL,

    date TEXT NOT NULL,

    time TEXT NOT NULL,

    appointment_type TEXT DEFAULT 'consultation',

    status TEXT DEFAULT 'scheduled',

    notes TEXT DEFAULT '',

    created_at TEXT DEFAULT (datetime('now')),

    reminded_at TEXT DEFAULT NULL

);
"""

PATIENTS_DDL = """
CREATE TABLE IF NOT EXISTS patients (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    name        TEXT    NOT NULL,
    phone       TEXT    DEFAULT '',
    email       TEXT    DEFAULT '',
    dob         TEXT    DEFAULT NULL,
    gender      TEXT    DEFAULT NULL,
    address     TEXT    DEFAULT '',
    created_at  TEXT    DEFAULT (datetime('now'))
);
"""

LOGS_DDL = """
CREATE TABLE IF NOT EXISTS interaction_logs (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    session_id  TEXT    NOT NULL,
    transcript  TEXT    DEFAULT '',
    intent      TEXT    DEFAULT '',
    response    TEXT    DEFAULT '',
    timestamp   TEXT    DEFAULT (datetime('now'))
);
"""


async def run_migrations():
    logger.info("Running database migrations...")

    appt_db = await get_db("appointments")
    await appt_db.execute(APPOINTMENTS_DDL)
    await appt_db.commit()
    logger.info("  ✓ appointments table ready")

    pt_db = await get_db("patients")
    await pt_db.execute(PATIENTS_DDL)
    await pt_db.commit()
    logger.info("  ✓ patients table ready")

    log_db = await get_db("logs")
    await log_db.execute(LOGS_DDL)
    await log_db.commit()
    logger.info("  ✓ interaction_logs table ready")

    logger.info("Migrations complete.")
