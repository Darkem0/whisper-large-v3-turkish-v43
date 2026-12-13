<div align="center">
  <img src="docs/assets/whisper-large-v3-tr.png" width="920" alt="Whisper Large-v3 Turkish · V43">
  <h1>Whisper Large-v3 Turkish · V43</h1>
  <p>Local Turkish speech-to-text for dictation, subtitles, and batch transcription.</p>
  <p><a href="https://huggingface.co/darkem0/whisper-large-v3-turkish-v43">Hugging Face</a> · <a href="docs/BENCHMARK.md">Evaluation</a> · <a href="docs/HARDWARE.md">Hardware</a> · <a href="docs/integrations/README.md">Integrations</a> · <a href="https://www.linkedin.com/in/emre-aslan-626584223/">Emre Aslan</a></p>
</div>

**On FLEURS Turkish, V43 scored 20.5% lower WER than Balbal-v2**, with both models rescored using Balbal’s published normalizer on the same 743 clips.

## Highlights

| Turkish μ-Bench WER | Turkish μ-Bench CER | FLEURS Turkish WER |
|---:|---:|---:|
| **16.434%** | **5.689%** | **5.441%** |

V43 uses the 32-encoder, 32-decoder Whisper Large-v3 architecture and adds a 150-step formatting adaptation to the V43 checkpoint. The release uses FP16 Safetensors. The full local format package includes CTranslate2, GGML and MLX.

## Quick start

The review ZIP contains documentation, code, the demo and aggregate evidence. The full local folder contains the weights. Run the download command after the Hub release, or skip that line when using the full local folder. Install FFmpeg and PyTorch for your platform before running the demo.

```bash
python -m pip install "transformers==4.57.6" "faster-whisper==1.2.1" huggingface_hub
hf download darkem0/whisper-large-v3-turkish-v43 --local-dir model
python scripts/transcribe.py demo/sample_tr.wav --model-dir model --timestamps
```

[Sample audio](demo/sample_tr.wav) · [Sample transcript](demo/sample_tr.txt) · [Audio attribution](demo/ATTRIBUTION.md)

## Results

| Model | μ-Bench Turkish WER ↓ | CER ↓ | KDHO ↓ |
|---|---:|---:|---:|
| TurkMedSTT General | 15.639% | 5.343% | 13.606 |
| **V43 formatting checkpoint** | **16.434%** | **5.689%** | **14.280** |
| V41 Turbo | 17.602% | 6.038% | 14.748 |
| Original OpenAI Large-v3 Turbo | 28.618% | 13.589% | 25.691 |

Local evaluation of 846 clips across 50 conversations with Turkish v7 scoring. On the same local evaluation, V43 recorded 5.441% WER on FLEURS Turkish, 12.584% on TurkSpeak and 16.590% on the P4 8 kHz phone slice. [Evaluation protocol, paired controls and other splits](docs/BENCHMARK.md)

With Balbal’s published normalizer and shared references, V43 scored **10.99% WER / 4.91% CER** on Turkish μ-Bench and **4.15% / 1.46%** on Turkish FLEURS. [Shared-normalizer comparison](docs/BENCHMARK.md#turkish-wer-and-cer-with-balbals-published-normalizer)

## Serving and long audio

![V43 and reference Whisper throughput across four devices](docs/assets/v43-throughput.png)

The local OpenAI-compatible API accepts multipart uploads at `/v1/audio/transcriptions`. Use model ID `whisper-tr-large-v3-v43` and language `tr`. [API setup](deploy/README.md) · [A/B Space setup](hf-space/README.md) · [Format verification](FORMAT_STATUS.md)

The 540-second Turkish throughput input ran at **138.09× on RTX 5070 Ti** and **100.69× on RTX 4070 SUPER** using Transformers FP16, SDPA and batch 12. [Settings, timing scope and VRAM](docs/HARDWARE.md)

## Türkçe özet

V43, Türkçe dikte, altyazı ve yerel toplu transkripsiyon için Whisper Large-v3 üzerine geliştirilmiş yazım ince ayarlı modeldir. Türkçe μ-Bench geliştirme panelinde %16,434 WER ve %5,689 CER, FLEURS Türkçe testinde %5,441 WER ölçüldü.

## Credits and license

Maintained by **Emre Aslan**. The V43 checkpoint is distributed under Apache-2.0. [LinkedIn](https://www.linkedin.com/in/emre-aslan-626584223/) · [License](LICENSE) · [Upstream notices](NOTICE) · [Release identity](release.json)
