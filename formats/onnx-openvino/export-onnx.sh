#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "$0")/../.."
out=${1:-formats/onnx-openvino/onnx-fp32}
[[ ! -e "$out" ]] || { echo "Output already exists: $out" >&2; exit 1; }
test -f model/model.safetensors
command -v optimum-cli >/dev/null
HF_HUB_OFFLINE=1 optimum-cli export onnx --model ./model \
  --task automatic-speech-recognition-with-past --opset 18 --dtype fp32 --device cpu --batch_size 1 "$out"
test -s "$out/encoder_model.onnx"
test -s "$out/decoder_model_merged.onnx" || test -s "$out/decoder_with_past_model.onnx"
