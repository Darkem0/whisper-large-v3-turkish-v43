"""Local OpenAI-style transcription endpoint. Run one worker per model."""
import os
from pathlib import Path
import tempfile
from threading import Lock

from fastapi import FastAPI, File, Form, HTTPException, UploadFile
from transcribe import load_model, transcribe

MODEL_ID = 'whisper-tr-large-v3-v43'
MODEL_DIR = os.environ.get('WHISPER_MODEL_DIR', '/weights')
DEVICE = os.environ.get('WHISPER_DEVICE', 'auto')
MAX_BYTES = 50 * 1024 * 1024
app = FastAPI()
lock = Lock()
engine = None


@app.get('/health')
def health():
    return {'status': 'ok', 'model_loaded': engine is not None}


@app.get('/v1/models')
def models():
    return {'object': 'list', 'data': [{'id': MODEL_ID, 'object': 'model'}]}


@app.post('/v1/audio/transcriptions')
def audio_transcriptions(file: UploadFile = File(...), model: str = Form(MODEL_ID),
                         language: str = Form('tr'), response_format: str = Form('json')):
    global engine
    if model != MODEL_ID or language not in ('tr', 'turkish') or response_format not in ('json','verbose_json'):
        raise HTTPException(400, 'Expected the local model, Turkish language and json or verbose_json')
    with tempfile.TemporaryDirectory() as root:
        path = Path(root) / 'audio'
        size = 0
        with path.open('wb') as target:
            while chunk := file.file.read(1024 * 1024):
                size += len(chunk)
                if size > MAX_BYTES:
                    raise HTTPException(413, 'Audio file exceeds 50 MiB')
                target.write(chunk)
        if not size:
            raise HTTPException(400, 'Empty audio file')
        with lock:
            if engine is None:
                engine = load_model(MODEL_DIR, DEVICE)
            try:
                return transcribe(engine, path, timestamps=response_format == 'verbose_json')
            except ValueError as exc:
                raise HTTPException(422, 'Audio could not be decoded') from exc
