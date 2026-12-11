# にほんごの よみあげを Fish Audio で mp3 に（すでに ある ものは とばす）→ jaud/<キー>.mp3
#   python tools/gen_ja.py 1        （p=1 だけ。2 なら p<=2）
#   python tools/gen_ja.py 1 --try 3（はじめの 3本だけ ためす）
# Fish Audio ほんたいで つくる（2026-12-11 ほんにん。Novita の Fish Audio の まどぐちは とじて いた）
# かぎ：Fish Audio の かぎ。環境変数 FISHAUDIO_API_KEY か ~/.config/fishaudio/.env の FISHAUDIO_API_KEY=…（ファイルや チャットに かかない）
# こえ：かぞくの こえの クローン「パンダさんクローン」349789bfdf3a4e8a99d26c8a2113ddf2（ほんにんが つかって よいと 12/11）
# こえ：「フレンドリーな女性声」f3879e56fcae472aaecae7ecbcba1a76。モデルは FISH_MODEL（きほん s3-pro-free＝0えん）
import sys, json, os, time, urllib.request, urllib.error
sys.stdout.reconfigure(encoding='utf-8')
T = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(os.path.dirname(T), 'jaud'); os.makedirs(OUT, exist_ok=True)
VOICE = os.environ.get('FISH_VOICE', '349789bfdf3a4e8a99d26c8a2113ddf2'); MODEL = os.environ.get('FISH_MODEL', 's3-pro-free')
URL = 'https://api.fish.audio/v1/tts'
def key():
    k = os.environ.get('FISHAUDIO_API_KEY')
    if k: return k.strip()
    f = os.path.join(os.path.expanduser('~'), '.config', 'fishaudio', '.env')
    for ln in open(f, encoding='utf-8'):
        if ln.startswith('FISHAUDIO_API_KEY='): return ln.split('=', 1)[1].strip().strip('"').strip("'")
    for ln in open(f, encoding='utf-8'):  # FISH_API_KEY に Fish Audio の かぎ（sk-fish-…）が はいって いる ときも つかう
        v = ln.split('=', 1)[1].strip().strip('"').strip("'") if ln.startswith('FISH_API_KEY=') else ''
        if v.startswith('sk-fish-'): return v
    raise SystemExit('FISHAUDIO_API_KEY が ない（Fish Audio の かぎを ' + f + ' に かく）')
def fnv(s):
    h = 0x811c9dc5
    for b in s.encode('utf-8'): h = ((h ^ b) * 0x01000193) & 0xffffffff
    return f'{h:08x}'
pmax = int(sys.argv[1]) if len(sys.argv) > 1 else 1
lim = int(sys.argv[sys.argv.index('--try') + 1]) if '--try' in sys.argv else None
L = [x for x in json.load(open(os.path.join(T, 'jalist.json'), encoding='utf-8')) if x['p'] <= pmax]
K = key(); done = 0; fail = []; t0 = time.time()
for x in L:
    f = os.path.join(OUT, fnv('ja|' + x['t']) + '.mp3')
    if os.path.exists(f): continue
    if lim is not None and done + len(fail) >= lim: break
    body = json.dumps({'text': x['r'], 'reference_id': VOICE, 'format': 'mp3', 'mp3_bitrate': 64, 'normalize': True, 'latency': 'normal', 'prosody': {'speed': 1.0, 'normalize_loudness': True}}).encode('utf-8')
    for k in range(5):
        try:
            rq = urllib.request.Request(URL, data=body, headers={'Authorization': 'Bearer ' + K, 'Content-Type': 'application/json', 'model': MODEL, 'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'})  # User-Agent が ないと Cloudflare の 1010
            a = urllib.request.urlopen(rq, timeout=120).read()
            if len(a) < 500: raise RuntimeError('みじかすぎる ' + str(len(a)))
            open(f, 'wb').write(a); done += 1; break
        except urllib.error.HTTPError as e:
            msg = e.read()[:200].decode('utf-8', 'replace')
            if e.code in (429, 500, 502, 503) and k < 4: time.sleep(2 ** k * 3); continue
            fail.append((x['t'], e.code, msg))
            if e.code in (401, 402, 403): print('かぎ・おかねの エラーで とめる', e.code, msg); print('おわり', done, '本'); sys.exit(1)
            break
        except Exception as e:
            if k < 4: time.sleep(3); continue
            fail.append((x['t'], 'err', str(e)[:200])); break
    if done and done % 20 == 0: print(done, '本', int(time.time() - t0), 's', flush=True)
print('おわり', done, '本', int(time.time() - t0), 's', 'しっぱい', len(fail), fail[:5])
