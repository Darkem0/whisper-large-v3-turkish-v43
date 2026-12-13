# Paket ve format kontrolü

Ağırlık ve dönüşüm dosyaları tam yerel klasörde bulunur. İnceleme ZIP’i kodu, belgeleri, örnek sesi ve doğrulama özetlerini içerir.

| Biçim / bileşen | Durum | Doğrulama |
|---|---|---|
| Transformers Safetensors FP16 | Ağırlık ve işlemci dosyaları hazır | RTX 5070 Ti’da lisanslı Türkçe örnek referansla eşleşti |
| HTTP transkripsiyon API | Yerel kaynak kodu ve Compose hazır | FastAPI TestClient ve gerçek modelle HTTP 200 ve birebir demo metni |
| CTranslate2 FP16 | Dönüştürülmüş `model.bin` hazır | faster-whisper CPU ve örnek ses |
| whisper.cpp GGML FP16 | Dönüştürülmüş `ggml-model.bin` hazır | whisper.cpp CLI, CPU, demo referansla birebir |
| MLX FP16 | Dönüştürülmüş `weights.safetensors` hazır | Linux CPU ile 32/32 config ve dosya doğrulandı. Çalıştırma testi ayrı |
| Core ML / WhisperKit | Apple Silicon dönüşüm komutları hazır | Gerçek Apple cihazında export ve smoke test gerekli |
| ONNX / OpenVINO | Dönüşüm ve doğrulama komutları var | ONNX bu makinede yeniden başlatılmadı. Yarım dosyalar pakette yok. OpenVINO çıktısı oluşturulmadı |
| Docker Compose | Dosya ve yapılandırma hazır | Compose yapılandırması geçerli. Docker daemon erişimi olmadığı için konteyner başlatılmadı |
| Hugging Face Space | V43 ile orijinal Turbo A/B, isteğe bağlı V41 | Hub revision girildiğinde açılır. |

Format smoke testleri tek bir lisanslı örnekte uyumu ölçer. Format bazında WER/CER, Apple GPU ve cihazlar arası performans için ayrı ölçüm gerekir. [Model paketi](README.md) · [Ağırlık hash’leri](evidence/WEIGHTS-SHA256SUMS)
