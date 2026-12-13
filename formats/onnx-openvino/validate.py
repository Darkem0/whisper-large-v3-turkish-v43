"""Smoke-test one converted model against the packaged licensed Turkish clip."""
import argparse
import json
from pathlib import Path
import re

from transformers import AutoProcessor, pipeline

p=argparse.ArgumentParser()
p.add_argument('backend', choices=('onnx','openvino'))
p.add_argument('path',type=Path)
p.add_argument('--out',type=Path)
a=p.parse_args()
root=Path(__file__).resolve().parents[2]
proc=AutoProcessor.from_pretrained(a.path,local_files_only=True)
if a.backend=='onnx':
    from optimum.onnxruntime import ORTModelForSpeechSeq2Seq
    model=ORTModelForSpeechSeq2Seq.from_pretrained(a.path,provider='CPUExecutionProvider',local_files_only=True)
else:
    from optimum.intel import OVModelForSpeechSeq2Seq
    model=OVModelForSpeechSeq2Seq.from_pretrained(a.path,device='CPU',local_files_only=True)
engine=pipeline('automatic-speech-recognition',model=model,tokenizer=proc.tokenizer,feature_extractor=proc.feature_extractor)
hyp=engine(str(root/'demo/sample_tr.wav'),generate_kwargs={'language':'tr','task':'transcribe','num_beams':5})['text'].strip()
ref=(root/'demo/sample_tr.txt').read_text().strip()
def norm(text):
    return re.findall(r'[^\W_]+',text.translate(str.maketrans('Iİ','ıi')).lower())
result={'backend':a.backend,'reference':ref,'text':hyp,'normalized_exact':norm(ref)==norm(hyp)}
raw=json.dumps(result,ensure_ascii=False,indent=2)+'\n'
if a.out:
    a.out.write_text(raw)
print(raw,end='')
if not result['normalized_exact']:
    raise SystemExit('Converted output differs from the reference')
