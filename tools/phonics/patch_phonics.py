import sys
import os
REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))  # リポジトリの ばしょ（この ファイルの 3つ うえ）

sys.stdout.reconfigure(encoding='utf-8')
P = os.path.join(REPO, 'index.html')
s = open(P, encoding='utf-8').read()

def rep(old, new):
    global s
    assert s.count(old) == 1, ('count', s.count(old), old[:70])
    s = s.replace(old, new)

BLOCK = r"""/*PH2*/
/* S2 にも「おとと もじ」：つづく しいん（st・bl…）・マジック e（a_e…）・まるごと おぼえる ことば（tw1〜。かたちで よむ）（2026-12-11） */
Object.entries({star:'⭐',stop:'🛑',stone:'🪨',spoon:'🥄',spider:'🕷️',sponge:'🧽',snake:'🐍',snow:'❄️',snail:'🐌',slide:'🛝',sled:'🛷',sleep:'😴',flag:'🚩',flower:'🌸',fly:'🪰',blue:'🔵',black:'⚫',block:'🧱',bread:'🍞',brush:'🪥',bridge:'🌉',frog:'🐸',fruit:'🍉',friend:'🧑‍🤝‍🧑',train:'🚆',tree:'🌳',truck:'🚚',drum:'🥁',dragon:'🐉',grapes:'🍇',green:'🟢',clock:'⏰',cloud:'☁️',clap:'👏',plane:'✈️',plate:'🍽️',plant:'🪴',crab:'🦀',crown:'👑',crayon:'🖍️',hand:'✋',sand:'🏖️',wind:'🌬️',jump:'🤸',lamp:'💡',camp:'🏕️',cake:'🎂',game:'🎮',wave:'🌊',bike:'🚲',kite:'🪁',five:'5️⃣',home:'🏠',nose:'👃',rope:'🪢',cube:'🧊',tube:'🧪',flute:'🪈'}).forEach(([k,v])=>{if(!OWE[k])OWE[k]=v});
[[0,[['st','star','stop','stone'],['sp','spoon','spider','sponge']]],[1,[['tw1','I','the','is','you'],['sn','snake','snow','snail']]],[2,[['sl','slide','sled','sleep'],['fl','flag','flower','fly']]],[3,[['bl','blue','black','block'],['br','bread','brush','bridge']]],
 [4,[['tw2','he','she','we','me'],['fr','frog','fruit','friend']]],[5,[['tr','train','tree','truck'],['dr','drum','dress','dragon'],['gr','grapes','green','grass']]],[6,[['cl','clock','cloud','clap'],['pl','plane','plate','plant']]],
 [7,[['tw3','was','are','to','do'],['cr','crab','crown','crayon']]],[8,[['nd','hand','sand','wind']]],[9,[['mp','jump','lamp','camp'],['tw4','my','go','no','so']]],[10,[['a_e','cake','game','wave']]],[11,[['i_e','bike','kite','five']]],
 [12,[['o_e','home','nose','rope']]],[13,[['u_e','cube','tube','flute']]],[14,[['tw5','said','they','come','some']]],[15,[['tw6','one','two','who','what']]]].forEach(([u,L])=>{if(LES[u]&&!LES[u].oto)LES[u].oto={k:'let',L}});
const TWJ={I:'わたし',the:'その',is:'〜です',you:'あなた',he:'かれ',she:'かのじょ',we:'わたしたち',me:'わたしを',was:'〜でした',are:'〜です',to:'〜へ',do:'する',my:'わたしの',go:'いく',no:'いいえ',so:'だから',said:'いった',they:'かれら',come:'くる',some:'いくつか',one:'1',two:'2',who:'だれ',what:'なに'};
/*PH2END*/
"""
if '/*PH2*/' in s:
    a = s.index('/*PH2*/'); b = s.index('/*PH2END*/') + len('/*PH2END*/\n')
    s = s[:a] + BLOCK + s[b:]
