# アプリに でてくる えいたんごの はつおんきごうを つくる → data/phon.json（はつおんの コツに つかう）
#   python tools/make_phon.py   （kokoro-onnx が いる。KOKORO_DIR に モデル。文の リストは tools/audlist.json）
import json, os, re, sys
from kokoro_onnx import Kokoro
T = os.path.dirname(os.path.abspath(__file__)); R = os.path.dirname(T); MD = os.environ.get('KOKORO_DIR', T)
k = Kokoro(os.path.join(MD, 'kokoro-v1.0.onnx'), os.path.join(MD, 'voices-v1.0.bin'))
L = json.load(open(os.path.join(T, 'audlist.json'), encoding='utf-8'))
ws = sorted({w for x in L for w in re.findall(r"[a-z]+(?:'[a-z]+)?", x['t'].lower())})
out = {}
for w in ws:
    try: out[w] = k.tokenizer.phonemize(w, 'en-us')
    except Exception: pass
json.dump(out, open(os.path.join(R, 'data', 'phon.json'), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
print('たんご', len(out))
