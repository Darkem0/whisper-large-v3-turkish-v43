# Yerel API

CPU konteyneri canonical Safetensors klasörünü salt okunur bağlar ve portu localhost ile sınırlar. Dizinin tamamını build context olarak kullanmak ağırlıkları görüntüye kopyalamaz. Tek worker kullanır.

```bash
docker compose -f deploy/compose.yml up --build
curl -fsS http://127.0.0.1:8000/v1/audio/transcriptions \
  -F file=@demo/sample_tr.wav -F model=whisper-tr-large-v3-v43 -F language=tr
```

Kurulu PyTorch CUDA ortamında yerel sunucu:

```bash
python -m pip install -r deploy/requirements.txt
HF_HUB_OFFLINE=1 WHISPER_MODEL_DIR=./model PYTHONPATH=./scripts \
  python -m uvicorn --app-dir deploy server:app --host 127.0.0.1 --port 8000
```

`GET /health` süreç durumunu döndürür. Model ilk istekle belleğe alınır. `GET /v1/models` model kimliğini verir. Transkripsiyon uç noktası Türkçe `json` ve segmentli `verbose_json` yanıtlarını destekler. GPU konteyneri, dış erişim ve dağıtık çalışanlar bu paket içinde test edilmemiştir.
