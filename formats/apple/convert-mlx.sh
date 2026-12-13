#!/usr/bin/env bash
set -euo pipefail

# Convert the HF Transformers checkpoint with upstream mlx-examples/whisper.
# Usage: convert-mlx.sh /path/to/candidate-model /path/to/output [mlx-examples-checkout]
if ! python -c 'import mlx.core' >/dev/null 2>&1; then
  echo "Install MLX for this host (mlx on Apple Silicon, mlx[cpu] on supported Linux)." >&2
  exit 2
fi
if [[ $# -lt 2 || $# -gt 3 ]]; then
  echo "Usage: $0 CHECKPOINT_DIR OUTPUT_DIR [MLX_EXAMPLES_CHECKOUT]" >&2
  exit 2
fi
src="$(cd "$1" && pwd)"
out="$2"
repo="${3:-$PWD/mlx-examples}"
[[ -f "$src/config.json" && -f "$src/model.safetensors" ]] || { echo "Expected HF config.json and model.safetensors in $src" >&2; exit 2; }
[[ -f "$repo/whisper/convert.py" ]] || { echo "Clone https://github.com/ml-explore/mlx-examples and pass its directory as arg 3" >&2; exit 2; }
[[ ! -e "$out" ]] || { echo "Output path already exists; choose a new path (conversion overwrites files)." >&2; exit 2; }

# Do not set --upload-name: this is a local conversion only.
python - "$src/config.json" <<'PY'
import json, sys
c=json.load(open(sys.argv[1]))
assert c.get('model_type') == 'whisper', c.get('model_type')
assert c.get('decoder_layers') == 32, c.get('decoder_layers')
assert c.get('encoder_layers') == 32, c.get('encoder_layers')
print('Validated Whisper config: 32 encoder layers, 32 decoder layers')
PY
python "$repo/whisper/convert.py" --torch-name-or-path "$src" --mlx-path "$out" --dtype float16
if [[ -f "$out/model.safetensors" && ! -e "$out/weights.safetensors" ]]; then
  mv "$out/model.safetensors" "$out/weights.safetensors"
fi
test -s "$out/weights.safetensors" || test -s "$out/weights.npz"
python - "$out/config.json" <<'PY'
import json, sys
c=json.load(open(sys.argv[1]))
assert c.get('n_text_layer') == 32 and c.get('n_audio_layer') == 32, c
assert c.get('model_type') == 'whisper', c
print('Converted MLX config verified:', c['n_audio_layer'], 'encoder /', c['n_text_layer'], 'decoder layers')
PY
