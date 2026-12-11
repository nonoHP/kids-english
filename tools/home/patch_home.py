import sys
P=sys.argv[1];h=open(P,encoding='utf-8').read()
def rep(a,b):
    global h
    assert h.count(a)==1,(a[:60],h.count(a));h=h.replace(a,b,1)
CODE=r"""/* ③ おうちの かたへ（2026-12-10）：きょうの ことば と おうちで 1かい つかって みよう。HOME＝data/home_tips.json（tools/build_home.py） */
/*HOME*/const HOME={};/*HOMEEND*/
const openHome=d=>{if(d==null)return;const D=dayData(d);if(!D||D.g||!D.ph||!D.ph.length)return;const ph=D.ph.slice(0,3),h=HOME[d],tp=h&&D.ph.find(x=>x.e===h[0]);const who={p:'おうちの ひとが いう',c:'そうまが いう',b:'いっしょに いう'};
 let o=$('pOv');if(o)o.remove();o=document.createElement('div');o.id='pOv';o.className='pov';
 o.innerHTML=`<div class="pbox"><div class="ph1">👪 おうちの かたへ <small>Day${dayNo(d)}「${esc(D.u||'')}」</small></div><div class="psec">きょうの ことば</div>${ph.map((x,i)=>`<button class="pw" data-ps="${i}"><span class="spk">🔊</span><b class="en">${esc(x.e)}</b><small>${esc(x.j)}</small></button>`).join('')}<div class="psec">おうちで 1かい つかって みよう</div>${tp?`<button class="pw tip" data-ps="t"><span class="spk">🔊</span><b class="en">${esc(tp.e)}</b><small>${esc(tp.j)}</small></button><div class="pnote">${who[h[1]]||''}：${esc(h[2])}</div>`:`<div class="pnote">きょうの ことばを 1つ えらんで、ごはんの ときに いって みよう</div>`}<button class="big" data-pclose="1">とじる</button></div>`;
 o.addEventListener('click',e=>{const b=e.target.closest('button');if(!b){if(e.target===o)o.remove();return}if(b.dataset.pclose){o.remove();return}const k=b.dataset.ps;if(k!=null)say(k==='t'?tp.e:ph[+k].e,.85)});document.body.appendChild(o)};
"""
rep("const PRAISE=[",CODE+"const PRAISE=[")
rep("let bk=false;const goMap=()=>{if(bk)return;","let bk=false;const goMap=()=>{if(bk||(L&&L.pk))return;")
rep('<div class="kbtn dcb"><button class="big" data-act="back">🗾 ちずを みる</button>','<div class="kbtn dcb"><button class="chip" data-act="phome">👪 おうちの かたへ</button><button class="big" data-act="back">🗾 ちずを みる</button>')
rep("if(a==='back')return closeDay();","if(a==='back')return closeDay();\nif(a==='phome'){L.pk=1;clearTimeout(JV.back);return openHome(L.d)}")
rep('<button class="chip" data-jmic="1">🎤 マイク テスト</button>','<button class="chip" data-jmic="1">🎤 マイク テスト</button>${(S.ord||[]).length?\'<button class="chip" data-jhome="1">👪 おうちの かたへ</button>\':\'\'}')
rep(",[data-jcal],[data-jrev],[data-jmic],[data-jsay]');if(!b)return;",",[data-jcal],[data-jrev],[data-jmic],[data-jsay],[data-jhome]');if(!b)return;if(b.dataset.jhome){openHome((S.ord||[]).slice(-1)[0]);return}")
rep(".dclr{position:relative;",".pov{position:fixed;inset:0;background:#0009;z-index:9000;display:flex;align-items:center;justify-content:center}.pbox{background:#fffdf5;border-radius:22px;padding:16px 22px;width:min(760px,94vw);max-height:94vh;overflow:auto;display:flex;flex-direction:column;gap:7px;box-shadow:0 8px 30px #0006}.ph1{font-weight:900;font-size:24px}.ph1 small{font-size:17px;color:#555;margin-left:6px}.psec{font-weight:900;color:#e53935;font-size:19px;margin-top:4px}.pw{display:flex;align-items:baseline;flex-wrap:wrap;gap:4px 12px;text-align:left;background:#fff;border:2px solid #e8dcc0;border-radius:14px;padding:7px 12px;font-size:19px;color:#1a2b4c}.pw .en{font-size:22px}.pw small{color:#555;font-size:17px}.pw.tip{border-color:#f5c518;background:#fff8d6}.pnote{font-size:19px;color:#333;padding:0 4px;font-weight:700}.pbox .big{align-self:center;margin-top:4px}\n.dclr{position:relative;")
open(P,'w',encoding='utf-8',newline='').write(h);print('ok')
