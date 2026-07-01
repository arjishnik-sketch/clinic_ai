"""Integration tests for appointment + patient repositories (in-memory SQLite)."""
import pytest
import aiosqlite
from unittest.mock import AsyncMock, patch


async def _make_in_memory_db():
    conn = await aiosqlite.connect(":memory:")
    conn.row_factory = aiosqlite.Row
    await conn.execute("""
        CREATE TABLE appointments (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            patient_id INTEGER,
            doctor TEXT,
            date TEXT,
            time TEXT,

            appointment_type TEXT DEFAULT 'consultation',

            status TEXT DEFAULT 'scheduled',

            notes TEXT DEFAULT '',

            created_at TEXT DEFAULT (datetime('now')),

            reminded_at TEXT
        )
    """)
    await conn.execute("""
        CREATE TABLE patients (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT, phone TEXT DEFAULT ''
        )
    """)
    await conn.commit()
    return conn


@pytest.mark.asyncio
async def test_create_and_retrieve_appointment():
    conn = await _make_in_memory_db()

    with patch("app.database.connection.get_db", new=AsyncMock(return_value=conn)):
        from app.database import repositories as repo

        pid = await repo.find_or_create_patient("Ravi", "9999999999")
        assert pid == 1

        # Second call should return same patient
        pid2 = await repo.find_or_create_patient("Ravi", "9999999999")
        assert pid2 == 1

        appt_id = await repo.create_appointment(pid, "Dr. Sharma", "2025-07-01", "10:00", "follow-up")
        assert appt_id == 1

        appts = await repo.get_appointments("2025-07-01")
        assert len(appts) == 1
        assert appts[0]["doctor"] == "Dr. Sharma"
        assert appts[0]["time"] == "10:00"


@pytest.mark.asyncio
async def test_cancel_appointment():
    conn = await _make_in_memory_db()

    with patch("app.database.connection.get_db", new=AsyncMock(return_value=conn)):
        from app.database import repositories as repo

        pid = await repo.find_or_create_patient("Meera", "8888888888")
        appt_id = await repo.create_appointment(pid, "Dr. Joshi", "2025-07-02", "11:00")

        await repo.cancel_appointment(appt_id)

        appts = await repo.get_appointments("2025-07-02", status="scheduled")
        assert len(appts) == 0

        appts_cancelled = await repo.get_appointments("2025-07-02", status="cancelled")
        assert len(appts_cancelled) == 1
