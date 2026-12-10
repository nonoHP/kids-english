# しゃしん・おとの でどころ（credits.html）を data/photo_credits.json・data/sound_credits.json から つくる
#   python tools/build_credits.py
import json, os, html
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
cr = json.load(open(os.path.join(ROOT, 'data', 'photo_credits.json'), encoding='utf-8'))
rows = []
for c in cr:
    e = lambda k: html.escape(c.get(k) or '')
    lic = f'<a href="{e("licurl")}">{e("license")}</a>' if c.get('licurl') else e('license')
    rows.append(f'<tr><td><img src="img/{e("img")}.webp" alt="" loading="lazy"></td><td>{e("name")}</td><td><a href="{e("page")}">{e("file")}</a></td><td>{e("artist")}</td><td>{lic}</td></tr>')
sp = os.path.join(ROOT, 'data', 'sound_credits.json')
srows = []
for c in (json.load(open(sp, encoding='utf-8')) if os.path.exists(sp) else []):
    e = lambda k: html.escape(c.get(k) or '')
    lic = f'<a href="{e("licurl")}">{e("license")}</a>' if c.get('licurl') else e('license')
    srows.append(f'<tr><td><audio controls preload="none" src="snd/{e("snd")}.mp3"></audio></td><td>{e("name")}</td><td><a href="{e("page")}">{e("file")}</a></td><td>{e("artist")}</td><td>{lic}</td></tr>')
doc = f'''<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>しゃしんの でどころ</title>
<style>body{{font-family:sans-serif;margin:16px;color:#222}}table{{border-collapse:collapse;width:100%}}td,th{{border-bottom:1px solid #ddd;padding:6px;text-align:left;font-size:14px;vertical-align:middle}}img{{width:96px;height:72px;object-fit:cover;border-radius:6px}}</style></head>
<body><h1>しゃしんの でどころ</h1>
<p>のりものの しゃしんは ウィキメディア・コモンズの じゆうに つかえる しゃしんです（ライセンスは それぞれの しゃしんの とおり）。ちいさく したり、きりとったり して つかって います。</p>
<table><tr><th></th><th>なまえ</th><th>ファイル</th><th>さつえい・さくしゃ</th><th>ライセンス</th></tr>
{"".join(rows)}
</table>
<h2>えいごの こえ</h2>
<p>えいごの こえは <a href="https://huggingface.co/hexgrad/Kokoro-82M">Kokoro-82M</a>（hexgrad、Apache License 2.0）で つくりました。</p>
<h2>おとの でどころ</h2>
<p>「おとあそび」の おとは ウィキメディア・コモンズの じゆうに つかえる おとです。さいしょの 4びょうに きって、おおきさを そろえて います。</p>
<table><tr><th></th><th>なまえ</th><th>ファイル</th><th>さくしゃ</th><th>ライセンス</th></tr>
{"".join(srows)}
</table>
<h2>うた・おはなし</h2>
<p>「うた」の うたごえは <a href="https://pixabay.com/music/search/matthewmikemusic/">matthewmikemusic（Mike Cole）</a> さんの きょくで、<a href="https://pixabay.com/service/license-summary/">Pixabay Content License</a> で つかって います（Twinkle, Twinkle／ABC Song／Itsy Bitsy Spider／Mary Had a Little Lamb／This Old Man／Hush, Little Baby（Mockingbird）／All the Pretty Little Horses）。ながさを きって、おおきさを そろえて います。うたの ことばは むかしからの わらべうた（パブリックドメイン）です。「おはなし」は この アプリの ために つくった ものです。</p>
<h2>ゲームの え・こうかおん</h2>
<p>あそびの キャラクター・どうぶつ・さかな・くるま・うちゅう・はいけい（img/k_*）と こうかおん（snd/k_*）は <a href="https://kenney.nl/">Kenney</a> の そざい です（CC0・パブリックドメイン）。つかった パック：Toon Characters 1／Animal Pack Remastered／Fish Pack／Racing Pack／Space Shooter Remastered／Background Elements Remastered／Impact Sounds／Interface Sounds。</p>
</body></html>
'''
open(os.path.join(ROOT, 'credits.html'), 'w', encoding='utf-8', newline='\n').write(doc)
print('でどころ しゃしん', len(rows), 'おと', len(srows))
