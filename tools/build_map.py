# 日本一周の地図を作って index.html の /*MAP*/ に書き込む
#   python tools/build_map.py
# 日本の形：data/japan_ne50.json（Natural Earth 50m・パブリックドメイン）
# 駅の順番：下の PL（しおさい＝ひがしまわり の じゅん。あずさは ぎゃくまわり）
# あいだの マスの えき：data/map_stations.json（ぜんぶ ほんものの えき・みちのえき・こう・くうこう。マスの かずも ここで きまる）
import json, math, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HTML = os.path.join(ROOT, 'index.html')
GEO = os.path.join(ROOT, 'data', 'japan_ne50.json')
DAYS = 365

# なまえ（ひらがな）, いど, けいど, おみやげの えもじ, おみやげの えいご, ここへ くる のりもの（t でんしゃ s しんかんせん c くるま f ふね p ひこうき）, れっしゃの なまえ
PL = [
    ('ふなばし', 35.70, 139.98, '🏠', 'home', 't', ''),
    ('ちば', 35.61, 140.12, '🥜', 'peanuts', 't', 'しおさい'),
    ('さくら', 35.72, 140.22, '🌷', 'tulip', 't', 'しおさい'),
    ('なるとう', 35.60, 140.40, '🍓', 'strawberry', 't', 'しおさい'),
    ('ちょうし', 35.73, 140.83, '🐟', 'fish', 't', 'しおさい'),
    ('かしま', 35.97, 140.64, '⚽', 'soccer', 'c', ''),
    ('みと', 36.37, 140.48, '🫘', 'beans', 'c', ''),
    ('ひたち', 36.59, 140.65, '🌊', 'sea', 't', 'ひたち'),
    ('いわき', 37.05, 140.89, '🌺', 'flower', 't', 'ひたち'),
    ('そうま', 37.80, 140.92, '🐎', 'horse', 't', 'ひたち'),
    ('せんだい', 38.26, 140.88, '🌟', 'star', 't', 'ひたち'),
    ('まつしま', 38.37, 141.06, '🏝️', 'island', 't', ''),
    ('いしのまき', 38.43, 141.30, '🚢', 'ship', 't', ''),
    ('けせんぬま', 38.90, 141.57, '🦈', 'shark', 'c', ''),
    ('いちのせき', 38.93, 141.13, '🍡', 'rice cake', 'c', ''),
    ('ひらいずみ', 38.99, 141.11, '🛕', 'temple', 't', ''),
    ('もりおか', 39.70, 141.15, '🍜', 'noodles', 's', 'はやぶさ'),
    ('みやこ', 39.64, 141.95, '🐚', 'shell', 't', ''),
    ('はちのへ', 40.51, 141.49, '🥘', 'soup', 'c', ''),
    ('あおもり', 40.82, 140.74, '🍎', 'apple', 's', 'はやぶさ'),
    ('きこない', 41.68, 140.43, '🚇', 'tunnel', 's', 'はやぶさ'),
    ('はこだて', 41.77, 140.73, '🦑', 'squid', 't', ''),
    ('とうや', 42.56, 140.76, '🏞️', 'lake', 't', 'ほくと'),
    ('のぼりべつ', 42.45, 141.18, '♨️', 'hot spring', 't', 'ほくと'),
    ('さっぽろ', 43.06, 141.35, '⛄', 'snowman', 't', 'ほくと'),
    ('おたる', 43.19, 141.00, '🎐', 'glass', 't', ''),
    ('あさひかわ', 43.77, 142.36, '🐧', 'penguin', 't', 'ライラック'),
    ('わっかない', 45.42, 141.67, '🦭', 'seal', 't', 'サロベツ'),
    ('あばしり', 44.02, 144.27, '🧊', 'ice', 'c', ''),
    ('しれとこ', 44.07, 145.00, '🐻', 'bear', 'c', ''),
    ('くしろ', 42.98, 144.38, '🐦', 'bird', 'c', ''),
    ('おびひろ', 42.92, 143.20, '🧈', 'butter', 't', 'おおぞら'),
    ('とまこまい', 42.63, 141.60, '🏒', 'ice hockey', 't', 'おおぞら'),
    ('あきた', 39.72, 140.10, '🐕', 'dog', 'f', ''),
    ('おが', 39.88, 139.85, '🎭', 'mask', 'c', ''),
    ('さかた', 38.91, 139.84, '🍚', 'rice', 't', 'いなほ'),
    ('やまがた', 38.25, 140.33, '🍒', 'cherry', 'c', ''),
    ('にいがた', 37.91, 139.04, '🍙', 'rice ball', 'c', ''),
    ('さど', 38.02, 138.37, '🛶', 'boat', 'f', ''),
    ('ながおか', 37.45, 138.85, '🎆', 'fireworks', 'f', ''),
    ('ながの', 36.65, 138.18, '🐒', 'monkey', 't', ''),
    ('まつもと', 36.24, 137.97, '🏔️', 'mountain', 't', 'しなの'),
    ('はくば', 36.70, 137.86, '🎿', 'ski', 't', ''),
    ('いといがわ', 37.04, 137.86, '🪨', 'stone', 't', ''),
    ('とやま', 36.70, 137.21, '🍣', 'sushi', 's', 'はくたか'),
    ('かなざわ', 36.58, 136.65, '✨', 'gold', 's', 'かがやき'),
    ('ふくい', 36.06, 136.22, '🦕', 'dinosaur', 's', 'つるぎ'),
    ('つるが', 35.65, 136.06, '🚂', 'steam train', 's', 'つるぎ'),
    ('まいづる', 35.47, 135.38, '⚓', 'anchor', 'c', ''),
    ('あまのはしだて', 35.57, 135.19, '🌲', 'tree', 't', ''),
    ('きのさき', 35.63, 134.81, '🦀', 'crab', 'c', ''),
    ('とっとり', 35.50, 134.24, '🏜️', 'sand', 't', ''),
    ('よなご', 35.43, 133.33, '🦢', 'swan', 't', 'まつかぜ'),
    ('まつえ', 35.47, 133.05, '🌅', 'sunset', 't', ''),
    ('いずも', 35.36, 132.75, '🐇', 'rabbit', 't', ''),
    ('ひろしま', 34.40, 132.46, '🍁', 'leaf', 'c', ''),
    ('みやじま', 34.30, 132.32, '🦪', 'oyster', 'f', ''),
    ('いわくに', 34.17, 132.22, '🌉', 'bridge', 't', ''),
    ('やまぐち', 34.18, 131.47, '🏮', 'lantern', 't', ''),
    ('はぎ', 34.41, 131.40, '🏺', 'pot', 'c', ''),
    ('しものせき', 33.95, 130.94, '🐡', 'blowfish', 'c', ''),
    ('はかた', 33.59, 130.42, '🍜', 'ramen', 's', 'のぞみ'),
    ('ホークスの ドーム', 33.595, 130.362, '🦅', 'hawk', 'c', ''),
    ('さが', 33.26, 130.30, '🎈', 'balloon', 't', ''),
    ('ながさき', 32.75, 129.87, '🍰', 'cake', 's', 'かもめ'),
    ('くまもと', 32.79, 130.69, '🍉', 'watermelon', 's', 'さくら'),
    ('あそ', 32.88, 131.10, '🌾', 'grass', 'c', ''),
    ('かごしま', 31.58, 130.54, '🍠', 'sweet potato', 'c', ''),
    ('さくらじま', 31.59, 130.66, '🌋', 'volcano', 'f', ''),
    ('なは', 26.21, 127.68, '🏖️', 'beach', 'p', ''),
    ('ちゅらうみ', 26.69, 127.88, '🐋', 'whale', 'c', ''),
    ('みやざき', 31.91, 131.42, '🥭', 'mango', 'p', ''),
    ('べっぷ', 33.28, 131.49, '🥚', 'egg', 't', 'にちりん'),
    ('おおいた', 33.24, 131.61, '🍄', 'mushroom', 't', ''),
    ('やわたはま', 33.46, 132.42, '🍊', 'orange', 'f', ''),
    ('まつやま', 33.84, 132.77, '🚋', 'tram', 't', ''),
    ('いまばり', 34.07, 133.00, '🚲', 'bike', 't', ''),
    ('こうち', 33.56, 133.53, '🌊', 'wave', 'c', ''),
    ('とくしま', 34.07, 134.55, '💃', 'dance', 't', ''),
    ('なると', 34.18, 134.61, '🌀', 'whirlpool', 'c', ''),
    ('たかまつ', 34.34, 134.05, '🍜', 'udon', 't', ''),
    ('くらしき', 34.60, 133.77, '👖', 'jeans', 't', 'マリンライナー'),
    ('おかやま', 34.66, 133.92, '🍑', 'peach', 't', ''),
    ('ひめじ', 34.83, 134.69, '🏯', 'castle', 's', 'のぞみ'),
    ('こうべ', 34.69, 135.20, '🌃', 'night', 't', ''),
    ('こうしえん', 34.72, 135.36, '⚾', 'baseball', 't', ''),
    ('おおさか', 34.70, 135.50, '🐙', 'octopus', 't', ''),
    ('きょうと', 35.01, 135.77, '⛩️', 'shrine', 't', ''),
    ('なら', 34.68, 135.83, '🦌', 'deer', 't', ''),
    ('わかやま', 34.23, 135.17, '🐈', 'cat', 't', ''),
    ('しらはま', 33.68, 135.35, '🐼', 'panda', 't', 'くろしお'),
    ('なちかつうら', 33.63, 135.94, '💧', 'waterfall', 't', 'くろしお'),
    ('いせ', 34.49, 136.71, '🦞', 'lobster', 'c', ''),
    ('すずか', 34.88, 136.58, '🏎️', 'race car', 't', ''),
    ('なごや', 35.17, 136.88, '🍤', 'shrimp', 't', ''),
    ('はままつ', 34.70, 137.73, '🎹', 'piano', 's', 'こだま'),
    ('しずおか', 34.97, 138.39, '🍵', 'tea', 's', 'こだま'),
    ('ふじ', 35.16, 138.68, '🗻', 'Mt. Fuji', 't', ''),
    ('こうふ', 35.66, 138.57, '🍇', 'grapes', 't', 'ふじかわ'),
    ('はちおうじ', 35.66, 139.34, '🐿️', 'squirrel', 't', 'あずさ'),
    ('しんじゅく', 35.69, 139.70, '🏙️', 'building', 't', 'あずさ'),
    ('ふなばし', 35.70, 139.98, '🏠', 'home', 't', 'あずさ'),
]

