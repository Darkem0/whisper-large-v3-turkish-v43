#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "$0")/../.."
out=${1:-formats/onnx-openvino/openvino-fp16}
test -f model/model.safetensors
[[ ! -e "$out" ]] || { echo "Output already exists: $out" >&2; exit 1; }
command -v optimum-cli >/dev/null
HF_HUB_OFFLINE=1 optimum-cli export openvino --model ./model \
    --task automatic-speech-recognition-with-past --weight-format fp16 "$out"
find "$out" -name '*.xml' -print