else:
    rep("const ORD=(()=>", BLOCK + "const ORD=(()=>")
    # もじの ふくむ・はじまる・ひかる（a_e は あいだに 1もじ）
    rep("const oHl=(w,g)=>{const t=SHOWW[w]||w,i=t.indexOf(g);return i<0?esc(t):esc(t.slice(0,i))+'<b class=\"hlg\">'+esc(g)+'</b>'+esc(t.slice(i+g.length))};",
        "const oHl=(w,g)=>{const t=SHOWW[w]||w;if(g.includes('_')){const m=t.match(new RegExp(g.replace('_','([a-z])')));if(!m)return esc(t);const i=m.index;return esc(t.slice(0,i))+'<b class=\"hlg\">'+g[0]+'</b>'+esc(m[1])+'<b class=\"hlg\">'+g[2]+'</b>'+esc(t.slice(i+3))}const i=t.indexOf(g);return i<0?esc(t):esc(t.slice(0,i))+'<b class=\"hlg\">'+esc(g)+'</b>'+esc(t.slice(i+g.length))};\nconst oIn=(w,g)=>g.includes('_')?new RegExp(g.replace('_','[a-z]')).test(w):w.includes(g);\nconst isTW=x=>/^tw\\d/.test(x[0]);")
    rep("const oStart=g=>g.length===1&&!OEND.has(g);", "const OBEG=new Set(['st','sp','sn','sl','fl','bl','br','fr','tr','dr','gr','cl','pl','cr']);\nconst oStart=g=>g.length===1&&!OEND.has(g)||OBEG.has(g);")
    # stOto：まるごと ことばは もじの クイズから わける
    rep("const G=O.k==='let'?oLearned(u,ui):[],gs=G.map(x=>x[0]),today=O.k==='let'&&ui<O.L.length?O.L[ui]:null;",
        "const G0=O.k==='let'?oLearned(u,ui):[],G=G0.filter(x=>!isTW(x)),gs=G.map(x=>x[0]),TWS=[...new Set(G0.filter(isTW).flatMap(x=>x.slice(1)))],today=O.k==='let'&&ui<O.L.length?O.L[ui]:null,tTW=today&&isTW(today);")
    rep("  /* let */\n  const ty=(O.dec||ui>=4)&&r%3===2?'read':r%2?'pic':'let';",
        "  /* let */\n  if(TWS.length>=3&&(tTW?r%2===0:r===N-1)){const src=tTW&&r<4?today.slice(1):TWS,t=pick(src.filter(x=>x!==(L.ot.cur&&L.ot.cur.say))||src);return{ja:'きこえた ことばは どれ？（まるごと おぼえる ことば）',play:()=>say(t,.75),ch:pk(TWS,t,2).map(k=>({h:`<div class=\"oword\">${esc(k)}</div>`,ok:k===t})),msg:t,say:t}}\n  const ty=(O.dec||ui>=4)&&r%3===2?'read':r%2?'pic':'let';")
    rep("const grp=today&&r<2?today:pick(G),g=grp[0]", "const grp=today&&!tTW&&r<2?today:pick(G),g=grp[0]")
    rep("oth=G.filter(x=>x[0]!==g).flatMap(x=>x.slice(1)).filter(w=>!w.includes(g));const pool=oth.length>=2?oth:Object.keys(OWE).filter(w=>!w.includes(g)&&OWE[w]);",
        "oth=G.filter(x=>x[0]!==g).flatMap(x=>x.slice(1)).filter(w=>!oIn(w,g));const pool=oth.length>=2?oth:Object.keys(OWE).filter(w=>!oIn(w,g)&&OWE[w]);")
    # きょうの もじが まるごと ことばの ひ：えではなく ことばを ならべる
    rep("const intro=()=>{const ws=[...new Set(today.slice(1))],g=today[0];",
        "const intro=()=>{const ws=[...new Set(today.slice(1))],g=today[0];if(tTW){$('lb').innerHTML=`<div class=\"fitcol\"><p class=\"how\">まるごと おぼえる ことば：かたちで よもう。タッチすると よむよ</p><div class=\"cards fitc\" style=\"grid-template-columns:repeat(${ws.length},minmax(0,1fr))\">${ws.map(w=>`<button class=\"card\" data-w=\"${esc(w)}\" style=\"grid-template-rows:1fr auto;place-items:center\"><div class=\"oword\">${esc(w)}</div><div class=\"j\">${TWJ[w]||\"\"}</div></button>`).join('')}</div>${nextBar('クイズへ')}</div>`;seq([...ws,...ws].map(w=>({t:w,l:'en',r:.75})));const si0=L.si,d0=L.d;clearTimeout(L.oto);L.oto=setTimeout(()=>{if(L&&L.si===si0&&L.d===d0&&L.ot&&L.ot.intro)L.next()},ws.length*2*1500+2500);L.ot.intro=1;return}")
    # なぞるは S1 だけ
    rep("return !!(O&&O.k==='let'&&U.st!==0&&", "return !!(O&&O.k==='let'&&U.st===1&&")
open(P, 'w', encoding='utf-8', newline='').write(s)
print('ok')
