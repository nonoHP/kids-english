# うたの かぎを きろくの どうき（S.sk）に のせる：どうき リンクの たんまつは パスワード いらず
import sys
P=sys.argv[1];h=open(P,encoding='utf-8').read()
def rep(a,b):
    global h
    assert h.count(a)==1,(a[:50],h.count(a));h=h.replace(a,b)
rep("localStorage.setItem('nyEigoSongK',btoa(String.fromCharCode(...raw)));SK=null;return true}",
    "localStorage.setItem('nyEigoSongK',btoa(String.fromCharCode(...raw)));SK=null;try{S.sk=localStorage.getItem('nyEigoSongK');save()}catch(e){}return true}")
rep("const songList=()=>",
    "/* どうき リンクで ひらいた たんまつは、ドライブの きろく（S.sk）から かぎを もらう（2026-12-10） */\nconst skBoot=()=>{try{const k=localStorage.getItem('nyEigoSongK');if(S.sk&&!k)localStorage.setItem('nyEigoSongK',S.sk);else if(k&&S.sk!==k){S.sk=k;save()}}catch(e){}};\nconst songList=()=>")
rep("migrate();seedIt();cloudLoad();","migrate();seedIt();skBoot();cloudLoad();")
rep("if(!c||nl>nc||(S.ts||0)>(c.ts||0))cloudSave();","if(!c||nl>nc||(S.ts||0)>(c.ts||0)||(S.sk&&c.sk!==S.sk&&nl>=nc))cloudSave();")
open(P,'w',encoding='utf-8',newline='').write(h);print('ok')
