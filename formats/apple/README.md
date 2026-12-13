## Yerel MLX ağırlıkları

Tam yerel paketteki `mlx-fp16/` altında V43 safetensors checkpoint’inden dönüştürülmüş 32 encoder / 32 decoder FP16 MLX ağırlıkları bulunur. Dönüşüm Linux MLX CPU ortamında yapıldı. Apple Metal cihaz testi bu bilgisayarda yapılamaz.

# Apple formats: MLX and WhisperKit / Core ML

These are conversion recipes for the local Hugging Face Transformers checkpoint at `v43-format/candidate-model` (Whisper, 32 encoder layers and 32 decoder layers). They are not a claim that an Apple conversion has already succeeded, and these files do not publish or upload model weights.

## Host status and compatibility

The FP16 MLX conversion was produced with the Linux CPU build of MLX. Core ML generation and Apple-device inference require the Apple toolchain. The MLX route uses the upstream MLX Whisper converter's HF-checkpoint loader. WhisperKit's upstream generator accepts either a Hugging Face model name or a local model directory; upload is an opt-in `--upload-results` flag, which the script does not pass.

The source configuration is Large-v3-shaped (`d_model=1280`, 128 mel bins, 32 encoder/decoder layers). V43 is a full fine-tuned Transformers checkpoint; this is not the V41 Turbo checkpoint.

## MLX conversion

On an Apple Silicon Mac, install the prerequisites in a Python 3.11 virtual environment:

```bash
brew install ffmpeg
git clone https://github.com/ml-explore/mlx-examples.git
python3 -m venv .venv-mlx
source .venv-mlx/bin/activate
python -m pip install --upgrade pip
python -m pip install mlx mlx-whisper openai-whisper torch safetensors huggingface_hub
```

Copy the complete `candidate-model` directory to the Mac, then run this script from this folder:

```bash
./convert-mlx.sh /path/to/candidate-model /path/to/v43-mlx "$PWD/mlx-examples"
```

The script checks for a usable MLX installation and the source layer counts, invokes the upstream converter in float16, and checks the resulting MLX config. It intentionally does not quantize; first establish a valid full-precision conversion. Upstream docs describe `-q` / `--quantize` as an optional follow-up, which should be treated as a separate quality/size experiment.

Smoke-test with an audio sample whose reference transcript you know:

```bash
python verify-mlx.py /path/to/v43-mlx /path/to/turkish-sample.wav
```

This only verifies loading and a transcript is produced; it does not establish WER parity. Save the transcript and compare it against the same reference/evaluation set used for the PyTorch V43 before claiming equivalence.

## WhisperKit / Core ML conversion

Install Xcode and its command line tools, then set up the upstream generator. Use the tool's installation instructions and pin the repository commit in your run notes:

```bash
xcode-select -p
git clone https://github.com/argmaxinc/whisperkittools.git
cd whisperkittools
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -e .
```

Copy `candidate-model` to the Mac, return to the Apple artifacts directory, and run:

```bash
./convert-whisperkit.sh /path/to/candidate-model /path/to/v43-whisperkit-output
```

The generator creates Core ML assets and runs its default model checks in the output tree. This route can be resource-intensive for a 32-layer Large-v3 model. The script does not include `--upload-results` and clears `MODEL_REPO_ID`, so it requests local conversion only. After generation, test the resulting model through WhisperKit on the target Apple hardware and compare transcripts and WER to the original V43; successful conversion alone does not prove equivalent transcription quality.

If Xcode reports that `coremlcompiler` is unavailable, install/select full Xcode as described in the WhisperKit FAQ; command line tools alone may not provide the needed compiler.

## References

- [MLX Whisper upstream README](https://github.com/ml-explore/mlx-examples/tree/main/whisper): installation, conversion, local model use, and quantization options.
- [MLX Whisper upstream converter](https://github.com/ml-explore/mlx-examples/blob/main/whisper/convert.py): reads local Transformers Whisper `config.json` and `model.safetensors`, remaps HF weights, and writes MLX weights/config.
- [WhisperKit Tools upstream README](https://github.com/argmaxinc/whisperkittools): generator setup, local/HF source options, Core ML output, upload opt-in, and Xcode FAQ.
- [WhisperKit Tools model generator](https://github.com/argmaxinc/whisperkittools/blob/main/scripts/generate_model.py): CLI accepts a Hugging Face name or local model directory; upload is enabled only with `--upload-results`.

## Verification record

- Confirmed source path exists and contains `model.safetensors` (about 2.9 GB), HF config, tokenizer and preprocessing files.
- Read the source config: model type `whisper`, 32 encoder layers, 32 decoder layers, 128 mel bins, width 1280.
- Transposed MLX-format tensors and the model config are packaged. No Metal device verification was performed.
- Both shell scripts passed `bash -n`, and `verify-mlx.py` passed `py_compile`. The WhisperKit route remains pending an Apple device.
