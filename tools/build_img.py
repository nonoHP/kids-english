# img/ に ある 絵だけを index.html の /*IMG*/ に 書き込む
#   python tools/build_img.py
# 絵の 指示は data/img_prompts.json、key→ファイル名は data/img_keys.json
import json, os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HTML = os.path.join(ROOT, 'index.html')
keys = json.load(open(os.path.join(ROOT, 'data', 'img_keys.json'), encoding='utf-8'))
have = {f[:-5] for f in os.listdir(os.path.join(ROOT, 'img')) if f.endswith('.webp')}
m = {k: f for k, f in keys.items() if f in have}
js = 'const IMGK=' + json.dumps(m, ensure_ascii=False, separators=(',', ':')) + ';'
s = open(HTML, encoding='utf-8').read()
s2, n = re.subn(r'/\*IMG\*/.*?/\*IMGEND\*/', lambda _: '/*IMG*/' + js + '/*IMGEND*/', s, flags=re.S)
assert n == 1
open(HTML, 'w', encoding='utf-8', newline='\n').write(s2)
print('え', len(m), '/', len(keys))
