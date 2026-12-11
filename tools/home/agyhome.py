# 1にちごとに「おうちで 1かい つかって みよう」の したがきを agy で
import shutil, sys,json,subprocess,os,concurrent.futures as cf
sys.stdout.reconfigure(encoding='utf-8')
H=os.path.dirname(os.path.abspath(__file__))
days=json.load(open(os.path.join(H,'days.json'),encoding='utf-8'))
N=4;B=(len(days)+N-1)//N;chunks=[days[i:i+B] for i in range(0,len(days),B)]
SCH=json.dumps({"type":"object","properties":{"out":{"type":"array","items":{"type":"object","properties":{"d":{"type":"integer"},"e":{"type":"string"},"who":{"type":"string","enum":["parent","child","both"]},"s":{"type":"string"}},"required":["d","e","who","s"]}}},"required":["out"]})
def run(k):
    lines="\n".join(f"d={x['d']} | たんげん: {x['u']} | ぶん: "+" / ".join(f"{e}（{j}）" for e,j in x['ph'])+" | たんご: "+", ".join(w for w,_,_ in x['w']) for x in chunks[k])
    prompt=("5さいの にほんじんの おとこのこ（そうま）が つかう えいご アプリの、ほごしゃ むけ 「おうちで 1かい つかって みよう」を つくって ください。\n"
     "1にち（d）ごとに、その ひの「ぶん」の なかから、いえの せいかつで ほんとうに つかいやすい えいごを 1つ えらび、e に もとの ぶんを 1もじも かえずに そのまま いれる（ぶんの リストに ある えいご だけ）。\n"
     "who は だれが いうか：parent＝おうちの ひとが そうまに いう、child＝そうまが いう、both＝こうたいで。\n"
     "s は つかう ばめん（いつ・どこで・どう つかうか）を 1ぶんで。ルール：ひらがな・カタカナだけ（かんじ・すうじ・えいごは いれない）、ことばの あいだに はんかく スペース（わかちがき）、25もじ いない、"
     "いえで じっさいに ある ばめん（あさ ごはん・おふろ・くるまの なか・えき・こうえん・ねる まえ など）。れい：「おふろの まえに いって みよう」「くるまで でんしゃを みつけたら いおう」。\n"
     "がっこうの ばめんしか ない ぶんでも、いえで にた ことが できる ばめんを かんがえる。\n"
     "最終回答は必ず指定のJSONスキーマに全件（d は行頭の番号）入れること。\n\n"+lines)
    p=subprocess.run([os.environ.get('AGY') or shutil.which('agy') or os.path.join(os.path.expanduser('~'),'.gemini','bin','agy.exe'),'-p',prompt,'--json-schema',SCH,'--output-format','json','--print-timeout','400s','--model','Gemini 4 Hydrogen (Medium)'],capture_output=True,text=True,encoding='utf-8',timeout=500)
    try:o=json.loads(p.stdout)['structured_output']['out']
    except Exception as e:print('ERR',k,p.stdout[-300:],p.stderr[-300:]);return k,[]
    return k,o
res=[]
with cf.ThreadPoolExecutor(N) as ex:
    for k,o in ex.map(run,range(len(chunks))):res+=o;print(k,len(o),'/',len(chunks[k]),flush=True)
json.dump(sorted(res,key=lambda x:x['d']),open(os.path.join(H,'home_raw.json'),'w',encoding='utf-8'),ensure_ascii=False,indent=0)
print('ぜんぶ',len(res))
