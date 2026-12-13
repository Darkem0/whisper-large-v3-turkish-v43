"""Use as the STT provider of a LiveKit Agents AgentSession."""
from livekit.plugins import openai


def build_turkish_stt(base_url: str = "http://127.0.0.1:8000/v1") -> openai.STT:
    return openai.STT(
        base_url=base_url,
        api_key="local",
        language="tr",
        model="whisper-tr-large-v3-v43",
    )
