"""
Async SQLite connection manager using aiosqlite.
One connection per database (appointments / patients / logs).

Usage:
    from app.database.connection import get_db, close_all
    db = await get_db("appointments")
    await db.execute("SELECT ...")
"""
import aiosqlite
from app.config import settings

# Module-level connection cache
_connections: dict[str, aiosqlite.Connection] = {}

_DB_PATHS = {
    "appointments": f"{settings.data_dir}/appointments.db",
    "patients":     f"{settings.data_dir}/patients.db",
    "logs":         f"{settings.data_dir}/logs.db",
}


async def get_db(name: str) -> aiosqlite.Connection:
    """
    Get a reusable async SQLite connection.
    name: "appointments" | "patients" | "logs"
    """
    if name not in _DB_PATHS:
        raise ValueError(f"Unknown database name: {name}. Choose from {list(_DB_PATHS.keys())}")

    if name not in _connections:
        conn = await aiosqlite.connect(_DB_PATHS[name])
        conn.row_factory = aiosqlite.Row
        await conn.execute("PRAGMA journal_mode=WAL")  # better concurrent performance
        _connections[name] = conn

    return _connections[name]


async def close_all():
    """Close all open database connections (call on app shutdown)."""
    for name, conn in _connections.items():
        await conn.close()
    _connections.clear()
