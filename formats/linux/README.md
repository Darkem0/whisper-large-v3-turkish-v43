# Linux ve taşınabilir biçimler

- `ct2-fp16/` CTranslate2 FP16. faster-whisper ile yerel CPU veya CUDA ortamında yüklenebilir. Paketleme testi 16 kHz mono waveform ile yapıldı.
- `ggml/ggml-model.bin` whisper.cpp FP16 biçimi. Test edilen sürüm ve örnek çıktı kanıt dosyasında belirtilir.
- Her iki dönüşümün kaynağı V43 Large-v3 paketinin canonical ağırlığıdır. Her platformın sürüm ve hız ölçümü ayrıca yapılır.
