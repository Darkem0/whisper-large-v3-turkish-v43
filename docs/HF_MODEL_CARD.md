---
language:
  - tr
license: apache-2.0
pipeline_tag: automatic-speech-recognition
library_name: transformers
base_model: turkmedstt/whisper-large-v3-turkish-general
tags:
  - whisper
  - whisper-large-v3
  - turkish
  - speech-to-text
  - turkish-asr
  - local-inference
  - dictation
  - subtitles
  - safetensors
---

![Whisper Large-v3 Turkish V43](../model/assets/whisper-large-v3-tr.png)

# Whisper Large-v3 Turkish · V43

[Emre Aslan · LinkedIn](https://www.linkedin.com/in/emre-aslan-626584223/) · [GitHub project](https://github.com/Darkem0/whisper-large-v3-turkish-v43)

V43 is a Turkish speech-to-text checkpoint for local dictation, subtitles, and batch transcription. This release combines V43 step 1800 with a 150-step formatting adaptation. It uses the standard Whisper Large-v3 architecture with 32 encoder layers, 32 decoder layers, 128 mel bins, and FP16 Safetensors weights.

**On FLEURS Turkish, V43 scored 20.5% lower WER than Balbal-v2**, with both models rescored using Balbal’s published normalizer on the same 743 clips.

## Highlights

- **16.434% WER / 5.689% CER** on 846 Turkish μ-Bench clips.
- **5.441% WER** on the 743-clip FLEURS Turkish test.
- **138.09× real time** on RTX 5070 Ti for the 540-second Transformers throughput workload.

## Quick start

Install FFmpeg and PyTorch for your platform, then run:

```bash
python -m pip install "transformers==4.57.6" "faster-whisper==1.2.1"
python quickstart.py sample_tr.wav --model-dir . --timestamps
```

Use the [integration recipes](https://github.com/Darkem0/whisper-large-v3-turkish-v43/tree/main/docs/integrations) to connect the local API, CTranslate2, or whisper.cpp to your app. [Sample attribution](../model/SAMPLE_ATTRIBUTION.md)

## Local Turkish evaluation

| Model | μ-Bench Turkish WER ↓ | CER ↓ | KDHO ↓ |
|---|---:|---:|---:|
| TurkMedSTT General | 15.639% | 5.343% | 13.606 |
| V43 formatting checkpoint | 16.434% | 5.689% | 14.280 |
| V41 Turbo | 17.602% | 6.038% | 14.748 |
| Original OpenAI Large-v3 Turbo | 28.618% | 13.589% | 25.691 |

![WER and CER on 846 Turkish μ-Bench clips](../model/assets/v43-accuracy.png)

The four checkpoints were scored on 846 clips from 50 conversations with the local Turkish v7 protocol. [Evaluation details, public splits and hardware results](../model/BENCHMARK.md)

Using the published Balbal normalizer on identical references, V43 scored **10.99% WER / 4.91% CER** on Turkish μ-Bench and **4.15% / 1.46%** on Turkish FLEURS. In the same comparison, Manas scored 8.06% / 4.21% and 4.06% / 1.21%, respectively. Balbal-v2 scored 9.05% / 4.86% and 5.22% / 1.52%. [Shared-normalizer results](../model/BENCHMARK.md#turkish-wer-and-cer-with-balbals-published-normalizer)

## Long-audio performance

![V43 and reference Whisper throughput across four devices](../model/assets/v43-throughput.png)

V43 processed a 540-second Turkish test input at **138.09× on RTX 5070 Ti** and **100.69× on RTX 4070 SUPER** with Transformers FP16, SDPA, 30-second chunks and batch 12. [Hardware results and settings](https://github.com/Darkem0/whisper-large-v3-turkish-v43/blob/main/docs/HARDWARE.md)

## Türkçe özet

V43, yerel Türkçe dikte ve altyazı için Whisper Large-v3 tabanlı bir modeldir. Bu sürüm yazım ince ayarını içerir. Türkçe μ-Bench geliştirme panelinde %16,434 WER, %5,689 CER ve 14,280 KDHO ölçüldü. [Kısa ses ve atıf](../model/SAMPLE_ATTRIBUTION.md)

[TurkMedSTT base](https://huggingface.co/turkmedstt/whisper-large-v3-turkish-general) · [OpenAI Whisper](https://huggingface.co/openai/whisper-large-v3) · [License and notices](../model/LICENSE)
