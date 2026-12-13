# LinkedIn · Turkish and English

**Whisper Large-v3 Türkçe V43** ile Türkçe konuşmayı kendi donanımınızda metne dökün. Balbal’ın yayımladığı normalizasyonla Türkçe μ-Bench’te **%10,99 WER / %4,91 CER**, FLEURS’te **%4,15 / %1,46** ölçtük. 9 dakikalık Türkçe ses, saf Transformers ile RTX 5070 Ti’da **138×**, RTX 4070 SUPER’da **101×** gerçek zaman hızında işlendi. Model kartında protokol, kısa ses örneği ve uygulama entegrasyonları var.

**Whisper Large-v3 Turkish V43** is a locally deployable Turkish speech-to-text checkpoint. With Balbal's published normalizer, it scored **10.99% WER / 4.91% CER** on Turkish μ-Bench and **4.15% / 1.46%** on Turkish FLEURS. In our nine-minute workload, throughput reached **138×** on RTX 5070 Ti and **101×** on RTX 4070 SUPER using Transformers.

[Model](https://huggingface.co/darkem0/whisper-large-v3-turkish-v43) · [GitHub](https://github.com/Darkem0/whisper-large-v3-turkish-v43) · [Emre Aslan](https://www.linkedin.com/in/emre-aslan-626584223/)

On the same 743 FLEURS Turkish clips, V43 had 20.5% lower WER than Balbal-v2 under Balbal’s published normalizer.
