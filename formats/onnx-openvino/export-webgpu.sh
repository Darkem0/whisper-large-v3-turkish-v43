#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "$0")/../.."
out="${1:-formats/webgpu-fp32}"
[[ ! -e "$out" ]] || { echo "Output exists: $out" >&2; exit 1; }
tmp="$(mktemp -d)"
trap 'rm -rf -- "$tmp"' EXIT
bash formats/onnx-openvino/export-onnx.sh "$tmp/export"
test -s "$tmp/export/decoder_model_merged.onnx"
mkdir -p "$out/onnx"
find "$tmp/export" -maxdepth 1 -type f -name '*.onnx*' -exec mv -t "$out/onnx" -- {} +
find "$tmp/export" -maxdepth 1 -type f -exec mv -t "$out" -- {} +
