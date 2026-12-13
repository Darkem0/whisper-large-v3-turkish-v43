"""Compare warmed sequential and batched long audio transcription with FFmpeg included."""
import argparse
import hashlib
import json
from pathlib import Path
from statistics import median
import subprocess
from time import perf_counter

import numpy as np
import torch
import transformers

from transcribe import load_model

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--audio", type=Path, required=True)
parser.add_argument("--model-dir", type=Path, required=True)
parser.add_argument("--label", required=True)
parser.add_argument("--device", default="cuda:0")
parser.add_argument("--out", type=Path, required=True)
args = parser.parse_args()


def decode(path):
    return np.frombuffer(subprocess.check_output([
        "ffmpeg", "-nostdin", "-v", "error", "-i", str(path),
        "-f", "f32le", "-ac", "1", "-ar", "16000", "-"
    ]), dtype="<f4").copy()


engine = load_model(args.model_dir, args.device)
audio = decode(args.audio)
options = {"language": "tr", "task": "transcribe", "num_beams": 1}
profiles = []
for name, settings in (
        ("sequential", {}),
        ("chunked", {"chunk_length_s": 30, "stride_length_s": 5, "batch_size": 4}),
        ("chunked", {"chunk_length_s": 30, "stride_length_s": 5, "batch_size": 8}),
):
    engine(audio[:16000*40], generate_kwargs=options, return_timestamps=True, **settings)
    timings = []
    torch.cuda.synchronize(args.device)
    torch.cuda.reset_peak_memory_stats(args.device)
    for _ in range(2):
        start = perf_counter()
        result = engine(decode(args.audio), generate_kwargs=options, return_timestamps=True, **settings)
        torch.cuda.synchronize(args.device)
        timings.append(perf_counter() - start)
    profiles.append({
        "mode": name, "settings": settings, "seconds": timings,
        "rtfx": round(len(audio) / 16000 / median(timings), 2),
        "peak_vram_mib": round(torch.cuda.max_memory_allocated(args.device) / 2**20, 1),
        "output_words": len(result["text"].split()),
        "segments": len(result.get("chunks", [])),
    })
args.out.write_text(json.dumps({
    "model": args.label, "device": torch.cuda.get_device_name(args.device),
    "audio_seconds": len(audio)/16000, "input_sha256": hashlib.sha256(args.audio.read_bytes()).hexdigest(),
    "torch": torch.__version__, "transformers": transformers.__version__,
    "cuda": torch.version.cuda, "dtype": "float16", "beams": 1,
    "scope": "two warm runs; FFmpeg decoding and pipeline included; no diarization",
    "profiles": profiles,
}, indent=2) + "\n")
