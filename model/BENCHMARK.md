# Local benchmark note

## μ-Bench TR v7 paired comparison

The candidate was evaluated against the MedSTT control using the same local test panel and scoring setup. The panel contains 846 clips in 50 conversations. Reported deltas are candidate minus control; lower scores are better.

| Metric | Candidate | MedSTT control | Difference | Paired 95% CI for difference |
|---|---:|---:|---:|---:|
| WER v7 | 16.434% | 15.639% | +0.795 pp | +0.161 to +1.467 pp |
| CER v7 | 5.689% | 5.343% | +0.346 pp | +0.051 to +0.650 pp |
| KDHO | 14.280 | 13.606 | +0.674 | +0.149 to +1.221 |

The confidence intervals are paired intervals from the local run artifacts. They support a worse candidate score on this panel under this evaluation; they do not establish performance on all Turkish speech domains.

## Scope and selected checkpoint

The exported candidate is derived from the V43 checkpoint with a formatting-oriented continuation. It has a 32-layer decoder, as confirmed by the exported model config. The selected candidate weights have SHA-256 `42249c44fe89c21611ef8b18c0649d9eff61e5b9b6ed2cfaabf4291125177395`.

Source artifacts from the local run:

- `v43-format/candidate-semantics.json` — μ-Bench WER v7, CER v7, KDHO, and paired intervals.
- `v43-format/v43-vs-medstt.json` — WER comparisons on development panels, global slices, and holdouts, plus formatting diagnostics.
- `v43-format/candidate-model/config.json` and `export_verification.json` — architecture and export identity.

These are internal filesystem paths, not public links. The raw audio, references, transcripts, and private evaluation assets are not included here.

## Additional local WER slices

The same paired run reports these unweighted-for-domain comparisons. They are not a replacement for the primary conversational panel and should be read by domain:

| Split | Clips | Candidate WER | MedSTT WER | Candidate minus control |
|---|---:|---:|---:|---:|
| Aggregate macro over local development panels | — | 16.876% | 16.997% | −0.122 pp |
| μ-Bench TR v7 | 846 | 16.434% | 15.639% | +0.795 pp |
| RTT P02 blind | 173 | 26.170% | 26.690% | −0.520 pp |
| RTT P05 shift-only | 177 | 27.819% | 27.819% | 0.000 pp |
| RUEG diplomatic development | 46 | 30.183% | 30.550% | −0.367 pp |
| TurkSpeak | 268 | 12.584% | 12.753% | −0.169 pp |
| FLEURS V38 blind | 102 | 5.371% | 5.482% | −0.111 pp |
| P4 natural wideband | 100 | 13.589% | 13.881% | −0.292 pp |
| P4 8 kHz phone | 100 | 16.590% | 16.965% | −0.375 pp |
| V22 final wideband | 221 | 13.258% | 13.452% | −0.194 pp |
| FLEURS-743 | 743 | 5.441% | 5.612% | −0.171 pp |
| FLEURS-641 | 641 | 5.435% | 5.615% | −0.180 pp |
| MediaSpeech TR | 252 | 7.484% | 6.456% | +1.028 pp |
| RTT P01 holdout | 160 | 30.503% | 29.911% | +0.592 pp |
| RTT P06 holdout | 296 | 35.829% | 36.521% | −0.691 pp |
| SpeechMassive holdout | 1,892 | 10.509% | 10.191% | +0.318 pp |

Some intervals for one-cluster slices are unavailable; the listed point estimates should not be interpreted as statistically conclusive. Dataset versioning and normalization details must be published with the evaluation code before external reproduction can be claimed.

## Metric caveats

- WER/CER depend on text normalization. The `v7` suffix identifies the internal scoring version; the complete normalization source and reproducible evaluation command have not yet been included in this release package.
- KDHO is an internal meaning-sensitive metric. Its name, formula, adjudication policy, and independent validation must be documented before comparing the number to external research or leaderboards.
- No score in this report is an official leaderboard submission or a score copied from a model card.
- Do not use the average of unlike datasets to imply a universal ranking.

## Matched original OpenAI Turbo baseline

| μ-Bench Turkish, 846 clips and 50 conversations | WER ↓ | CER ↓ | KDHO ↓ |
|---|---:|---:|---:|
| V43 formatting checkpoint | 16.434% | 5.689% | 14.280 |
| Original OpenAI Large-v3 Turbo | 28.618% | 13.589% | 25.691 |

Both use the release scoring and segmentation protocol with beam 5, length penalty 1.15, and batch 4. The WER difference is −12.184 percentage points, paired 95% CI −15.308 to −9.658. Original Turbo revision `41f01f3fe87f28c78e2fbf8b568835947dd65ed9`. [Paired baseline evidence](https://github.com/Darkem0/whisper-large-v3-turkish-v43/blob/main/evidence/v43-vs-raw-turbo.json)

The archive also measured raw OpenAI Large-v3 at 20.59% WER and 17.48 KDHO with short-audio length penalty 1.05. This is a historical reference with its own decode setting.

[Hardware profiles](https://github.com/Darkem0/whisper-large-v3-turkish-v43/blob/main/docs/HARDWARE.md) · [V43 probe results](https://github.com/Darkem0/whisper-large-v3-turkish-v43/blob/main/evidence/research-probes.json) · [CTranslate2 smoke transcript](https://github.com/Darkem0/whisper-large-v3-turkish-v43/blob/main/evidence/ct2-smoke.txt)

## V41 Turbo comparison

V41 scored 17.602% WER, 6.038% CER and 14.748 KDHO on the matched local 846-clip evaluation against the same MedSTT control. [Paired V41 evidence](https://github.com/Darkem0/whisper-large-v3-turkish-v43/blob/main/evidence/v41-vs-medstt.json)

## Turkish WER and CER with Balbal’s published normalizer

Rescored the frozen V43, MedSTT and V41 transcripts alongside Balbal-v2-Manas’s released transcripts. All models use exactly the same references within each test. FLEURS recordings are matched by their numeric file IDs. Values use `balbal-normalizer` at commit `9aa40b9` and Balbal's public transcript archive at `c5d5d0d`. Models retain their respective decoding settings. Scores are corpus percentages.

| Model | μ-Bench Turkish WER ↓ | CER ↓ | FLEURS Turkish WER ↓ | CER ↓ |
|---|---:|---:|---:|---:|
| Balbal-v2-Manas | 8.06 | 4.21 | 4.06 | 1.21 |
| Balbal-v2 | 9.05 | 4.86 | 5.22 | 1.52 |
| **V43 formatting checkpoint** | **10.99** | **4.91** | **4.15** | **1.46** |
| TurkMedSTT General | 10.44 | 4.76 | 4.27 | 1.54 |
| V41 Turbo | 11.11 | 5.02 | 4.44 | 1.44 |

μ-Bench uses 846 clips and FLEURS uses 743. The table reports transcript-based normalization. Sierra’s official evaluation uses its own language-model normalization and meaning-error judge.

[Aggregate results](https://github.com/Darkem0/whisper-large-v3-turkish-v43/blob/main/evidence/balbal-normalized.json) · [Balbal’s code](https://github.com/erayyap/balbal/blob/9aa40b935253d94f6f3e548daa03d5eba75d78dd/balbal/normalizer/metrics_v2.py) · [Archive and decoding notes](https://huggingface.co/datasets/erayyapagci/balbal-evals#scoring)