K = 40.0
CL = math.cos(math.radians(36))


def xy(lat, lon):
    return ((lon - 122.0) * CL * K, (46.0 - lat) * K)


def simplify(pts, eps):
    if len(pts) < 3:
        return pts
    a, b = pts[0], pts[-1]
    dx, dy = b[0] - a[0], b[1] - a[1]
    L = math.hypot(dx, dy) or 1e-9
    i, dm = 0, -1
    for k in range(1, len(pts) - 1):
        p = pts[k]
        d = abs(dy * p[0] - dx * p[1] + b[0] * a[1] - b[1] * a[0]) / L if L > 1e-9 else math.hypot(p[0] - a[0], p[1] - a[1])
        if d > dm:
            i, dm = k, d
    if dm > eps:
        return simplify(pts[:i + 1], eps)[:-1] + simplify(pts[i:], eps)
    return [a, b]


def land_path():
    g = json.load(open(GEO, encoding='utf-8'))
    out = []
    for poly in g['coordinates']:
        ring = [xy(lat, lon) for lon, lat in poly[0]]
        ring = simplify(ring, 0.6)
        if len(ring) < 4:
            continue
        out.append('M' + 'L'.join(f'{x:.1f},{y:.1f}' for x, y in ring) + 'Z')
    return ''.join(out)


