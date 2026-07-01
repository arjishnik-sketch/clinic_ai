"""
APScheduler background job — sends appointment reminders.
Runs every 30 seconds, finds appointments within the next 60 minutes,
and calls send_reminder() for each unnotified one.

Plug in your SMS / WhatsApp / IVR call inside send_reminder().
"""
from datetime import datetime, timedelta
from loguru import logger
from apscheduler.schedulers.asyncio import AsyncIOScheduler
from app.database.connection import get_db
from app.database.repositories import mark_reminded
from app.config import settings


scheduler = AsyncIOScheduler(timezone=settings.timezone)


async def check_and_remind():
    """
    Called every CHECK_INTERVAL seconds.
    Queries for upcoming appointments not yet reminded, triggers send_reminder().
    """
    now = datetime.now()
    window_end = now + timedelta(minutes=60)

    db = await get_db("appointments")
    cursor = await db.execute(
        """
        SELECT a.id, a.patient_id, a.doctor, a.date, a.time, a.notes,
               p.name, p.phone
        FROM appointments a
        JOIN patients p ON p.id = a.patient_id
        WHERE a.status = 'scheduled'
          AND a.reminded_at IS NULL
          AND datetime(a.date || ' ' || a.time) BETWEEN ? AND ?
        """,
        (now.strftime("%Y-%m-%d %H:%M"), window_end.strftime("%Y-%m-%d %H:%M")),
    )
    rows = await cursor.fetchall()

    for row in rows:
        appt = dict(row)
        await send_reminder(appt)
        await mark_reminded(appt["id"], datetime.now().isoformat())

    if rows:
        logger.info(f"Sent {len(rows)} reminder(s)")


async def send_reminder(appt: dict):
    """
    TODO: Replace this stub with real notification logic.

    appt keys: id, patient_id, doctor, date, time, notes, name, phone

    Options:
      - SMS via Twilio / MSG91
      - WhatsApp via Twilio / Gupshup
      - IVR call via Exotel / Plivo
      - Email via SMTP
    """
    logger.info(
        f"[REMINDER] #{appt['id']} | {appt['name']} ({appt['phone']}) | "
        f"Dr. {appt['doctor']} | {appt['date']} {appt['time']}"
    )
    # Example Twilio SMS stub:
    # from twilio.rest import Client
    # client = Client(account_sid, auth_token)
    # client.messages.create(
    #     to=appt["phone"],
    #     from_="+1234567890",
    #     body=f"Reminder: Appointment with Dr. {appt['doctor']} at {appt['time']} today."
    # )


def start_scheduler():
    scheduler.add_job(
        check_and_remind,
        trigger="interval",
        seconds=30,
        id="appointment_reminders",
        replace_existing=True,
    )
    scheduler.start()
    logger.info("Reminder scheduler started (interval: 30s)")
