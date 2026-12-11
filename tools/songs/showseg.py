import sys,json
sys.stdout.reconfigure(encoding='utf-8')
d=json.load(open(sys.argv[1],encoding='utf-8'));mx=float(sys.argv[2]);names=sys.argv[3:]
for n in names:
    v=d[n+'.mp3'];print('##',n,v['dur'])
    for s in v['seg']:
        if s['s']>mx:break
        print('  '+' '.join((f"[{w[0]:.1f}]" if w[2].strip()[:1].isupper() else '')+w[2].strip() for w in s['w']))
