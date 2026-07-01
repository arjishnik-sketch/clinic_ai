"""
Appointments REST API.

GET    /api/appointments/         — list (filter by ?date=YYYY-MM-DD)
POST   /api/appointments/         — create
GET    /api/appointments/{id}     — get single
DELETE /api/appointments/{id}     — cancel
PATCH  /api/appointments/{id}/complete — mark completed
"""
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from app.database import repositories as repo

router = APIRouter()


class AppointmentIn(BaseModel):
    patient_name: str
    phone: str = ""
    doctor: str
    date: str           # YYYY-MM-DD
    time: str           # HH:MM
    notes: str = ""


@router.get("/", summary="List appointments")
async def list_appointments(date: str | None = None, status: str = "scheduled"):
    return await repo.get_appointments(date=date, status=status)


@router.post("/", summary="Book an appointment")
async def create_appointment(body: AppointmentIn):
    patient_id = await repo.find_or_create_patient(body.patient_name, body.phone)
    appt_id    = await repo.create_appointment(
        patient_id=patient_id,
        doctor=body.doctor,
        date=body.date,
        time=body.time,
        notes=body.notes,
    )
    return {"appointment_id": appt_id, "patient_id": patient_id}


@router.get("/{appt_id}", summary="Get single appointment")
async def get_appointment(appt_id: int):
    appt = await repo.get_appointment_by_id(appt_id)
    if not appt:
        raise HTTPException(status_code=404, detail="Appointment not found")
    return appt


@router.delete("/{appt_id}", summary="Cancel an appointment")
async def cancel_appointment(appt_id: int):
    await repo.cancel_appointment(appt_id)
    return {"status": "cancelled", "appointment_id": appt_id}


@router.patch("/{appt_id}/complete", summary="Mark appointment as completed")
async def complete_appointment(appt_id: int):
    await repo.complete_appointment(appt_id)
    return {"status": "completed", "appointment_id": appt_id}
