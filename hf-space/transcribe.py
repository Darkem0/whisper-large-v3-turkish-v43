"""Transcribe a local audio file with the release checkpoint."""
import argparse
import json
import subprocess
from pathlib import Path

import numpy as np
import torch
from faster_whisper.vad import VadOptions, get_speech_timestamps
from transformers import pipeline

ROOT = Path(__file__).resolve().parent.parent
VAD = VadOptions(threshold=.65, min_speech_duration_ms=200, min_silence_duration_ms=500)


def load_model(model_dir, device):
    if device == 'auto':
        device = 'cuda:0' if torch.cuda.is_available() else 'cpu'
    return pipeline(
        'automatic-speech-recognition',
        model=str(Path(model_dir).resolve()),
        device=device,
        dtype=torch.float16 if str(device).startswith('cuda:') else torch.float32,
        model_kwargs={'local_files_only': True, 'attn_implementation': 'sdpa'},
    )


def transcribe(asr, audio, *, timestamps=False):
    try:
        pcm = subprocess.run(
            ['ffmpeg','-nostdin','-v','error','-i',str(audio),'-ac','1','-ar','16000','-f','f32le','-'],
            stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=True, timeout=180,
        ).stdout
    except (subprocess.CalledProcessError, subprocess.TimeoutExpired) as exc:
        raise ValueError('Audio could not be decoded by FFmpeg') from exc
    wave = np.frombuffer(pcm,dtype='<f4').copy()
    if not wave.size:
        raise ValueError('Decoded audio is empty')
    if not get_speech_timestamps(wave,VAD):
        return {'text':'','segments':[]} if timestamps else {'text':''}
    options = {'language': 'tr', 'task': 'transcribe', 'num_beams': 5}
    # Segment timestamps also enable Whisper's native sequential long-form path.
    data = asr(wave, return_timestamps=True, generate_kwargs=options)
    result = {'text': data['text'].strip()}
    if timestamps:
        result['segments'] = data.get('chunks', [])
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('audio', type=Path)
    parser.add_argument('--model-dir', type=Path, default=ROOT / 'model')
    parser.add_argument('--device', choices=('auto', 'cpu', 'cuda:0'), default='auto')
    parser.add_argument('--timestamps', action='store_true')
    args = parser.parse_args()
    if not args.audio.is_file():
        parser.error(f'Audio file not found: {args.audio}')
    asr = load_model(args.model_dir, args.device)
    print(json.dumps(transcribe(asr, args.audio, timestamps=args.timestamps), ensure_ascii=False))


if __name__ == '__main__':
    main()
