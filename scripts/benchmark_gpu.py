"""Measure V43 CUDA speed and PyTorch peak VRAM on the bundled Turkish clip."""
import argparse
import json
from pathlib import Path
from statistics import median
import subprocess
from time import perf_counter

import numpy as np
import torch
import transformers

from transcribe import load_model

root = Path(__file__).resolve().parents[1]
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--device", choices=("cuda:0", "cuda:1"), default="cuda:0")
parser.add_argument("--out", required=True, type=Path)
args = parser.parse_args()
audio = np.frombuffer(subprocess.check_output([
    "ffmpeg", "-nostdin", "-v", "error", "-i", str(root / "demo/sample_tr.wav"),
    "-f", "f32le", "-ac", "1", "-ar", "16000", "-"
]), dtype="<f4").copy()
engine = load_model(root / "model", args.device)
profiles = []
for beams in (5, 1):
    for batch in (1, 4):
        def run():
            return engine([audio] * batch, batch_size=batch, return_timestamps=True,
                          generate_kwargs={"language": "tr", "task": "transcribe",
                                           "num_beams": beams, "length_penalty": 1.15})
        run()
        torch.cuda.synchronize(args.device)
        torch.cuda.reset_peak_memory_stats(args.device)
        timings = []
        for _ in range(5):
            start = perf_counter()
            result = run()
            torch.cuda.synchronize(args.device)
            timings.append(perf_counter() - start)
        profiles.append({
            "batch": batch, "beams": beams, "median_ms": round(median(timings) * 1000, 2),
            "rtfx": round(len(audio) / 16000 * batch / median(timings), 2),
            "peak_vram_mib": round(torch.cuda.max_memory_allocated(args.device) / 2**20, 1),
            "reference_exact": all(item["text"].strip() == (root / "demo/sample_tr.txt").read_text().strip()
                                   for item in result),
        })
args.out.write_text(json.dumps({
    "gpu": torch.cuda.get_device_name(args.device), "torch": torch.__version__,
    "transformers": transformers.__version__, "cuda": torch.version.cuda,
    "dtype": "float16", "audio_seconds": len(audio) / 16000,
    "weights_sha256": json.loads((root / "release.json").read_text())["weights_sha256"],
    "scope": "warm CUDA, 5 timed repetitions; repeated identical sample, excludes audio decoding and VAD",
    "profiles": profiles,
}, indent=2) + "\n")
