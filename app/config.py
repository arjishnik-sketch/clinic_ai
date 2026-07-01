"""
Central settings object — reads .env, then falls back to configs/app.yaml defaults.

Usage anywhere in the app:
    from app.config import settings
    print(settings.qwen_model)
"""
import pathlib
import yaml
from pydantic_settings import BaseSettings

_YAML_PATH = pathlib.Path(__file__).parent.parent / "configs" / "app.yaml"
_YAML: dict = {}
if _YAML_PATH.exists():
    _YAML = yaml.safe_load(_YAML_PATH.read_text())


class Settings(BaseSettings):
    app_env: str = "development"
    log_level: str = "INFO"
    timezone: str = _YAML.get("app", {}).get("timezone", "Asia/Kolkata")

    # Paths
    data_dir: str = "./data"
    models_dir: str = "./models"

    # Whisper STT
    whisper_model: str = _YAML.get("stt", {}).get("model", "base")
    whisper_language: str = _YAML.get("stt", {}).get("language", "en")
    whisper_device: str = _YAML.get("stt", {}).get("device", "cpu")

    # Qwen LLM via Ollama
    ollama_host: str = "http://localhost:11434"
    qwen_model: str = _YAML.get("llm", {}).get("model", "qwen2.5:7b")
    llm_temperature: float = _YAML.get("llm", {}).get("temperature", 0.3)
    llm_max_tokens: int = _YAML.get("llm", {}).get("max_tokens", 512)
    llm_system_prompt: str = _YAML.get("llm", {}).get("system_prompt", "You are a clinic assistant.")

    # Piper TTS
    piper_voice: str = _YAML.get("tts", {}).get("voice", "en_US-lessac-medium")

    # FastAPI
    api_host: str = "0.0.0.0"
    api_port: int = 8000
    secret_key: str = "change-me"

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"


settings = Settings()
