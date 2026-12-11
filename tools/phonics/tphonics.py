# S2 の おとと もじの しけん。  python tools/phonics/tphonics.py edge|wk
import sys,os
sys.path.insert(0,os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'test'))
from common import *
from playwright.sync_api import sync_playwright
url=page('t_ph2','renderStep,getL:()=>L')
eng=sys.argv[1] if len(sys.argv)>1 else 'edge'
VW,VH=(1024,768) if eng=='wk' else (1180,820)
with sync_playwright() as p:
    b=p.webkit.launch() if eng=='wk' else p.chromium.launch(channel='msedge')
    pg=b.new_page(viewport={'width':VW,'height':VH});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(url);pg.wait_for_timeout(900)
    days=pg.evaluate("__T.DP.map((x,d)=>d).filter(d=>!__T.DP[d].g&&__T.LES[__T.DP[d].u].st===2&&__T.stepsOf(d).includes('oto'))")
    info=pg.evaluate("ds=>ds.map(d=>{const D=__T.dayData(d);return [d,D.ui<D.oto.L.length?D.oto.L[D.ui][0]:'-',__T.stepsOf(d).includes('trace')]})",days)
    print('S2の おと の日',len(days));print(info)
    def go(d):
        pg.evaluate("d=>{__T.openDay(d);const L=__T.getL();L.si=__T.stepsOf(d).indexOf('oto');__T.renderStep()}",d);pg.wait_for_timeout(400)
    def solve(d,tag):
        go(d);pg.screenshot(path=TMP+f'/ph2_{tag}_intro_{eng}.png')
        pg.evaluate('()=>{const L=__T.getL();if(L.ot&&L.ot.intro)L.next()}')
        for r in range(6):
            pg.wait_for_timeout(500)
            if r in(0,5):pg.screenshot(path=TMP+f'/ph2_{tag}_r{r}_{eng}.png')
            q=pg.inner_text('#lMsg');pg.click('.choice[data-ok="1"]');print(tag,r,q[:30])
            pg.wait_for_timeout(2000)
        print(tag,'つぎ',pg.evaluate("()=>__T.stepsOf(__T.getL().d)[__T.getL().si]"))
    pick=lambda g:[d for d,x,_ in info if x==g][0]
    solve(pick('st'),'st');solve(pick('tw1'),'tw1');solve(pick('a_e'),'ae')
    bad=[]
    for d,_,tr in info:
        go(d)
        pg.evaluate('()=>{const L=__T.getL();if(L.ot&&L.ot.intro)L.next()}');pg.wait_for_timeout(300)
        n=pg.locator('.choice').count();ok=pg.locator('.choice[data-ok="1"]').count()
        if n<2 or ok!=1 or tr: bad.append((d,n,ok,tr))
    print('おかしい日',bad)
    print('errs',errs);b.close()