ST = json.load(open(os.path.join(ROOT, 'data', 'map_stations.json'), encoding='utf-8'))
KIND_JA = {'e': '{} えき', 'm': 'みちのえき {}', 'k': '{} こう', 'a': '{} くうこう', '': '{}'}
KIND_EN = {'e': '{} Station', 'm': '{} Roadside Station', 'k': '{} Port', 'a': '{} Airport', '': '{}'}


def label(kana, en, kind):
    """マスの なまえ（にほんご）と えいごの ぶん"""
    ja = KIND_JA[kind].format(kana)
    name = KIND_EN[kind].format(en)
    if kind == '':
        sen = f'Now we are at {name}.' if name.startswith('the ') else f'Now we are in {name}.'
    else:
        sen = f'Now we are at {name}.'
    return [ja, sen]


def route():
    """マスの いち：くぎりの あいだは data/map_stations.json の ほんものの えき（いど・けいど）"""
    n = len(PL)
    seg = ST['seg']
    assert len(seg) == n - 1, (len(seg), n)
    assert n + sum(len(x) for x in seg) == DAYS, n + sum(len(x) for x in seg)
    def maj(p):
        m = ST['major'][p[0]]
        return label(p[0], m['en'], m['kind'])
    stops = [[*map(lambda v: round(v, 1), xy(PL[0][1], PL[0][2])), 0]]
    names = [maj(PL[0])]
    for i in range(1, n):
        for kana, en, kind, title, lat, lon in seg[i - 1]:
            x, y = xy(lat, lon)
            stops.append([round(x, 1), round(y, 1), -1])
            names.append(label(kana, en, kind))
        x2, y2 = xy(PL[i][1], PL[i][2])
        stops.append([round(x2, 1), round(y2, 1), i])
        names.append(maj(PL[i]))
    assert len(stops) == DAYS, len(stops)
    return stops, names


def main():
    land = land_path()
    st, nm = route()
    pl = [[p[0], p[3], p[4], p[5], p[6]] for p in PL]
    js = ('const JLAND=' + json.dumps(land) + ';\nconst JPL=' + json.dumps(pl, ensure_ascii=False) +
          ';\nconst JST=' + json.dumps(st, separators=(',', ':')) +
          ';\nconst JNM=' + json.dumps(nm, ensure_ascii=False, separators=(',', ':')) + ';\n')
    s = open(HTML, encoding='utf-8').read()
    s2, n = re.subn(r'/\*MAP\*/.*?/\*MAPEND\*/', lambda m: '/*MAP*/' + js + '/*MAPEND*/', s, flags=re.S)
    assert n == 1, 'index.html に /*MAP*/…/*MAPEND*/ が ない'
    open(HTML, 'w', encoding='utf-8', newline='\n').write(s2)
    print('えき', len(PL), 'マス', len(st), 'りく', len(land), 'もじ')


if __name__ == '__main__':
    main()
