import sys
import os
REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))  # リポジトリの ばしょ（この ファイルの 3つ うえ）
P = os.path.join(REPO, 'index.html')
HERE = os.path.dirname(os.path.abspath(__file__))
s = open(P, encoding='utf-8').read()
js = open(os.path.join(HERE, 'trace.js'), encoding='utf-8').read()

def rep(old, new):
    global s
    assert s.count(old) == 1, ('count', s.count(old), old[:60])
    s = s.replace(old, new)

if '/*TRACE*/' in s:
    a = s.index('/*TRACE*/'); b = s.index('/*TRACEEND*/') + len('/*TRACEEND*/\n')
    s = s[:a] + js + s[b:]
else:
    rep("const PRAISE=[", js + "const PRAISE=[")
    rep("speak:'はなす'}", "speak:'はなす',trace:'なぞる'}")
    rep("phrase:'タッチして、まねして いってね。',", "trace:'もじの かきかたを みたら、ゆびで なぞってね。さいごは じぶんで かいて みよう。',phrase:'タッチして、まねして いってね。',")
    rep("if(U.oto)o.push('oto');", "if(U.oto)o.push('oto');if(trNew(d))o.push('trace');")
    rep("uta:stUta,story:stStory}", "uta:stUta,story:stStory,trace:stTrace}")
    rep("sk:typeof v.sk==='string'?v.sk:''}", "sk:typeof v.sk==='string'?v.sk:'',trc:v.trc&&typeof v.trc==='object'?v.trc:{}}")
    rep('<div class="psec">おうちで 1かい', "${(tg=>tg?`<div class=\"psec\">きょう なぞった もじ</div><div class=\"pnote\">✏️ <b class=\"en\" style=\"font-size:22px\">${esc(tg)}</b>　${S.trc&&S.trc[tg]?`なぞれました（${S.trc[tg].n}かい）`:'まだ なぞって いません'}</div>`:'')(trNew(d)?trG(d)[0]:null)}<div class=\"psec\">おうちで 1かい")
    rep("'<button class=\"chip\" data-jhome=\"1\">👪 おうちの かたへ</button>':''}", "'<button class=\"chip\" data-jhome=\"1\">👪 おうちの かたへ</button>':''}${trList().length?'<button class=\"chip\" data-jtr=\"1\">✏️ もじ れんしゅう</button>':''}")
    rep("[data-jsay],[data-jhome]'", "[data-jsay],[data-jhome],[data-jtr]'")
    rep("if(b.dataset.jhome){", "if(b.dataset.jtr){openTrace();return}if(b.dataset.jhome){")
    css = (".trc{position:relative;min-height:240px;background:#fffef8;border-radius:18px;box-shadow:inset 0 0 0 2px #e6e0cf;touch-action:none;overflow:hidden;-webkit-user-select:none;user-select:none}"
           ".trc canvas{position:absolute;inset:0;display:block;touch-action:none}"
           ".trbox{width:min(1100px,96vw);height:94vh}.trbox .ph1{display:flex;align-items:center;gap:10px}"
           ".trhost{flex:1;min-height:0;display:flex;flex-direction:column}.trhost>.fitcol{flex:1;min-height:0}"
           ".trpick{display:flex;flex-wrap:wrap;gap:12px;justify-content:center;align-content:flex-start;flex:1;overflow:auto;padding:4px}"
           ".trpick button{min-width:110px;min-height:96px;border-radius:18px;background:#fff;border:3px solid #ffd54f;font:900 52px/1 'M PLUS Rounded 1c',system-ui,sans-serif;color:#1a2b4c;cursor:pointer}"
           ".trpick button small{display:block;font-size:14px;color:#2e7d32;margin-top:4px}\n")
    rep("</style>", css + "</style>")
open(P, 'w', encoding='utf-8', newline='').write(s)
print('ok', len(s))
