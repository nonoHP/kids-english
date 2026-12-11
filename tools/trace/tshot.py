# なぞる だんの しけん。  python tools/trace/tshot.py edge|wk （がぞうは TMP に でる）
import sys,os
sys.path.insert(0,os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'test'))
from common import *
from playwright.sync_api import sync_playwright
import json
url=page('t_tr','dayClear,openHome,renderStep,trBuild,trUI,trList,openTrace,trNew,getL:()=>L')
eng=sys.argv[1] if len(sys.argv)>1 else 'edge'
VW,VH=(1024,768) if eng=='wk' else (1180,820)
def geo(pg,g):
    return pg.evaluate("""g=>{const c=document.querySelector('.trc canvas').getBoundingClientRect(),M=__T.trBuild(g),U=Math.min(c.width/(M.w+1),c.height/3.5),ox=(c.width-M.w*U)/2,oy=(c.height-3*U)/2;return{st:M.st.map(s=>s.p.map(([a,b])=>[c.left+ox+a*U,c.top+oy+b*U])),dot:M.st.map(s=>s.dot)}}""",g)
def trace(pg,g,bad=False):
    G=geo(pg,g)
    for pts,dot in zip(G['st'],G['dot']):
        x,y=pts[0]
        if bad: x+=200
        pg.mouse.move(x,y);pg.mouse.down()
        for (a,b) in pts[1::2]+[pts[-1]]:
            pg.mouse.move(a,b,steps=1)
        pg.mouse.up();pg.wait_for_timeout(120)
        if bad: return
with sync_playwright() as p:
    b=p.webkit.launch() if eng=='wk' else launch(p)
    pg=b.new_page(viewport={'width':VW,'height':VH});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(url);pg.wait_for_timeout(900)
    days=pg.evaluate("__T.DP.map((x,d)=>d).filter(d=>__T.stepsOf(d).includes('trace'))")
    print('なぞるの日',len(days),days[:8],'…')
    gl=pg.evaluate("d=>d.map(x=>{const D=__T.dayData(x);return D.oto.L[D.ui][0]})",days)
    print('もじ',gl)
    d=days[0]
    pg.evaluate("d=>{__T.openDay(d);const L=__T.getL();L.si=__T.stepsOf(d).indexOf('trace');__T.renderStep()}",d)
    pg.wait_for_timeout(700);pg.screenshot(path=TMP+f'/tr_t_demo_{eng}.png')
    pg.wait_for_timeout(2600);print('段',pg.inner_text('#trCnt'),'|',pg.inner_text('#trMsg'))
    g=gl[0]
    trace(pg,g,bad=True);pg.wait_for_timeout(300);print('はずれ',pg.inner_text('#trMsg'))
    pg.screenshot(path=TMP+f'/tr_t_bad_{eng}.png')
    trace(pg,g);pg.wait_for_timeout(500);pg.screenshot(path=TMP+f'/tr_t_ok1_{eng}.png')
    pg.wait_for_timeout(1500);print('段',pg.inner_text('#trCnt'))
    trace(pg,g);pg.wait_for_timeout(2700)
    print('つぎの段',pg.evaluate("()=>{const L=__T.getL();return [L.si,__T.stepsOf(L.d)[L.si]]}"),'記録',pg.evaluate("__T.S().trc"))
    # はみだしの チェック：なぞるの 日 ぜんぶ
    ov=[]
    for d in days:
        r=pg.evaluate("""d=>{__T.openDay(d);const L=__T.getL();L.si=__T.stepsOf(d).indexOf('trace');__T.renderStep();return new Promise(ok=>setTimeout(()=>{const c=document.querySelector('.trc').getBoundingClientRect(),bs=[...document.querySelectorAll('#lb button')].map(b=>b.getBoundingClientRect().bottom);ok([c.height,c.bottom,innerHeight,Math.max(...bs)])},300))}""",d)
        if r[0]<200 or r[1]>r[2] or r[3]>r[2]: ov.append((d,r))
    print('はみだし',len(ov),ov[:5])
    # ぜんぶの もじの かたち（なぞる段の 見本）
    for i,grp in enumerate(['abcdefg','hijklmn','opqrstu','vwxyz','igh ear']):
        pg.evaluate("""g=>{let h=document.getElementById('tHost');if(h)h.remove();h=document.createElement('div');h.id='tHost';h.style.cssText='position:fixed;inset:0;z-index:99999;background:#fff;display:flex;flex-direction:column;padding:10px';document.body.appendChild(h);__T.trUI(h,g.replace(' ',''),[],()=>{})}""",grp)
        pg.wait_for_timeout(1000);pg.screenshot(path=TMP+f'/tr_t_glyph{i}_{eng}.png')
    pg.evaluate("document.getElementById('tHost').remove()")
    print('errs',errs)
    b.close()
