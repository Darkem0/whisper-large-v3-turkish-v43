#!/usr/bin/env python3
"""Smoke-test an MLX Whisper export with a known Turkish audio file."""
import argparse
import json
from pathlib import Path
import mlx_whisper

p = argparse.ArgumentParser()
p.add_argument("model_dir", type=Path)
p.add_argument("audio", type=Path)
a = p.parse_args()
config = json.loads((a.model_dir / "config.json").read_text())
assert config.get("model_type") == "whisper"
assert config.get("n_text_layer") == 32 and config.get("n_audio_layer") == 32
result = mlx_whisper.transcribe(str(a.audio), path_or_hf_repo=str(a.model_dir), language="Turkish", task="transcribe")
text = result.get("text", "").strip()
if not text:
    raise SystemExit("No transcript produced")
print(text)
