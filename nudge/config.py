from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path

from dotenv import load_dotenv

from .logs import env_flag

PACKAGE = Path(__file__).resolve().parent
ROOT = PACKAGE.parent
DEFAULT_WAKE_WORD = "hey_nudge"


@dataclass
class Config:
    typesafe_api_key: str
    gemini_api_key: str
    elevenlabs_api_key: str
    elevenlabs_voice_id: str
    wake_word: str
    wake_threshold: float
    detailed_logs: bool = False


def bundled_wake_model(name: str = DEFAULT_WAKE_WORD) -> Path | None:
    """Locate a wake model shipped with Nudge, preferring the installed package copy."""
    filename = name if name.lower().endswith(".onnx") else f"{name}.onnx"
    for directory in (PACKAGE / "models", ROOT / "models"):
        candidate = directory / filename
        if candidate.is_file():
            return candidate
    return None


def _wake_word(value: str, base: Path = ROOT) -> str:
    """Resolve bundled wake models and relative ONNX paths."""
    if not value:
        return ""
    if value.lower() == DEFAULT_WAKE_WORD:
        bundled = bundled_wake_model(DEFAULT_WAKE_WORD)
        if bundled is not None:
            return str(bundled)
    if value.lower().endswith(".onnx") and not Path(value).is_absolute():
        resolved = base / value
        normalized = tuple(part.lower() for part in Path(value.replace("\\", "/")).parts)
        if resolved.is_file() or normalized != ("models", f"{DEFAULT_WAKE_WORD}.onnx"):
            return str(resolved)
        bundled = bundled_wake_model(DEFAULT_WAKE_WORD)
        if bundled is not None:
            return str(bundled)
        return str(resolved)
    return value


def load_environment() -> Path:
    env_file = Path.cwd() / ".env"
    if not env_file.is_file() and (ROOT / ".env").is_file():
        env_file = ROOT / ".env"
    load_dotenv(env_file)
    return env_file


def load_config() -> Config:
    env_file = load_environment()
    return Config(
        typesafe_api_key=os.environ.get("TYPESAFE_API_KEY", "").strip(),
        gemini_api_key=os.environ.get("GEMINI_API_KEY", "").strip(),
        elevenlabs_api_key=os.environ.get("ELEVENLABS_API_KEY", "").strip(),
        elevenlabs_voice_id=os.environ.get("ELEVENLABS_VOICE_ID", "JBFqnCBsd6RMkjVDRZzb").strip(),
        wake_word=_wake_word(os.environ.get("WAKE_WORD", DEFAULT_WAKE_WORD).strip(), env_file.parent),
        wake_threshold=float(os.environ.get("WAKE_THRESHOLD", "0.5")),
        detailed_logs=env_flag("NUDGE_DETAILED_LOGS"),
    )
