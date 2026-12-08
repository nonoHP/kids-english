# data/yomi.json（にほんごの よみかた じしょ）を index.html の /*YOMI*/ に かきこむ
#   python tools/build_yomi.py
import json, os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
d = {k: v for k, v in json.load(open(os.path.join(ROOT, 'data', 'yomi.json'), encoding='utf-8')).items() if not k.startswith('_')}
pairs = sorted(d.items(), key=lambda x: -len(x[0]))
p = os.path.join(ROOT, 'index.html')
s = open(p, encoding='utf-8').read()
s, n = re.subn(r'/\*YOMI\*/.*?/\*YOMIEND\*/', lambda m: '/*YOMI*/' + json.dumps(pairs, ensure_ascii=False, separators=(',', ':')) + '/*YOMIEND*/', s, flags=re.S)
assert n == 1
open(p, 'w', encoding='utf-8', newline='\n').write(s)
print('よみかた', len(pairs))
