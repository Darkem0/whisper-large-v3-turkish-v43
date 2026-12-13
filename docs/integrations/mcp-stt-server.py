"""Expose local Turkish speech-to-text over MCP stdio."""
import os
from pathlib import Path

import httpx
from mcp.server.fastmcp import FastMCP

MODEL = "whisper-tr-large-v3-v43"
API = os.environ.get("WHISPER_API_BASE", "http://127.0.0.1:8000/v1").rstrip("/")
AUDIO_ROOT = Path(os.environ.get("WHISPER_AUDIO_DIR", "demo")).expanduser().resolve()
EXTENSIONS = {".wav", ".mp3", ".flac", ".ogg", ".m4a", ".webm", ".mp4"}
mcp = FastMCP("whisper-tr-v43")


@mcp.tool()
def transcribe_turkish(audio_path: str) -> str:
    """Transcribe a Turkish audio file relative to the configured audio folder."""
    path = (AUDIO_ROOT / audio_path).resolve(strict=True)
    if not path.is_relative_to(AUDIO_ROOT) or not path.is_file():
        raise ValueError("Choose a file within the configured audio folder")
    if path.suffix.lower() not in EXTENSIONS or not 0 < path.stat().st_size <= 50 * 1024 * 1024:
        raise ValueError("Choose a supported audio file of up to 50 MiB")
    with path.open("rb") as audio:
        response = httpx.post(
            f"{API}/audio/transcriptions",
            data={"model": MODEL, "language": "tr"},
            files={"file": (path.name, audio)},
            timeout=180,
        )
    response.raise_for_status()
    return response.json()["text"]


if __name__ == "__main__":
    mcp.run(transport="stdio")
