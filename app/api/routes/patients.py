"""
Patients REST API.

POST /api/patients/find-or-create  — find or create patient by name+phone
GET  /api/patients/{id}            — get patient details
"""
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from app.database import repositories as repo

router = APIRouter()


class PatientIn(BaseModel):
    name: str
    phone: str = ""


@router.post("/find-or-create", summary="Find or create patient")
async def find_or_create(body: PatientIn):
    patient_id = await repo.find_or_create_patient(body.name, body.phone)
    return {"patient_id": patient_id, "name": body.name, "phone": body.phone}


@router.get("/{patient_id}", summary="Get patient details")
async def get_patient(patient_id: int):
    patient = await repo.get_patient(patient_id)
    if not patient:
        raise HTTPException(status_code=404, detail="Patient not found")
    return patient
