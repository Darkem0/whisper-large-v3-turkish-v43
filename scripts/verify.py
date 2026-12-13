"""Verify weight integrity, a licensed sample and silence on the local runtime."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import tempfile
import wave

from transcribe import ROOT, load_model, transcribe


def words(text):
    return re.findall(r"[^\W_]+", text.translate(str.maketrans('Iİ','ıi')).lower())


def verify_integrity(folder):
    listed = set()
    for line in (folder/'SHA256SUMS').read_text(encoding='utf-8').splitlines():
        digest, name = line.split(maxsplit=1)
        name = name.lstrip('*')
        if Path(name).name != name or name in listed:
            raise ValueError(f'Invalid checksum filename: {name}')
        with (folder/name).open('rb') as f:
            if hashlib.file_digest(f, 'sha256').hexdigest() != digest:
                raise ValueError(f'SHA-256 mismatch: {name}')
        listed.add(name)
    required = {'config.json','generation_config.json','model.safetensors','tokenizer.json','preprocessor_config.json'}
    if not required <= listed:
        raise ValueError('Required model files missing from checksums')
    return len(listed)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--device', choices=('auto','cpu','cuda:0'), default='auto')
    p.add_argument('--out', type=Path)
    args = p.parse_args()
    n = verify_integrity(ROOT/'model')
    asr = load_model(ROOT/'model',args.device)
    raw = transcribe(asr,ROOT/'demo/sample_tr.wav',timestamps=True)
    ref = (ROOT/'demo/sample_tr.txt').read_text(encoding='utf-8').strip()
    if words(raw['text']) != words(ref):
        raise ValueError(f'Sample transcript differs from reference: {raw["text"]!r}')
    with tempfile.TemporaryDirectory() as d:
        filename=Path(d)/'silence.wav'
        with wave.open(str(filename),'wb') as f:
            f.setparams((1,2,16000,0,'NONE','not compressed'))
            f.writeframes(b'\x00\x00' * 16000 * 5)
        silent = transcribe(asr,filename)['text']
    report={'checksummed_files':n,'reference':ref,'demo':raw,'silence_transcript':silent,'pass':not words(silent)}
    result = json.dumps(report,ensure_ascii=False,indent=2)+'\n'
    if args.out:
        args.out.write_text(result,encoding='utf-8')
    print(result,end='')
    if not report['pass']:
        raise SystemExit('Silence produced words')

if __name__=='__main__':
    main()
