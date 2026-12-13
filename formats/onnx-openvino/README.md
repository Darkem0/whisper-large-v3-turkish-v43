# ONNX ve OpenVINO

ONNX dışa aktarımı aynı Transformers modelinden yapılır. Encoder ve decoder dosyalarının yanındaki ağırlık parçalarını birlikte tutun. Paket içi doğrulama için örnek sesin tam metin eşleşmesi kontrol edilir.

```bash
python -m pip install 'optimum-onnx[onnxruntime]' 'transformers==4.57.6'
bash formats/onnx-openvino/export-onnx.sh
python formats/onnx-openvino/validate.py onnx formats/onnx-openvino/onnx-fp32
```

OpenVINO için ayrı çalışma ortamında uyumlu Optimum Intel ve OpenVINO paketlerini kurun.

```bash
python -m pip install 'optimum-intel[openvino]'
bash formats/onnx-openvino/export-openvino.sh
python formats/onnx-openvino/validate.py openvino formats/onnx-openvino/openvino-fp16
```

ONNX Runtime CPU doğrulamasıyla tarayıcı WebGPU uyumluluğu ayrı ölçümlerdir. OpenVINO için de hedef Intel donanımı ayrı doğrulanır. [ONNX dışa aktarma](https://huggingface.co/docs/optimum-onnx/onnx/usage_guides/export_a_model) · [OpenVINO dışa aktarma](https://huggingface.co/docs/optimum-intel/openvino/export)
