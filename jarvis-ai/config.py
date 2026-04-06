"""Application configuration for JARVIS Phase 1."""

from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path

try:
    from dotenv import load_dotenv
except ImportError:  # pragma: no cover - optional dependency guard
    def load_dotenv(*args: object, **kwargs: object) -> bool:
        _ = args, kwargs
        return False


@dataclass(slots=True)
class Settings:
    """Runtime settings loaded from environment variables."""

    app_name: str = "jarvis-ai"
    log_level: str = "INFO"
    log_file: str = "logs/jarvis.log"
    llm_provider: str = "openai"
    openai_api_key: str | None = None
    openai_model: str = "gpt-4o-mini"
    system_prompt: str = (
        "You are a production-focused AI assistant. Provide concise, factual responses."
    )
    history_window: int = 10


def _load_simple_env_file(env_path: Path) -> None:
    """Fallback parser for `.env` when python-dotenv is unavailable."""

    if not env_path.exists():
        return

    for line in env_path.read_text().splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        os.environ.setdefault(key.strip(), value.strip())


def load_settings(env_file: str | Path = ".env") -> Settings:
    """Load settings from `.env` and process environment.

    Args:
        env_file: Path to dotenv file.

    Returns:
        Settings object with defaults and environment overrides.
    """

    env_path = Path(env_file)
    loaded = load_dotenv(dotenv_path=env_path, override=False)
    if not loaded:
        _load_simple_env_file(env_path)

    return Settings(
        app_name=os.getenv("APP_NAME", "jarvis-ai"),
        log_level=os.getenv("LOG_LEVEL", "INFO"),
        log_file=os.getenv("LOG_FILE", "logs/jarvis.log"),
        llm_provider=os.getenv("LLM_PROVIDER", "openai").lower(),
        openai_api_key=os.getenv("OPENAI_API_KEY"),
        openai_model=os.getenv("OPENAI_MODEL", "gpt-4o-mini"),
        system_prompt=os.getenv(
            "SYSTEM_PROMPT",
            "You are a production-focused AI assistant. Provide concise, factual responses.",
        ),
        history_window=int(os.getenv("HISTORY_WINDOW", "10")),
    )
