"""
FastAPI application entry point.

Start the server:
    python -m app.api.server
    # or
    uvicorn app.api.server:app --reload --host 0.0.0.0 --port 8000

API docs auto-generated at:
    http://localhost:8000/docs
    http://localhost:8000/redoc
"""
import uvicorn
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from loguru import logger

from app.config import settings
from app.database.migrations import run_migrations
from app.database.connection import close_all
from app.scheduler.reminder_job import start_scheduler
from app.api.routes import voice, appointments, patients
from app.dashboard.router import dashboard_router


app = FastAPI(
    title="Clinic AI",
    version="0.1.0",
    description="Local voice-powered clinic assistant — STT + LLM + TTS, all offline.",
)

# CORS — allow all origins for local dev; restrict in production
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register routers
app.include_router(voice.router,        prefix="/api/voice",       tags=["Voice"])
app.include_router(appointments.router, prefix="/api/appointments", tags=["Appointments"])
app.include_router(patients.router,     prefix="/api/patients",     tags=["Patients"])
app.include_router(dashboard_router)                                # serves GET /


@app.on_event("startup")
async def on_startup():
    logger.info("=" * 50)
    logger.info("  Clinic AI starting up")
    logger.info("=" * 50)
    await run_migrations()
    start_scheduler()
    logger.info(f"  Dashboard → http://{settings.api_host}:{settings.api_port}/")
    logger.info(f"  API docs  → http://{settings.api_host}:{settings.api_port}/docs")


@app.on_event("shutdown")
async def on_shutdown():
    logger.info("Clinic AI shutting down...")
    await close_all()


if __name__ == "__main__":
    uvicorn.run(
        "app.api.server:app",
        host=settings.api_host,
        port=settings.api_port,
        reload=True,
        log_level=settings.log_level.lower(),
    )
