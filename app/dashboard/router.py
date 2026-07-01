"""Serves the HTML dashboard at GET /"""
from fastapi import APIRouter
from fastapi.responses import HTMLResponse

dashboard_router = APIRouter()


@dashboard_router.get("/", response_class=HTMLResponse, include_in_schema=False)
async def dashboard():
    from app.dashboard.templates import DASHBOARD_HTML
    return DASHBOARD_HTML
