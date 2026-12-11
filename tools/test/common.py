# しけん（playwright）の きょうつうの ぶひん。リポジトリの ばしょは この ファイルの 2つ うえ。
#   つかいかた: from common import *   （tools/test の なかの スクリプトから）
import sys, os, tempfile, pathlib
sys.stdout.reconfigure(encoding='utf-8')
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
TMP = os.path.join(tempfile.gettempdir(), 'kids-english-test'); os.makedirs(TMP, exist_ok=True)
EXPOSE = 'DP,dayData,stepsOf,S:()=>S,LES,ART,openDay,VEH,nextD,ORD,dayNo,jCur,fGrade,fR,fDue,FW,openRev,AEL,aParts,say,talk,AUDK,fnv,exDue,save,tipsFor,vAll,vSave,openMic'
def page(name='t', extra=''):
    """index.html に window.__T を ついかして TMP/<name>.html に かく。extra は __T に たす ぶひん（カンマ くぎり）。かえりち＝url"""
    s = open(os.path.join(REPO, 'index.html'), encoding='utf-8').read()
    s = s.replace('<head>', '<head><base href="' + pathlib.Path(REPO).as_uri() + '/">', 1).replace('/* start */', 'window.__T={' + (extra + ',' if extra else '') + EXPOSE + '};/* start */', 1)
    p = os.path.join(TMP, name + '.html'); open(p, 'w', encoding='utf-8').write(s)
    return pathlib.Path(p).as_uri()
def launch(p, eng='edge', size=None, **kw):
    """eng＝edge（Chrome か Edge）か wk（WebKit＝iPad と おなじ しくみ）"""
    b = p.webkit.launch() if eng == 'wk' else (p.chromium.launch(channel='msedge') if sys.platform == 'win32' else p.chromium.launch())
    return b
