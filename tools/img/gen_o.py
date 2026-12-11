# S0・S1 の ことばの え（o:）を Cloudflare（むりょう わく）で つくる。こうほは ocand/ に
import os,sys,json,base64,io,time,requests,winreg
from PIL import Image
sys.stdout.reconfigure(encoding='utf-8')
SC=os.path.dirname(os.path.abspath(__file__));os.chdir(SC)
def env(n):
    v=os.environ.get(n)
    if not v:v=winreg.QueryValueEx(winreg.OpenKey(winreg.HKEY_CURRENT_USER,'Environment'),n)[0]
    return v
TOK=env('CLOUDFLARE_API_TOKEN');ACC=env('CLOUDFLARE_ACCOUNT_ID')
URL=f'https://api.cloudflare.com/client/v4/accounts/{ACC}/ai/run/@cf/black-forest-labs/flux-2-klein-4b'
STY=' Style: cute flat cartoon picture card for a 5-year-old, thick clean dark outlines, bright cheerful colors, one clear main subject centered and large, plain pure white background, square. No text, no letters, no numbers, no logos, no watermark.'
S=json.load(open('oscenes.json',encoding='utf-8'))
sfx=sys.argv[1] if len(sys.argv)>1 else ''
todo=[k for k in S if not os.path.exists(f'ocand/{k}{sfx}.webp')]
print('のこり',len(todo),flush=True)
for i,k in enumerate(todo):
    r=requests.post(URL,headers={'Authorization':f'Bearer {TOK}'},files={'prompt':(None,S[k]+STY),'width':(None,'512'),'height':(None,'512')},timeout=120)
    if r.status_code!=200:
        msg=r.text[:150]
        if r.status_code==429 or 'neuron' in msg or 'allocation' in msg:print('むりょう わくが おわり',k,flush=True);break
        print('とばす',k,r.status_code,msg,flush=True);open('gen_o_skip.txt','a',encoding='utf-8').write(k+chr(10));continue
    Image.open(io.BytesIO(base64.b64decode(r.json()['result']['image']))).convert('RGB').save(f'ocand/{k}{sfx}.webp','WEBP',quality=82)
    if (i+1)%10==0:print(i+1,'/',len(todo),flush=True)
print('おわり',len([f for f in os.listdir('ocand')]),flush=True)
