"""Add this turn-based STT service to a Pipecat voice pipeline."""
from pipecat.services.openai.stt import OpenAISTTService
from pipecat.transcriptions.language import Language


def build_turkish_stt(base_url: str = "http://127.0.0.1:8000/v1") -> OpenAISTTService:
    return OpenAISTTService(
        base_url=base_url,
        api_key="local",
        settings=OpenAISTTService.Settings(model="whisper-tr-large-v3-v43", language=Language.TR),
    )
