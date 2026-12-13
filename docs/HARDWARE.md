# Measured inference profiles

![V43 and reference Whisper throughput across four devices](assets/v43-throughput.png)

| Hardware | Checkpoint and workload | Best observed throughput | Warm single-request median | Peak PyTorch allocation, throughput mode |
|---|---|---:|---:|---:|
| RTX 4070 SUPER | V43, FP16, batch 4, beam 1 | 55.56× | 259 ms | 3,942 MiB |
| RTX 5070 Ti | V43, FP16, batch 4, beam 1 | 65.54× | 242 ms | 3,966 MiB |

RTX runs used five timed repetitions of the same 6.3-second sample after warm-up, Transformers 4.57.6, CUDA 13.0 and FP16 SDPA. Single-request medians use batch 1, beam 1. Batches repeat that sample. GPU timings exclude FFmpeg and VAD. PyTorch allocation excludes driver and unrelated process allocations. These short throughput runs verify the sample transcript. The corpus accuracy table uses beam 5.

| V43 batch 4, beam 5 | Throughput | Peak PyTorch allocation |
|---|---:|---:|
| RTX 4070 SUPER | 17.16× | 7,948 MiB |
| RTX 5070 Ti | 22.58× | 7,972 MiB |

For a matching V43 CUDA microbenchmark, run `python scripts/benchmark_gpu.py --device cuda:0 --out result.json` with a visible CUDA device and V43 weights. 

[4070 SUPER raw timings](../evidence/rtx-4070-super.json) · [5070 Ti raw timings](../evidence/rtx-5070-ti.json)

## Nine-minute Turkish throughput

A 540-second input concatenated from 81 distinct Turkish FLEURS clips. The optimized profile uses standard Transformers FP16 and PyTorch SDPA, 30-second chunks, a 4-second stride, beam 1, batch 12, no cross-chunk conditioning and no timestamps. Timings include FFmpeg decode and transcription after warm-up. This measures throughput on the supplied input.

| Hardware | Model | Time | RTFx | Peak PyTorch allocation | Output words |
|---|---|---:|---:|---:|---:|
| RTX 4070 SUPER | V43 formatting checkpoint | 5.36 s | **100.69×** | 6,098 MiB | 755 |
| RTX 5070 Ti | V43 formatting checkpoint | 3.91 s | **138.09×** | 6,120 MiB | 755 |
| RTX 5070 Ti | Original OpenAI Large-v3 Turbo | 1.76 s | 306.93× | 2,121 MiB | 362 |

The 4070 SUPER result is the median of three runs. The 5070 Ti results are single warmed samples. [4070 SUPER runs](../evidence/long-fast-4070-v43.json)

The two models generated different amounts of text on this recording. Batch 8 gave V43 115.83× with 5,110 MiB allocated. The paired run does not establish equal recognition quality for the fast settings. [V43 raw timings](../evidence/long-fast-v43.json) · [Turbo raw timings](../evidence/long-fast-turbo.json)

## DGX Spark Turbo reference

| Hardware | Model | Workload | RTFx |
|---|---|---|---:|
| DGX Spark / NVIDIA GB10 | Whisper Large-v3 Turbo | Earlier ASR pipeline, project-supplied aggregate | 56.06× |

The exact runtime and decoding parameters for this older run are unavailable. The figure refers to the separate Turbo workload shown above.

## Published reference results

| Source and hardware | Model and runtime | Reported throughput | Audio and settings |
|---|---|---:|---|
| Open ASR Leaderboard, A100 80 GB | OpenAI Large-v3 Turbo | 200× | English short-form aggregate, throughput-tuned batches. [Interspeech Table 3](https://www.isca-archive.org/interspeech_2026/srivastav26_interspeech.pdf) |
| Independent RTX 5090 benchmark | OpenAI Large-v3 Turbo, Transformers SDPA | 256× | 20 minutes of English LibriSpeech test-clean, 30-second chunks, batch 16. [Benchmark and logs](https://github.com/Jhonfel/whisper-inference-bench#numbers) |
| Same independent RTX 5090 benchmark | OpenAI Large-v3, Transformers SDPA | 45× | Same 20-minute English workload, batch 16. [Benchmark and logs](https://github.com/Jhonfel/whisper-inference-bench#numbers) |
| SYSTRAN, RTX 3070 Ti | OpenAI Whisper Large-v2, faster-whisper FP16 | about 46× | 13 minutes in 17 seconds, beam 5, batch 8. [SYSTRAN benchmark](https://github.com/SYSTRAN/faster-whisper#benchmark) |

For the fast profile, use `python scripts/benchmark_fast.py recording.wav --model-dir model --out result.json`.

Each result belongs to its model, workload, decoder settings, and hardware. A pooled average would mix distinct test protocols.

## Matched OpenAI Large-v3 speed reference

The original OpenAI Large-v3 checkpoint ran at **140.45×** on RTX 5070 Ti with the same 540-second file, beam 1, FP16/SDPA and batch 12. This is the median of three warm runs. It produced 536 output words, compared with 755 for the V43 run on the same input. [Baseline timings](../evidence/long-fast-original-large-v3-5070.json)
