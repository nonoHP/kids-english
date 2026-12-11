# ぜんぶの ひ（1〜214）を とおして エラーと はみだしを みる。  python tools/test/runall.py edge|wk 1180x820
import sys,os
sys.stdout.reconfigure(encoding='utf-8')
from playwright.sync_api import sync_playwright
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from common import *
url=page('t_all')
eng=sys.argv[1] if len(sys.argv)>1 else 'edge'
VW,VH=(int(x) for x in (sys.argv[2] if len(sys.argv)>2 else '1180x820').split('x'))
with sync_playwright() as p:
    b=p.webkit.launch() if eng=='wk' else (p.chromium.launch(channel='msedge') if sys.platform=='win32' else p.chromium.launch());pg=b.new_page(viewport={'width':VW,'height':VH})
    errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(url);pg.wait_for_timeout(800);pg.evaluate("document.querySelector('[data-jdir]')?.click()");pg.wait_for_timeout(300)
    N=pg.evaluate('__T.DP.length');ov=[]
    for d in range(0,N):
        pg.evaluate(f'__T.openDay({d})');st=pg.evaluate(f'__T.stepsOf({d})')
        for i in range(40):
            pg.wait_for_timeout(120)
            if pg.locator('#lesson > .res').count():break
            k=pg.evaluate("document.querySelector('.stp.cur')?.textContent||''")
            o=pg.evaluate("(()=>{const lb=document.getElementById('lb');if(!lb)return 0;const r=lb.getBoundingClientRect();return [...lb.querySelectorAll('button,.msg,.bub')].filter(x=>x.offsetWidth&&x.getBoundingClientRect().bottom>Math.min(r.bottom,innerHeight)+2).length})()")
            if o:ov.append((d+1,k,o))
            if d in(0,1) and i<4:pg.screenshot(path=f'new_d{d+1}_{i}.png')
            pg.evaluate("(()=>{const b=document.createElement('button');b.dataset.act='next';document.getElementById('lesson').appendChild(b);b.click()})()")
        if errs:print('ERR day',d+1,errs);break
        try:pg.click('#lesson [data-act=back]',timeout=5000)
        except Exception as e:
            print('STUCK day',d+1,pg.evaluate("document.querySelector('.stp.cur')?.textContent||''"),pg.evaluate("[...document.querySelectorAll('#lesson [data-act=back]')].map(x=>x.outerHTML.slice(0,80)+' vis='+(x.offsetWidth>0)+' r='+JSON.stringify(x.getBoundingClientRect())).join(' || ')"));pg.screenshot(path='stuck.png');break
        pg.wait_for_timeout(150)
    print(VW,'x',VH,'checked',1,'..',N,'errors',errs,'overflow',len(ov),ov[:12])
    b.close()
