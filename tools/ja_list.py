# アプリの にほんごの よみあげを あつめる → tools/jalist.json（リポジトリには いれない）
#   python tools/ja_list.py   （playwright と Edge が いる）
# こえは Fish Audio で つくる：tools/gen_ja.py。ならびは よく つかう じゅん（p=1 から）
#   p=1 あんない（GTXT）・ほめことば・きまった みじかい ことば
#   p=2 クリア・えき・カード・おしゃべりの ばめん
# キーは index.html の jaKey と おなじ（'ja|'+もじ の fnv）
import sys, json, os, re, tempfile, pathlib
sys.stdout.reconfigure(encoding='utf-8')
from playwright.sync_api import sync_playwright
T = os.path.dirname(os.path.abspath(__file__)); R = os.path.dirname(T)
s = open(os.path.join(R, 'index.html'), encoding='utf-8').read()

# 1. ソースの なかの きまった にほんご（{t:'…',l:'ja'}・guide('…')・ja||'…'・しゅっぱつ）
lit = []
for pat in [r"\{t:'([^'`$]+)',l:'ja'\}", r"guide\('([^']+)'\)", r"guide\(pass\?'([^']+)':'([^']+)'\)", r"ja\|\|'([^']+)'", r"'([^']*しゅっぱつ しんこう！)'"]:
    for m in re.finditer(pat, s):
        lit += [g for g in m.groups() if g]

col = r'''window.__JALIST=(LIT)=>{const out=new Map();const add=(t,p)=>{if(t==null)return;t=String(t).trim();if(!t||!/[ぁ-んァ-ン]/.test(t))return;if(!out.has(t)||out.get(t).p>p)out.set(t,{t,p,r:jaRead(t).replace(/([ぁ-んァ-ヶー、。！？])\s+(?=[ぁ-んァ-ヶー])/g,'$1')})};
 Object.values(GTXT).forEach(t=>add(t,1));PRAISE.forEach(t=>add(t,1));LIT.forEach(t=>add(t,1));
 for(let n=1;n<=DP.length;n++)add(`そうま、Day${n} クリア！`,2);
 JNM.forEach(n=>add('いまは '+n[0]+' だよ。',2));JPL.forEach(x=>{add(`つぎは ${x[0]}！`,2);add(x[0]+' に ついた！',2)});
 CPOOL.forEach(id=>{const c=cInfo(id);if(!c)return;add('サプライズ！ カードが とどいたよ！ '+c.ja,2);if(id.startsWith('p:'))add('あたらしい カード ゲット！ '+c.ja,2)});
 Object.values(CPL).forEach(x=>add(x+'と おはなし しよう。',2));PQ.forEach(p=>{const nm=SPK('p:'+p.no).n;add(`きゅうじょうで ${nm}と おはなし しよう。`,2)});
 return [...out.values()]};'''
s = s.replace('/* start */', col + '/* start */', 1)
tp = os.path.join(tempfile.gettempdir(), 't_ja.html')
open(tp, 'w', encoding='utf-8').write(s.replace('<head>', '<head><base href="' + pathlib.Path(R).as_uri() + '/">', 1))
with sync_playwright() as p:
    b = p.chromium.launch(channel='msedge'); pg = b.new_page(); errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.goto(pathlib.Path(tp).as_uri()); pg.wait_for_timeout(800)
    L = pg.evaluate('LIT=>__JALIST(LIT)', lit); b.close()
# みじかい ことばは ひらがなだけだと こえが ぶれる → つくる ときだけ かんじまじりで わたす（がめんの もじは そのまま）
YOMIF = {'こたえは': '答えは、', 'おしい！': '惜しい！', 'かった！': '勝った！', 'ごうかく！': '合格！', 'こんどは いっしょに うたおう！': '今度は一緒に歌おう！', 'まねして いってみよう。': '真似して言ってみよう。', 'では まねして いってみよう': 'では、真似して言ってみよう。', 'いっしょに れんしゅう しよう！': '一緒に練習しよう！', 'もういちど ちょうせん しよう！': 'もう一度挑戦しよう！', 'ごうかく！ よく がんばったね！': '合格！よく頑張ったね！', 'にがての ことばは また でるよ': '苦手な言葉は、また出るよ。'}
for x in L:
    if x['t'] in YOMIF: x['r'] = YOMIF[x['t']]
L.sort(key=lambda x: x['p'])
json.dump(L, open(os.path.join(T, 'jalist.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
from collections import Counter
c = Counter(x['p'] for x in L)
for k in sorted(c):
    xs = [x['t'] for x in L if x['p'] == k]
    print('p', k, len(xs), '本', sum(len(t) for t in xs), '字', sum(len(t.encode('utf-8')) for t in xs), 'バイト')
print('errors', errs)
