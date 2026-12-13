"""Run V41 via WhisperX with optional Turkish alignment and diarization."""
import argparse
import json
import os
from pathlib import Path

import whisperx


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("audio", type=Path)
    parser.add_argument("--device", choices=("cpu", "cuda"), default="cpu")
    parser.add_argument("--align", action="store_true")
    parser.add_argument("--diarize", action="store_true")
    args = parser.parse_args()
    token = os.environ.get("HF_TOKEN")
    if args.diarize and not token:
        parser.error("--diarize requires HF_TOKEN with access to the upstream diarization model")
    model_path = Path(__file__).resolve().parents[2] / "formats/linux/ct2-fp16"
    engine = whisperx.load_model(
        str(model_path), args.device, language="tr",
        compute_type="float16" if args.device == "cuda" else "float32",
    )
    audio = whisperx.load_audio(str(args.audio))
    result = engine.transcribe(audio, batch_size=1, language="tr")
    if args.align:
        aligner, metadata = whisperx.load_align_model(language_code="tr", device=args.device)
        result = whisperx.align(result["segments"], aligner, metadata, audio, args.device)
    if args.diarize:
        from whisperx.diarize import DiarizationPipeline
        diarizer = DiarizationPipeline(token=token, device=args.device)
        result = whisperx.assign_word_speakers(diarizer(audio), result)
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
