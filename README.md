# Clinic AI — Local Voice Assistant for Clinics

## Quick Start
```bash
cd clinic_ai
python installer/setup.py        # installs deps & pulls models
python -m app.api.server         # starts API + dashboard
```
Open http://localhost:8000 in your browser.

## Stack
| Layer | Tech |
|-------|------|
| STT   | Whisper (local) |
| LLM   | Qwen via Ollama (local) |
| TTS   | Piper (local) |
| DB    | SQLite (appointments / patients / logs) |
| API   | FastAPI |
| Dashboard | HTML + HTMX |

## Folder Map
```
clinic_ai/
├── app/          # All application modules
│   ├── stt/          → Whisper transcriber
│   ├── llm/          → Qwen client (Ollama)
│   ├── tts/          → Piper synthesizer
│   ├── actions/      → Intent router
│   ├── database/     → SQLite repos + migrations
│   ├── scheduler/    → APScheduler reminder jobs
│   ├── api/          → FastAPI server + routes
│   └── dashboard/    → HTML dashboard
├── models/       # Downloaded model weights (gitignored)
├── data/         # SQLite database files
├── configs/      # YAML config
├── tests/        # Pytest suite
└── installer/    # One-shot setup script
```

## Voice Flow
```
Mic Audio → STT (Whisper) → Transcript → LLM (Qwen) → Intent JSON
  → Action Handler → DB → Confirmation Text → TTS (Piper) → Audio
```
