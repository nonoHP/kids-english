# jaud/ に ある mp3（にほんごの つくりおき）の いちらんを index.html の /*JAUD*/ に かきこむ
#   python tools/build_ja.py
# mp3 は Fish Audio で つくる：tools/gen_ja.py（もじの リストは tools/ja_list.py）
import json, os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
d = os.path.join(ROOT, 'jaud'); os.makedirs(d, exist_ok=True)
ks = sorted(f[:-4] for f in os.listdir(d) if re.fullmatch(r'[0-9a-f]{8}\.mp3', f))
p = os.path.join(ROOT, 'index.html')
s = open(p, encoding='utf-8').read()
s, n = re.subn(r'/\*JAUD\*/.*?/\*JAUDEND\*/', '/*JAUD*/' + json.dumps(ks, separators=(',', ':')) + '/*JAUDEND*/', s, flags=re.S)
assert n == 1
open(p, 'w', encoding='utf-8', newline='\n').write(s)
print('にほんごの こえ', len(ks))
