# アプリの えいごの 文を Kokoro で mp3 に（すでに ある ものは とばす）
#   python tools/gen_aud.py ばんごう かず    例：python tools/gen_aud.py 0 3（3つ ならべて うごかす）
# ひつよう：pip install kokoro-onnx soundfile ／ モデル kokoro-v1.0.onnx・voices-v1.0.bin（github.com/thewh1teagle/kokoro-onnx の releases）を 環境変数 KOKORO_DIR の フォルダに おく
# 文の リスト：tools/aud_list.py が つくる tools/audlist.json（リポジトリには いれない）
import sys,json,os,subprocess,time,numpy as np,soundfile as sf
sys.stdout.reconfigure(encoding='utf-8')
from kokoro_onnx import Kokoro
SC=os.path.dirname(os.path.abspath(__file__));OUT=os.path.join(os.path.dirname(SC),'aud');MD=os.environ.get('KOKORO_DIR',SC);os.makedirs(OUT,exist_ok=True)
me,n=int(sys.argv[1]),int(sys.argv[2])
def fnv(s):
    h=0x811c9dc5
    for b in s.encode('utf-8'):h=((h^b)*0x01000193)&0xffffffff
    return f'{h:08x}'
L=json.load(open(os.path.join(SC,'audlist.json'),encoding='utf-8'))[me::n]
k=Kokoro(os.path.join(MD,'kokoro-v1.0.onnx'),os.path.join(MD,'voices-v1.0.bin'))
t0=time.time();done=0
for i,x in enumerate(L):
    f=f"{OUT}/{fnv(x['v']+'|'+x['t'])}.mp3"
    if os.path.exists(f):continue
    a,sr=k.create(x['t'],voice=x['v'],speed=0.9,lang='en-gb' if x['v'][0]=='b' else 'en-us')
    a=np.concatenate([np.zeros(int(sr*.05),dtype=np.float32),a.astype(np.float32),np.zeros(int(sr*.1),dtype=np.float32)])
    w=f[:-4]+f'_{me}.wav';sf.write(w,a,sr)
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',w,'-ac','1','-ar','24000','-b:a','40k',f]);os.remove(w);done+=1
    if done%50==0:print(me,f'{i+1}/{len(L)}',f'{time.time()-t0:.0f}s',flush=True)
print(me,'おわり',done,f'{time.time()-t0:.0f}s',flush=True)
