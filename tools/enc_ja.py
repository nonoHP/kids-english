# jaud/*.mp3（にほんごの かぞくの こえ）を 1つに まとめて あんごうか → jaud/ja.bin（リポジトリには ja.bin だけ いれる。mp3 は いれない）
# あんごうは うたと おなじ（enc_songs.py と おなじ パスワード・salt）。ほんぶん：[4バイト いち らん の ながさ][いちらん JSON {キー:[はじめ,ながさ]}][mp3 を ならべた もの]、ぜんぶ AES-GCM（iv 12バイトが さきがけ）
#   python tools/enc_ja.py
import os, json, struct, base64, glob
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives import hashes
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
cd = os.path.join(os.path.expanduser('~'), '.config', 'kids-english')
pw = open(os.path.join(cd, 'song_password.txt'), encoding='utf-8').read().strip()
salt = base64.b64decode(open(os.path.join(cd, 'song_salt.txt')).read().strip())
key = PBKDF2HMAC(algorithm=hashes.SHA256(), length=32, salt=salt, iterations=600000).derive(pw.encode())
idx = {}; blob = b''
for f in sorted(glob.glob(os.path.join(R, 'jaud', '*.mp3'))):
    d = open(f, 'rb').read(); idx[os.path.basename(f)[:-4]] = [len(blob), len(d)]; blob += d
ij = json.dumps(idx, separators=(',', ':')).encode()
pt = struct.pack('<I', len(ij)) + ij + blob
iv = os.urandom(12)
open(os.path.join(R, 'jaud', 'ja.bin'), 'wb').write(iv + AESGCM(key).encrypt(iv, pt, None))
print('ja.bin', len(idx), '本', round(len(pt) / 1e6, 1), 'MB')
