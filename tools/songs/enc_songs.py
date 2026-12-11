# うたの mp3 を パスワードで あんごうか（AES-GCM・PBKDF2-SHA256 60まん かい）→ <repo>/snd/x/<id>.bin（はじめの 12バイト＝iv）
# パスワードは %USERPROFILE%\.config\kids-english\song_password.txt（リポジトリに いれない）。salt は おなじ フォルダの song_salt.txt
# つかいかた: python -I enc_songs.py <out フォルダ> <repo>
import sys,os,glob,base64,json
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives import hashes
src,repo=sys.argv[1],sys.argv[2];ITER=600000
cd=os.path.join(os.path.expanduser('~'),'.config','kids-english')
pw=open(os.path.join(cd,'song_password.txt'),encoding='utf-8').read().strip()
sf=os.path.join(cd,'song_salt.txt')
if os.path.exists(sf):salt=base64.b64decode(open(sf).read().strip())
else:
    salt=os.urandom(16);open(sf,'w').write(base64.b64encode(salt).decode())
key=PBKDF2HMAC(algorithm=hashes.SHA256(),length=32,salt=salt,iterations=ITER).derive(pw.encode())
g=AESGCM(key);od=os.path.join(repo,'snd','x');os.makedirs(od,exist_ok=True)
for f in sorted(glob.glob(os.path.join(src,'*.mp3'))):
    iv=os.urandom(12);ct=g.encrypt(iv,open(f,'rb').read(),None)
    open(os.path.join(od,os.path.basename(f)[:-4]+'.bin'),'wb').write(iv+ct)
iv=os.urandom(12);chk=base64.b64encode(iv+g.encrypt(iv,b'ok',None)).decode()
print(json.dumps({'salt':base64.b64encode(salt).decode(),'iter':ITER,'chk':chk}))
