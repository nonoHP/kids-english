# index.html に 私用の うた（あんごうか）を いれる
import sys,json,os
sys.stdout.reconfigure(encoding='utf-8')
P=sys.argv[1];D=sys.argv[2]
h=open(P,encoding='utf-8').read()
defs={s['id']:s for s in json.load(open(os.path.join(D,'songs2_def.json'),encoding='utf-8'))}
sk=json.load(open(os.path.join(D,'skey.json'),encoding='utf-8'))
order=['head','bus','twinkle2','onetwo','baa','happy','incy','@abc','ducks','humpty','clap','bear','tenbed','mary2','bingo','hickory','oldman2','muffin','buns']
items=[]
for o in order:
    items.append(f"SONGS.find(s=>s.id==='{o[1:]}')" if o.startswith('@') else json.dumps(defs[o],ensure_ascii=False,separators=(',',':')))
code=("\n/* うた（私用・2026-12-10）：275きょくの サイトの うたは「私用なら よい」。こうかい しない ため mp3 は あんごうか（snd/x/<id>.bin・AES-GCM）。\n"
 "   マイク テストの がめんで パスワードを 1かい いれると、この たんまつだけ SONGS2 に かわる。x:1＝あんごうかした うた */\n"
 "const SKEY="+json.dumps(sk,separators=(',',':'))+";\n"
 "const SONGS2=["+",".join(items)+"];\n"
 "const b64u=s=>Uint8Array.from(atob(s),c=>c.charCodeAt(0));let SK=null;const SURL={};\n"
 "const skGet=async()=>{if(SK)return SK;const r=localStorage.getItem('nyEigoSongK');if(!r)return null;try{SK=await crypto.subtle.importKey('raw',b64u(r),'AES-GCM',false,['decrypt'])}catch(e){SK=null}return SK};\n"
 "const skDec=async(k,b)=>new Uint8Array(await crypto.subtle.decrypt({name:'AES-GCM',iv:b.slice(0,12)},k,b.slice(12)));\n"
 "const skSet=async pw=>{try{const base=await crypto.subtle.importKey('raw',new TextEncoder().encode(pw),'PBKDF2',false,['deriveKey']);const k=await crypto.subtle.deriveKey({name:'PBKDF2',salt:b64u(SKEY.salt),iterations:SKEY.iter,hash:'SHA-256'},base,{name:'AES-GCM',length:256},true,['decrypt']);await skDec(k,b64u(SKEY.chk));const raw=new Uint8Array(await crypto.subtle.exportKey('raw',k));localStorage.setItem('nyEigoSongK',btoa(String.fromCharCode(...raw)));SK=null;return true}catch(e){return false}};\n"
 "const songList=()=>localStorage.getItem('nyEigoSongK')?SONGS2:SONGS;\n"
 "const songSrc=async sg=>{if(!sg.x)return 'snd/song_'+sg.id+'.mp3';if(SURL[sg.id])return SURL[sg.id];const k=await skGet();if(!k)throw new Error('nokey');const r=await fetch('snd/x/'+sg.id+'.bin');if(!r.ok)throw new Error('fetch');const u=URL.createObjectURL(new Blob([await skDec(k,new Uint8Array(await r.arrayBuffer()))],{type:'audio/mpeg'}));SURL[sg.id]=u;return u};")
def rep(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:60],h.count(a));h=h.replace(a,b)
i=h.index('const SONGS=[');j=h.index('\n',i)
assert 'SONGS2' not in h
h=h[:j]+code+h[j:]
rep("try{if(/song_/.test(AEL.src)){AEL.onended=null;AEL.pause()}}catch(e){}","try{if(/song_|^blob:/.test(AEL.src)){AEL.onended=null;AEL.pause()}}catch(e){}",2)
rep("const stUta=()=>{const sg=SONGS[DPX[L.d].w%SONGS.length],","const stUta=()=>{const SL=songList(),sg=SL[DPX[L.d].w%SL.length],")
rep("const play=()=>{stop();if(!alive())return;AQ++;try{_sc()}catch(e){}cStage(L.ut.n?'s':'l');AEL.onerror=()=>{AEL.onerror=null;const n=$('lNext');if(n)n.classList.add('pulse')};AEL.onended=fin;AEL.src='snd/song_'+sg.id+'.mp3';AEL.playbackRate=1;const p=AEL.play();if(p&&p.catch)p.catch(()=>{const n=$('lNext');if(n)n.classList.add('pulse')});iv=setInterval(tick,150)};",
 "const play=()=>{stop();if(!alive())return;AQ++;const tk=AQ;try{_sc()}catch(e){}cStage(L.ut.n?'s':'l');const nx=()=>{const n=$('lNext');if(n)n.classList.add('pulse')};songSrc(sg).then(u=>{if(!alive()||tk!==AQ)return;AEL.onerror=()=>{AEL.onerror=null;nx()};AEL.onended=fin;AEL.src=u;AEL.playbackRate=1;const p=AEL.play();if(p&&p.catch)p.catch(nx);clearInterval(iv);iv=setInterval(tick,150)}).catch(nx)};")
rep('data-act="mtlast">さいごの こえを きく</button>','data-act="mtlast">さいごの こえを きく</button><button class="chip" data-act="mtsong">🎵 うたの パスワード${localStorage.getItem(\'nyEigoSongK\')?\'（OK）\':\'\'}</button>')
rep(" L.mtplay=()=>say(L.tgt,.85);"," L.mtplay=()=>say(L.tgt,.85);\n L.mtsong=async()=>{const pw=prompt('うたの パスワードを いれてね');if(!pw)return;const ok=await skSet(pw.trim());alert(ok?'うたが '+SONGS2.length+'きょくに ふえました':'パスワードが ちがいます');if(ok)openMic()};")
open(P,'w',encoding='utf-8',newline='').write(h)
print('ok',len(SONGS_:=order))
