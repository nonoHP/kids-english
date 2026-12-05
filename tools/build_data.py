# data/ の JSON を index.html の /*CARS*/ と /*HAWKS*/ の あいだに かきこむ。
# つかいかた： python tools/build_data.py
import json, re, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
HTML = ROOT / 'index.html'
HEX = re.compile(r'^#[0-9a-fA-F]{6}$')

# こどもが よめるように：がめんに でる ことばは ひらがな・カタカナに する（2026-12-05）
KANA = [('西九州新幹線', 'にしきゅうしゅう しんかんせん'), ('JR東日本', 'JRひがしにほん'), ('JR西日本', 'JRにしにほん'),
        ('JR東海', 'JRとうかい'), ('JR九州', 'JRきゅうしゅう'), ('JR北海道', 'JRほっかいどう'), ('日本郵便', 'にほんゆうびん'),
        ('郵便集配車', 'ゆうびんの くるま'), ('型消防ポンプ自動車', 'がた しょうぼうしゃ'), ('消防ポンプ自動車', 'しょうぼうしゃ'),
        ('極東開発工業', 'きょくとう'), ('新明和工業', 'しんめいわ'), ('日立建機', 'ひたちけんき'), ('三菱', 'みつびし'),
        ('日野', 'ひの'), ('日産', 'にっさん'), ('自動車', 'じどうしゃ'), ('初代', 'しょだい'), ('日本', 'にほん'),
        ('国鉄', 'こくてつ'), ('小田急', 'おだきゅう'), ('近鉄', 'きんてつ'), ('西武', 'せいぶ'), ('京成', 'けいせい'),
        ('南海', 'なんかい'), ('名鉄', 'めいてつ'), ('級', 'きゅう'), ('系', 'けい'), ('形', 'がた'), ('車', 'しゃ')]
KANJI = re.compile(r'[一-龥々ヶ]')


def kid(t):
    t = str(t or '')
    for a, b in KANA:
        t = t.replace(a, b)
    return t


PREF = {'北海道': 'ほっかいどう', '青森県': 'あおもりけん', '岩手県': 'いわてけん', '宮城県': 'みやぎけん', '秋田県': 'あきたけん',
        '山形県': 'やまがたけん', '福島県': 'ふくしまけん', '茨城県': 'いばらきけん', '栃木県': 'とちぎけん', '群馬県': 'ぐんまけん',
        '埼玉県': 'さいたまけん', '千葉県': 'ちばけん', '東京都': 'とうきょうと', '神奈川県': 'かながわけん', '新潟県': 'にいがたけん',
        '富山県': 'とやまけん', '石川県': 'いしかわけん', '福井県': 'ふくいけん', '山梨県': 'やまなしけん', '長野県': 'ながのけん',
        '岐阜県': 'ぎふけん', '静岡県': 'しずおかけん', '愛知県': 'あいちけん', '三重県': 'みえけん', '滋賀県': 'しがけん',
        '京都府': 'きょうとふ', '大阪府': 'おおさかふ', '兵庫県': 'ひょうごけん', '奈良県': 'ならけん', '和歌山県': 'わかやまけん',
        '鳥取県': 'とっとりけん', '島根県': 'しまねけん', '岡山県': 'おかやまけん', '広島県': 'ひろしまけん', '山口県': 'やまぐちけん',
        '徳島県': 'とくしまけん', '香川県': 'かがわけん', '愛媛県': 'えひめけん', '高知県': 'こうちけん', '福岡県': 'ふくおかけん',
        '佐賀県': 'さがけん', '長崎県': 'ながさきけん', '熊本県': 'くまもとけん', '大分県': 'おおいたけん', '宮崎県': 'みやざきけん',
        '鹿児島県': 'かごしまけん', '沖縄県': 'おきなわけん', 'アメリカ': 'アメリカ', 'キューバ': 'キューバ', '台湾': 'たいわん',
        'ドミニカ': 'ドミニカ', 'ベネズエラ': 'ベネズエラ', 'シンガポール': 'シンガポール', '韓国': 'かんこく', 'メキシコ': 'メキシコ'}
POSK = {'pitcher': 'ピッチャー', 'catcher': 'キャッチャー', 'infielder': 'ないやしゅ', 'outfielder': 'がいやしゅ'}
LR = {'右': 'みぎ', '左': 'ひだり', '両': 'りょうほう'}


def kname(p):
    k = p.get('kana') or ''
    if re.fullmatch(r'[ぁ-ゖー・ ]+', k):     # にほんの せんしゅ：「せい めい」
        return k.replace('・', ' ')
    return p['name'] if not KANJI.search(p['name']) else k   # がいこくの せんしゅは いまの カタカナ


def kfact(p):
    f = p.get('from') or ''
    pl = next((v for a, v in PREF.items() if a in f), '')
    if p['pos_en'] == 'manager':
        return (f'{pl}の しゅっしんで、' if pl else '') + 'いまは ホークスの かんとくだよ。'
    a = (f'{pl}の しゅっしんの ' if pl else (f'せの たかさ {p["height_cm"]}センチの ' if p.get('height_cm') else '')) + POSK.get(p['pos_en'], 'せんしゅ') + 'だよ。'
    th, bt = LR.get(p.get('throws', ''), ''), LR.get(p.get('bats', ''), '')
    if th and bt:
        a += f'{th}で なげて、' + ('みぎでも ひだりでも うてるよ。' if bt == 'りょうほう' else f'{bt}で うつよ。')
    return a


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
        rows.append([cat, kid(name), en, kid(c['maker']), shape, col, c2, x, kid(c.get('fact_ja', '')), c.get('fact_en', '')])
    return rows


def hawk_rows():
    d = json.loads((ROOT / 'data' / 'hawks_2026.json').read_text(encoding='utf-8'))
    return [[p['no'], kname(p), p['en'], p['pos_en'], 1 if p['ikusei'] else 0, p['height_cm'], LR.get(p['throws'], ''),
             LR.get(p['bats'], ''), kfact(p), p['fact_en']] for p in d['players']]


s = HTML.read_text(encoding='utf-8')
vraw = s[s.index('const VRAW=['):s.index('const CARS2=')]
have = [m.lower() for m in re.findall(r"\['[cw]','[^']*','([^']*)'", vraw)]
cars = car_rows(have)
s = put(s, 'CARS', cars)
s = put(s, 'HAWKS', hawk_rows())
a, b = s.index('const VRAW=['), s.index('const CARS2=')
s = s[:a] + kid(s[a:b]) + s[b:]
HTML.write_text(s, encoding='utf-8', newline='\n')
print('cars', len(cars), 'hawks', len(hawk_rows()))
for key in ('CARS', 'HAWKS'):
    m = re.search(r'/\*' + key + r'\*/(.*?)/\*/' + key + r'\*/', s, re.S).group(1)
    left = sorted(set(re.findall(r'[一-龥々ヶ]+', m)))
    print(key, 'のこった かんじ:', left)
