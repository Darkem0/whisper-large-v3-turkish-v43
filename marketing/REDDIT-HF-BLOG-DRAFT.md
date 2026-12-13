# Local Turkish transcription with Whisper Large-v3 V43

I fine-tuned Whisper Large-v3 for Turkish and packaged V43 for local dictation, subtitles and batch transcription. On Turkish μ-Bench, V43 recorded 10.99% WER and 4.91% CER when rescored with Balbal's published normalizer. On FLEURS Turkish, it recorded 4.15% WER and 1.46% CER under that normalizer. The benchmark report shows the results with reference models and links the scoring code.

The nine-minute Turkish workload ran at 138× real time on RTX 5070 Ti and 101× on RTX 4070 SUPER with FP16 Transformers. You can try local transcription through Transformers, faster-whisper, whisper.cpp or the OpenAI-compatible HTTP server.

[Model](https://huggingface.co/darkem0/whisper-large-v3-turkish-v43) · [Code and integrations](https://github.com/Darkem0/whisper-large-v3-turkish-v43)

On the same 743 FLEURS Turkish clips, V43 had 20.5% lower WER than Balbal-v2 under Balbal’s published normalizer.
