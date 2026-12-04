# data/ の JSON を index.html の /*CARS*/ と /*HAWKS*/ の あいだに かきこむ。
# つかいかた： python tools/build_data.py
import json, re, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
HTML = ROOT / 'index.html'
HEX = re.compile(r'^#[0-9a-fA-F]{6}$')


def put(s, key, rows):
    js = json.dumps(rows, ensure_ascii=False, separators=(',', ':')).replace('<', '\\u003c')
    pat = re.compile(r'/\*' + key + r'\*/.*?/\*/' + key + r'\*/', re.S)
    assert len(pat.findall(s)) == 1, key
    return pat.sub(lambda m: f'/*{key}*/{js}/*/{key}*/', s)


def car_rows(have_en):
    cars = json.loads((ROOT / 'data' / 'cars_agy.json').read_text(encoding='utf-8'))
    rows, seen = [], set(have_en)
    for c in cars:
        if not c.get('wiki'):          # Wikipedia で たしかめられた くるま だけ
            continue
        en = c['en'].strip()
        if en.lower() in seen:
            continue
        seen.add(en.lower())
        name, kind, b = c['ja'], c['kind'], c.get('batch')
        cat = 'i' if b == 5 else 'o' if b == 7 else 'w' if (b == 6 or kind in ('truck', 'bus', 'work')) else 'c'
        shape, x = c['shape'], None
        EN, mk = en.upper(), c['maker'].upper()
        if kind == 'bus' or 'バス' in name: shape = 'bus'
        elif 'ミキサ' in name or 'MIXER' in EN: shape = 'mixer'
        elif 'ゴミ' in name or 'パッカー' in name or '塵芥' in name or 'PRESS PACK' in EN or 'G-PX' in EN: shape = 'packer'
        elif 'ショベル' in name or '油圧' in name or 'バックホー' in name or re.search(r'\bPC\d|ZAXIS', EN): shape = 'digger'
        elif 'ブルドーザー' in name or re.search(r'\bD\d{2}', EN): shape = 'dozer'
        elif 'フォークリフト' in name or 'L&F' in mk or 'GENEO' in EN: shape = 'fork'
        elif 'はしご' in name or 'ラダー' in name or 'LADDER' in EN: shape = 'ladder'
        elif kind == 'truck': shape = 'truck'
        if 'パトカー' in name or 'パトロール' in name: x = 'police'
        elif '救急' in name: x = 'amb'
        elif '消防' in name or 'ポンプ' in name: x = 'fire'
        elif '郵便' in name: x = 'post'
        elif 'タクシー' in name or 'TAXI' in en.upper(): x = 'taxi'
        col = c['color_hex'] if HEX.match(c.get('color_hex', '')) else '#8a8f96'
        if x == 'police':
            col, c2 = '#161616', '#f4f4f4'
        else:
            c2 = None
        rows.append([cat, name, en, c['maker'], shape, col, c2, x, c.get('fact_ja', ''), c.get('fact_en', '')])
    return rows


def hawk_rows():
    d = json.loads((ROOT / 'data' / 'hawks_2026.json').read_text(encoding='utf-8'))
    return [[p['no'], p['name'], p['en'], p['pos_en'], 1 if p['ikusei'] else 0, p['height_cm'], p['throws'], p['bats'],
             p['fact_ja'], p['fact_en']] for p in d['players']]


s = HTML.read_text(encoding='utf-8')
vraw = s[s.index('const VRAW=['):s.index('const CARS2=')]
have = [m.lower() for m in re.findall(r"\['[cw]','[^']*','([^']*)'", vraw)]
cars = car_rows(have)
s = put(s, 'CARS', cars)
s = put(s, 'HAWKS', hawk_rows())
HTML.write_text(s, encoding='utf-8', newline='\n')
print('cars', len(cars), 'hawks', len(hawk_rows()))
