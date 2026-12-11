import sys,json,os,glob
sys.stdout.reconfigure(encoding='utf-8')
from faster_whisper import WhisperModel
d=sys.argv[1];m=WhisperModel('small.en',device='cpu',compute_type='int8')
out={}
for f in sorted(glob.glob(os.path.join(d,'*.mp3'))):
    segs,info=m.transcribe(f,language='en',word_timestamps=True,vad_filter=False)
    S=[{'s':round(s.start,2),'e':round(s.end,2),'t':s.text.strip(),'w':[[round(w.start,2),round(w.end,2),w.word] for w in s.words]} for s in segs]
    out[os.path.basename(f)]={'dur':round(info.duration,1),'seg':S}
    print('##',os.path.basename(f),round(info.duration,1));[print(f"  {x['s']:6.1f}-{x['e']:6.1f} {x['t']}") for x in S]
json.dump(out,open(os.path.join(d,'..','songs_wh.json'),'w',encoding='utf-8'),ensure_ascii=False)
