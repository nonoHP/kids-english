# アプリの えいごの 文を ぜんぶ あつめる（こえ つき）→ tools/audlist.json
#   python tools/aud_list.py   （playwright と Edge が いる）
# こえの きまり（VOF）は index.html の AVO と おなじに すること
import sys,json
sys.stdout.reconfigure(encoding='utf-8')
from playwright.sync_api import sync_playwright
import os
T=os.path.dirname(os.path.abspath(__file__));R=os.path.dirname(T)
s=open(os.path.join(R,'index.html'),encoding='utf-8').read()
col=r'''window.__AUDLIST=()=>{const out=new Map();const PV=['am_puck','am_liam','am_echo','am_eric'];
 const VOF=w=>{if(!w)return 'af_heart';if(w.startsWith('p:'))return PV[(parseInt(w.slice(2))||0)%4];if(w.startsWith('v:')||w==='train'||w==='car')return 'am_echo';return {kid:'af_sky',teacher:'bf_emma',staff:'am_michael',mom:'af_bella',dad:'am_fenrir',clerk:'am_eric',lady:'af_sarah'}[w]||'af_heart'};
 const SPL=t=>nmS(clean(String(t))).split(/(?<=[.!?])\s+/).map(x=>x.trim()).filter(Boolean);
 const add=(t,v)=>{if(t==null)return;SPL(t).forEach(x=>{if(/[A-Za-z]/.test(x))out.set(v+'|'+x,{t:x,v})})};
 const NV='af_heart';const ex=w=>{if(Array.isArray(w.ex))add(w.ex[0],NV)};
 WORDS.forEach(w=>{add(w.say||w.w,NV);ex(w)});
 LES.forEach(U=>{U.w.forEach(w=>{add(w.say||w.w,NV);ex(w)});(U.ph||[]).forEach(p=>add(p.e,NV));(U.sp||[]).forEach(p=>add(p.e,NV));
  (U.k||[]).forEach(q=>{add(q.a,NV);add(q.q,NV);['kid','teacher','staff','mom'].forEach(c=>add(q.q,VOF(c)));PV.forEach(v=>add(q.q,v))});
  (U.li||[]).forEach(x=>x.lines.forEach(l=>add(l.t,VOF(l.w))));if(U.rp)U.rp.turns.forEach(x=>{if(x.c!=null)add(x.c,VOF(U.rp.who));else add(x.me,NV)})});
 ['Hi, SOUMA!','Hello, SOUMA!','Good morning, SOUMA!','Great!','Nice!','Good job!','Cool!','Wow!','See you, SOUMA!'].forEach(t=>{['kid','teacher','staff','mom'].forEach(c=>add(t,VOF(c)));PV.forEach(v=>add(t,v))});
 ['Hi!','See you!','Great job, SOUMA!','Hawks win! Great job, SOUMA!','Nice game, SOUMA!','Great talk!'].forEach(t=>add(t,NV));
 /* おとと もじ：データの なかの えいたんごを ぜんぶ（よみかえ oW も）、もじ A〜Z・a〜z */
 const walk=x=>{if(typeof x==='string'){if(/^[A-Za-z][A-Za-z' -]*$/.test(x)){add(x,NV);try{add(oW(x),NV)}catch(e){}}}else if(Array.isArray(x))x.forEach(walk);else if(x&&typeof x==='object')Object.values(x).forEach(walk)};
 LES.forEach(U=>{if(U.oto)walk(U.oto)});'ABCDEFGHIJKLMNOPQRSTUVWXYZ'.split('').forEach(c=>{add(c,NV);add(c.toLowerCase(),NV)});
 /* ちずの えき：「Now we are at ○○ Station.」（365マス） */
 JNM.forEach(n=>add(n[1],NV));
 /* うた・おはなし（2026-12-09） */
 /* うたは ひとが うたう おんげん（snd/song_*.mp3）なので よみあげは いらない（2026-12-10） */STORIES.forEach(x=>{add(x.t,NV);x.pg.forEach(y=>add(y[1],NV));add(x.qe,NV);x.ch.forEach(c=>add(c[2],NV))});
 EXTRA.forEach(x=>add(x.t,x.v));for(let d=1;d<=365;d++)add(`Day ${d} clear! Great job, SOUMA!`,NV);
 return [...out.values()]};'''
# てんけんで みつかった ぬけ（tools/aud_extra.json）も いれる
col=col.replace('window.__AUDLIST=()=>{','window.__AUDLIST=()=>{const EXTRA='+open(os.path.join(T,'aud_extra.json'),encoding='utf-8').read()+';',1)
s=s.replace('/* start */',col+'/* start */',1)
import tempfile,pathlib
tp=os.path.join(tempfile.gettempdir(),'t_aud.html');open(tp,'w',encoding='utf-8').write(s.replace('<head>','<head><base href="'+pathlib.Path(R).as_uri()+'/">',1))
with sync_playwright() as p:
    b=p.chromium.launch(channel='msedge');pg=b.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(pathlib.Path(tp).as_uri());pg.wait_for_timeout(800)
    L=pg.evaluate('__AUDLIST()');b.close()
json.dump(L,open(os.path.join(T,'audlist.json'),'w',encoding='utf-8'),ensure_ascii=False,indent=0)
from collections import Counter
print('ぜんぶ',len(L),'本',Counter(x['v'] for x in L),'errors',errs)
print([x['t'] for x in L[:5]],[x['t'] for x in L[-5:]])
