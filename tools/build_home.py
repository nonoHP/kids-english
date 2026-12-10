# おうちの かたへ（1にちごとの「おうちで 1かい つかって みよう」）を index.html の /*HOME*/ に 書き込む
#   python tools/build_home.py
# データは data/home_tips.json（{ひの ばんごう: [えいご, だれが(p/c/b), ばめん]}）。えいごは その ひの ph に ある ぶんと おなじ に する
import json, os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HTML = os.path.join(ROOT, 'index.html')
d = json.load(open(os.path.join(ROOT, 'data', 'home_tips.json'), encoding='utf-8'))
js = 'const HOME=' + json.dumps({int(k): v for k, v in d.items()}, ensure_ascii=False, separators=(',', ':')) + ';'
s = open(HTML, encoding='utf-8').read()
s2, n = re.subn(r'/\*HOME\*/.*?/\*HOMEEND\*/', lambda _: '/*HOME*/' + js + '/*HOMEEND*/', s, flags=re.S)
assert n == 1
open(HTML, 'w', encoding='utf-8', newline='\n').write(s2)
print('ひ', len(d))
