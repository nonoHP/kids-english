# あたらしい ひごとの ことば・ぶんを days.json に ダンプ（おうちの かたへの したがき ざいりょう）
import sys,os
sys.path.insert(0,os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'test'))
from common import *
from playwright.sync_api import sync_playwright
import json
url=page('t_dump')
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'days.json')
with sync_playwright() as p:
    b=launch(p);pg=b.new_page();pg.goto(url);pg.wait_for_timeout(800)
    r=pg.evaluate("""()=>__T.DP.map((_,d)=>{const D=__T.dayData(d);if(D.g)return null;return {d,u:D.u,ph:(D.ph||[]).map(x=>[x.e,x.j]),w:(D.w||[]).map(x=>[x.w,x.j,(x.ex||[])[0]||''])}}).filter(Boolean)""")
    json.dump(r,open(OUT,'w',encoding='utf-8'),ensure_ascii=False,indent=0)
    print(len(r))
    b.close()
