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
# 1. つくりおきの にほんご（Fish Audio・jaud/<キー>.mp3。tools/ja_list.py → gen_ja.py → build_ja.py）
rep("const aParts=", "/* にほんごの つくりおき（Fish Audio「フレンドリーな女性声」・2026-12-11）。ない ものは いままでの よみあげ */\nconst JAUDK=new Set(/*JAUD*/[]/*JAUDEND*/);\nconst jaKey=t=>fnv('ja|'+String(t).trim());\nconst jParts=t=>{const k=jaKey(t);return JAUDK.has(k)?['@'+k]:null};\nconst aParts=")
# 2. playItems：にほんごも つくりおきを さきに
rep("const hs=x.l!=='ja'&&aParts(x.t,x.v||'af_heart');", "const hs=x.l==='ja'?jParts(x.t):aParts(x.t,x.v||'af_heart');")
rep("to=setTimeout(()=>{AEL.onended=null;AEL.onerror=null;try{AEL.pause()}catch(e){}fin()},9000);AEL.src='aud/'+hs[j++]+'.mp3';AEL.playbackRate=Math.min(1.3,Math.max(.55,(x.r||.85)/.85));",
    "const k=hs[j++],jk=k[0]==='@';to=setTimeout(()=>{AEL.onended=null;AEL.onerror=null;try{AEL.pause()}catch(e){}fin()},jk?4000+String(x.t).length*260:9000);AEL.src=jk?'jaud/'+k.slice(1)+'.mp3':'aud/'+k+'.mp3';AEL.playbackRate=jk?1:Math.min(1.3,Math.max(.55,(x.r||.85)/.85));")
# 3. あんない（guide）
rep("const gEnd=()=>{if(!gq.on)return;gq.on=false;", "const gEnd=()=>{if(!gq.on)return;gq.on=false;gq.a=0;")
rep("const gStop=()=>{if(!gq.on)return;gq.on=false;gq.f=null;clearTimeout(gq.t);try{speechSynthesis.cancel()}catch(e){}};",
    "const gStop=()=>{if(!gq.on)return;gq.on=false;gq.f=null;clearTimeout(gq.t);if(gq.a){gq.a=0;try{AEL.onended=null;AEL.onerror=null;AEL.pause()}catch(e){}}try{speechSynthesis.cancel()}catch(e){}};")
rep("const guide=t=>{gStop();if(!t)return;try{",
    "const guide=t=>{gStop();if(!t)return;const jp=jParts(t);if(jp){try{speechSynthesis.cancel()}catch(e){}try{AEL.pause()}catch(e){}gq.on=true;gq.a=1;gq.t=setTimeout(gEnd,String(t).length*260+4000);const my=gq.t;setTimeout(()=>{if(!(gq.on&&gq.t===my))return;try{AEL.onended=()=>{if(gq.t===my)gEnd()};AEL.onerror=AEL.onended;AEL.src='jaud/'+jp[0].slice(1)+'.mp3';AEL.playbackRate=1;const p=AEL.play();if(p&&p.catch)p.catch(()=>{if(gq.t===my)gEnd()})}catch(e){gEnd()}},150);return}try{")
# 4. しゅっぱつの こえも おなじ みちへ
rep("try{speechSynthesis.cancel();const u=new SpeechSynthesisUtterance(jaRead(b.dataset.jdir==='a'?'あずさで しゅっぱつ しんこう！':'しおさいで しゅっぱつ しんこう！'));u.lang='ja-JP';speechSynthesis.speak(u)}catch(_){}",
    "try{playItems([{t:b.dataset.jdir==='a'?'あずさで しゅっぱつ しんこう！':'しおさいで しゅっぱつ しんこう！',l:'ja'}])}catch(_){}")
open(P, 'w', encoding='utf-8', newline='').write(s)
print('ok')
