#!/usr/bin/env bash
set -euo pipefail

# Generate a local WhisperKit/Core ML bundle from the local HF checkpoint.
# Usage: convert-whisperkit.sh /path/to/candidate-model /path/to/output
if [[ "$(uname -s)" != "Darwin" ]]; then
  echo "ERROR: WhisperKit/Core ML model generation requires macOS with Xcode tools." >&2
  exit 2
fi
if [[ $# -ne 2 ]]; then
  echo "Usage: $0 CHECKPOINT_DIR OUTPUT_DIR" >&2
  exit 2
fi
src="$(cd "$1" && pwd)"
out="$2"
[[ -f "$src/config.json" && -f "$src/model.safetensors" ]] || { echo "Expected HF config.json and model.safetensors in $src" >&2; exit 2; }
[[ ! -e "$out" ]] || { echo "Output path already exists; choose a new path." >&2; exit 2; }
python - "$src/config.json" <<'PY'
import json, sys
c=json.load(open(sys.argv[1]))
assert c.get('model_type') == 'whisper' and c.get('decoder_layers') == 32
print('Validated Whisper Large-v3-shaped config with 32 decoder layers')
PY
command -v whisperkit-generate-model >/dev/null || { echo "Install whisperkittools and Xcode as described in README.md" >&2; exit 2; }
# Clear publishing env vars so the tool cannot use its documented HF publish mode.
unset MODEL_REPO_ID || true
whisperkit-generate-model --model-version "$src" --output-dir "$out"
