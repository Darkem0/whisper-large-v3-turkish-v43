"""Measure batched FP16/SDPA throughput on a long audio file."""
import argparse
import json
from pathlib import Path
from statistics import median
import subprocess
from time import perf_counter

import numpy as np
import torch

from transcribe import load_model

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("audio", type=Path)
parser.add_argument("--model-dir", required=True, type=Path)
parser.add_argument("--device", default="cuda:0")
parser.add_argument("--out", required=True, type=Path)
parser.add_argument("--repeats", type=int, default=3)
args = parser.parse_args()


def decode():
    return np.frombuffer(subprocess.check_output([
        "ffmpeg", "-v", "error", "-i", str(args.audio), "-f", "f32le", "-ar", "16000", "-ac", "1", "-"
    ]), dtype="<f4").copy()


source = decode()
seconds = len(source) / 16000
pipe = load_model(args.model_dir, args.device)
profiles = []
for batch in (8, 12):
    settings = {
        "chunk_length_s": 30, "stride_length_s": 4, "batch_size": batch,
        "generate_kwargs": {"language": "tr", "task": "transcribe", "num_beams": 1,
                            "condition_on_prev_tokens": False},
    }
    pipe(source[:max(1, len(source)//4)], **settings)
    torch.cuda.synchronize(args.device)
    torch.cuda.reset_peak_memory_stats(args.device)
    times = []
    for _ in range(args.repeats):
        start = perf_counter()
        output = pipe(decode(), **settings)
        torch.cuda.synchronize(args.device)
        times.append(perf_counter() - start)
    profiles.append({
        "batch": batch, "elapsed_s": times, "rtfx": seconds / median(times),
        "output_words": len(output["text"].split()),
        "peak_vram_mib": torch.cuda.max_memory_allocated(args.device) / 2**20,
    })
args.out.write_text(json.dumps({
    "gpu": torch.cuda.get_device_name(args.device), "seconds": seconds,
    "profiles": profiles, "scope": "warm; FFmpeg and pipeline included; no diarization or timestamps",
    "torch": torch.__version__, "cuda": torch.version.cuda,
}, indent=2) + "\n")
