# Uygulama entegrasyonları

Yerel HTTP entegrasyonlarının varsayılanı `http://127.0.0.1:8000/v1`, model kimliği `whisper-tr-large-v3-v43`, dil `tr`. Önce [servisi başlatın](../../deploy/README.md). Docker içinde aynı ağa bağlı istemci `http://whisper-tr:8000/v1` kullanır. İşletim sistemi ve uygulama sürümüne özgü test durumları [format tablosunda](../../FORMAT_STATUS.md).

| Uygulama | Kurulum |
|---|---|
| OpenCode | `pip install -r docs/integrations/requirements-mcp.txt`. [Örnek JSON](opencode-voice.json) içindeki Python, script ve ses dizinini düzenleyip OpenCode yapılandırmasına ekleyin. `transcribe_turkish` aracına ses dosyasının dizine göre yolunu verin. |
| Claude / Cursor MCP | Aynı bağımlılıklarla [stdio örneğini](claude-cursor-mcp.json) ve [MCP sunucusunu](mcp-stt-server.py) kullanın. |
| OpenWhispr | [Yerel API ve sürüm seçeneği](openwhispr-setup.md) |
| Handy | [GGML içe aktarma](handy-setup.md) |
| Pipecat | `pip install 'pipecat-ai[openai]'`. [STT hizmetini](pipecat-whisper-tr.py) ses pipeline’ına ekleyin. |
| LiveKit Agents | `pip install 'livekit-agents[openai,silero]'`. [STT hizmetini](livekit-agent-tr.py) `AgentSession(stt=…)` ile ve gerektiğinde VAD ile kullanın. |
| WhisperX | `pip install whisperx`. [V41 CT2 örneği](whisperx-diarize.py) için `python docs/integrations/whisperx-diarize.py demo/sample_tr.wav`. İsteğe bağlı `--align` ve `--diarize` ayrı model indirir. |
| OBS LocalVocal | [GGML altyazı rehberi](obs-localvocal.md) |
| Open WebUI | [Ortam dosyasını](open-webui-env.txt) aynı Docker ağına bağlı Open WebUI hizmetine ekleyin. Yerel kurulumda URL’yi localhost yapın. Önceden kaydedilmiş ayarlar varsa Yönetim → Audio üzerinden değiştirin. |
| Home Assistant | `docker compose -f docs/integrations/home-assistant-wyoming.yml up -d`. Home Assistant başka makinedeyse `WYOMING_BIND_IP` için erişilebilir yerel ağ IP’si seçin. Ayarlar → Cihazlar ve Hizmetler → Wyoming Protocol altında sunucu ve port `10300`. Assist akışında Türkçe STT’yi seçin. |
| WebGPU | [Transformers.js demosu](webgpu-transformers-js.html). Önce `bash formats/onnx-openvino/export-webgpu.sh` ile birleştirilmiş tarayıcı ONNX paketini üretin. Kökten `python -m http.server 8090 --bind 127.0.0.1` ve `http://127.0.0.1:8090/docs/integrations/webgpu-transformers-js.html`. |
| .NET / C# | `dotnet new console -o SttClient`, [Program.cs](Program.cs) ile projedeki dosyayı değiştirin, `dotnet run --project SttClient -- demo/sample_tr.wav`. |
| Node.js | `node docs/integrations/nodejs-openai-sdk.mjs demo/sample_tr.wav` |

Pipecat ve LiveKit, konuşma sıralarını dosya tabanlı HTTP transkripsiyonuyla işler. Uygulama örnekleri cihazdaki GGML, CT2 veya yerel HTTP biçimine göre çalışır.

[OpenCode MCP](https://opencode.ai/docs/mcp-servers/) · [Wyoming faster-whisper](https://github.com/OHF-Voice/wyoming-faster-whisper) · [Open WebUI ses ayarları](https://docs.openwebui.com/features/chat-conversations/audio/speech-to-text/env-variables/) · [Transformers.js WebGPU](https://huggingface.co/docs/transformers.js/guides/webgpu)
