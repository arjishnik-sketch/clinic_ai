#!/usr/bin/env python3
"""
Clinic AI — One-shot setup script.
Run from the project root:
    python installer/setup.py
"""
import subprocess
import sys
import os
import pathlib
import shutil

ROOT = pathlib.Path(__file__).parent.parent.resolve()

GREEN  = "\033[92m"
YELLOW = "\033[93m"
RED    = "\033[91m"
RESET  = "\033[0m"
BOLD   = "\033[1m"

def ok(msg):  print(f"  {GREEN}✓{RESET} {msg}")
def warn(msg):print(f"  {YELLOW}⚠{RESET}  {msg}")
def fail(msg):print(f"  {RED}✗{RESET} {msg}")
def step(msg):print(f"\n{BOLD}▶ {msg}{RESET}")


# ── Steps ─────────────────────────────────────────────────────────────────────

def create_dirs():
    step("Creating directory structure")
    dirs = [
        ROOT / "data",
        ROOT / "models" / "qwen",
        ROOT / "models" / "whisper",
        ROOT / "models" / "piper",
        ROOT / "configs",
        ROOT / "tests",
    ]
    for d in dirs:
        d.mkdir(parents=True, exist_ok=True)

    # Touch empty SQLite files so aiosqlite can open them
    for db in ["appointments.db", "patients.db", "logs.db"]:
        (ROOT / "data" / db).touch(exist_ok=True)

    ok("Directories and empty DB files ready")


def install_python_deps():
    step("Installing Python dependencies")
    req = ROOT / "requirements.txt"
    subprocess.check_call(
        [sys.executable, "-m", "pip", "install", "-r", str(req), "-q"]
    )
    ok("Python packages installed")


def setup_env():
    step("Setting up .env file")
    src = ROOT / ".env.example"
    dst = ROOT / ".env"
    if not dst.exists():
        shutil.copy(src, dst)
        ok(".env created from .env.example")
        print("     → Please review and edit .env before starting the app")
    else:
        ok(".env already exists (skipping)")


def check_ollama():
    step("Checking Ollama (LLM server)")
    try:
        import httpx
        r = httpx.get("http://localhost:11434/api/tags", timeout=5)
        r.raise_for_status()
        models = [m["name"] for m in r.json().get("models", [])]
        ok(f"Ollama is running ({len(models)} models installed)")

        qwen_installed = any("qwen" in m for m in models)
        if not qwen_installed:
            warn("Qwen model not found — pulling qwen2.5:7b (may take several minutes)…")
            subprocess.run(["ollama", "pull", "qwen2.5:7b"])
        else:
            qwen_ver = next(m for m in models if "qwen" in m)
            ok(f"Qwen model found: {qwen_ver}")

    except Exception as e:
        fail(f"Ollama not reachable: {e}")
        print("     → Install Ollama: https://ollama.com")
        print("     → Then run: ollama pull qwen2.5:7b")


def check_piper():
    step("Checking Piper TTS")
    piper_path = shutil.which("piper")
    if piper_path:
        ok(f"Piper binary found: {piper_path}")
    else:
        warn("Piper binary not found on PATH")
        print("     → Download from: https://github.com/rhasspy/piper/releases")
        print("     → Add to PATH, then download voice model to models/piper/")
        print("     → Voice model: en_US-lessac-medium.onnx")

    voice_dir = ROOT / "models" / "piper"
    onnx_files = list(voice_dir.glob("*.onnx"))
    if onnx_files:
        ok(f"Voice model found: {onnx_files[0].name}")
    else:
        warn("No .onnx voice model in models/piper/")
        print("     → Download from: https://huggingface.co/rhasspy/piper-voices")


def run_migrations():
    step("Initialising databases")
    try:
        import asyncio
        # Add project root to path
        sys.path.insert(0, str(ROOT))
        from app.database.migrations import run_migrations as _run
        asyncio.run(_run())
        ok("Database tables created")
    except Exception as e:
        fail(f"Migration failed: {e}")
        print("     → Run manually after fixing the error:")
        print("       python -c \"import asyncio; from app.database.migrations import run_migrations; asyncio.run(run_migrations())\"")


# ── Main ──────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    print(f"\n{BOLD}{'='*50}")
    print("  Clinic AI — Setup")
    print(f"{'='*50}{RESET}")
    print(f"  Project root: {ROOT}")

    create_dirs()
    setup_env()
    install_python_deps()
    check_ollama()
    check_piper()
    run_migrations()

    print(f"\n{GREEN}{BOLD}✅ Setup complete!{RESET}")
    print("\n  Start the app:")
    print("    python -m app.api.server")
    print("\n  Or with auto-reload:")
    print("    uvicorn app.api.server:app --reload --port 8000")
    print("\n  Dashboard → http://localhost:8000/")
    print("  API docs  → http://localhost:8000/docs\n")
