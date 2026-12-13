# Turkish ASR evaluation and submissions

V43 formatting is the 32-layer decoder checkpoint identified in [release.json](../release.json). The release uses [Apache-2.0](../LICENSE). The [format matrix](../FORMAT_STATUS.md) identifies tested CTranslate2 and GGML artifacts. [Hardware profiles](HARDWARE.md) reports the local RTX runs and their settings.

## Local evaluation

Turkish v7 results cover 846 μ-Bench clips from 50 conversations. V43 formatting scored 16.434% WER, 5.689% CER and 14.280 KDHO. The benchmark report links the matched MedSTT, V41 Turbo and original OpenAI Turbo results. [Benchmarks and protocols](BENCHMARK.md)

## Submission routes

Pin the exact Hugging Face revision and submit it using the evaluator's published track and scoring protocol. Link an official result once the organizer records it.

- [YSdede Turkish ASR Leaderboard](https://huggingface.co/spaces/ysdede/turkish_asr_leaderboard)
- [Turkish ASR Leaderboard](https://huggingface.co/spaces/yagmurtuncer/turkish-asr-leaderboard)
- [Sierra μ-Bench](https://github.com/sierra-research/mu-bench)

[Submission and PR text](../marketing/LEADERBOARD-PR.md)
