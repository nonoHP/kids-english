# aud/ に ある mp3 の いちらんを index.html の /*AUD*/ に かきこむ
#   python tools/build_aud.py
# mp3 は Kokoro（Apache 2.0）で つくる：tools/gen_aud.py（文の リストは tools/aud_list.py）
import json, os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ks = sorted(f[:-4] for f in os.listdir(os.path.join(ROOT, 'aud')) if re.fullmatch(r'[0-9a-f]{8}\.mp3', f))
p = os.path.join(ROOT, 'index.html')
s = open(p, encoding='utf-8').read()
s, n = re.subn(r'/\*AUD\*/.*?/\*AUDEND\*/', '/*AUD*/' + json.dumps(ks, separators=(',', ':')) + '/*AUDEND*/', s, flags=re.S)
assert n == 1
open(p, 'w', encoding='utf-8', newline='\n').write(s)
print('こえ', len(ks))
