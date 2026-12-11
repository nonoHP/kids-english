# 275きょくの サイト（私用）の うた 18きょく：きりだし・おおきさ・ひからせる じこく
# つかいかた: python -I mksongs2.py <nrc フォルダ>
# segs＝[(はじめ,おわり),…]（もとの じこく）。q＝[(ぎょう, もとの じこく)]
import sys,json,os,subprocess
sys.stdout.reconfigure(encoding='utf-8')
D=sys.argv[1];OUT=os.path.join(D,'out');os.makedirs(OUT,exist_ok=True)
S=[
 dict(id='head',f='head-shoulders-knees-and-toes',t='Head, Shoulders, Knees and Toes',ja='あたま、かた、ひざ、つまさき',segs=[(0.8,43.8)],
  l=[["Head, shoulders, knees and toes, knees and toes.","あたま、かた、ひざ、つまさき。","🙆"],["Eyes and ears and mouth and nose.","め、みみ、くち、はな。","👀"],["A little bit faster!","すこし はやく！","💨"]],
  q=[(0,1.3),(0,5.6),(0,9.7),(1,13.9),(0,18.7),(2,23.6),(0,26.7),(0,30.6),(1,34.6),(0,38.8)]),
 dict(id='happy',f='if-youre-happy-and-you-know-it',t="If You're Happy and You Know It",ja='しあわせなら てを たたこう',segs=[(3.0,53.3)],
  l=[["If you're happy and you know it, clap your hands.","しあわせなら てを たたこう。","👏"],["If you're happy and you know it, stamp your feet.","しあわせなら あしを ならそう。","🦶"],["If you're happy and you know it, and you really want to show it,","しあわせなら みんなに みせようよ、","😊"],["Clap your hands, stamp your feet.","てを たたいて、あしを ならそう。","🙌"],["If you're happy and you know it, slap your knees.","しあわせなら ひざを たたこう。","🦵"],["Clap your hands, stamp your feet, and slap your knees.","てを たたいて、あしを ならして、ひざを たたこう。","🎉"]],
  q=[(0,3.7),(0,7.2),(2,11.5),(0,15.8),(3,20.8),(1,24.7),(3,27.6),(2,29.4),(1,33.4),(3,36.2),(4,38.2),(5,41.2),(4,43.9),(5,46.8),(2,49.4)]),
 dict(id='clap',f='clap-your-hands-together',t='Clap Your Hands Together',ja='てを たたこう',segs=[(3.3,40.4)],
  l=[["Clap your hands together, clap together,","てを いっしょに たたこう、","👏"],["Clap your hands together, clap, clap, clap!","てを たたこう、パン パン パン！","🙌"],["This way, clap, clap, that way, clap, clap,","こっちで パンパン、あっちで パンパン、","👈"],["Clap, clap, all the day, clap, clap, clap!","いちにちじゅう パン パン パン！","☀️"]],
  q=[(0,4.0),(1,7.9),(2,12.7),(3,15.9),(0,23.8),(1,27.6),(2,32.5),(3,35.6)]),
 dict(id='bus',f='the-wheels-on-the-bus',t='The Wheels on the Bus',ja='バスの タイヤ',segs=[(15.8,60.0)],
  l=[["The wheels on the bus go round and round,","バスの タイヤは くるくる まわる、","🚌"],["The wipers on the bus go swish, swish, swish,","ワイパーは シュッ シュッ シュッ、","🌧️"],["All day long!","いちにちじゅう！","☀️"],["The door on the bus goes open and shut,","ドアは あいたり しまったり、","🚪"],["The horn on the bus goes beep, beep, beep,","クラクションは ビッ ビッ ビッ、","📯"]],
  q=[(0,16.7),(0,22.6),(1,27.8),(2,36.5),(3,38.8),(3,44.6),(4,49.4),(4,55.4)]),
 dict(id='onetwo',f='one-two-three-four-five',t='One, Two, Three, Four, Five',ja='1、2、3、4、5',segs=[(4.9,50.3)],
  l=[["One, two, three, four, five,","1、2、3、4、5、","🖐️"],["Once I caught a fish alive.","さかなを つかまえたよ。","🐟"],["Six, seven, eight, nine, ten,","6、7、8、9、10、","🔟"],["Then I threw it back again.","でも また かえしたよ。","🌊"],["Why did you let it go?","どうして にがしたの？","❓"],["Because it bit my finger so.","ゆびを かまれたから。","😣"],["Which finger did it bite?","どの ゆびを かまれたの？","☝️"],["This little finger on my right.","みぎての この こゆび。","🤙"]],
  q=[(0,5.6),(1,7.9),(2,10.2),(3,12.5),(4,14.8),(5,17.4),(6,19.0),(7,22.1),(0,28.7),(1,31.0),(2,33.3),(3,35.6),(4,37.9),(5,40.5),(6,42.1),(7,45.1)]),
 dict(id='ducks',f='five-little-ducks-went-swimming-one-day',t='Five Little Ducks',ja='5わの こがも',segs=[(9.7,41.6)],
  l=[["Five little ducks went swimming one day,","5わの こがもが およぎに いったよ、","🦆"],["Over the hill and far away.","おかを こえて とおくへ。","⛰️"],["Mother duck said, \"Quack, quack, quack, quack!\"","おかあさんが「ガー ガー ガー ガー！」","🦢"],["But only four little ducks came back.","でも かえってきたのは 4わだけ。","4️⃣"],["Four little ducks went swimming one day,","4わの こがもが およぎに いったよ、","🐤"],["But only three little ducks came back.","でも かえってきたのは 3わだけ。","3️⃣"],["Three little ducks went swimming one day,","3わの こがもが およぎに いったよ、","🐣"],["But only two little ducks came back.","でも かえってきたのは 2わだけ。","2️⃣"]],
  q=[(0,10.4),(1,13.6),(2,16.2),(3,18.5),(4,21.3),(1,23.9),(2,26.5),(5,28.5),(6,31.4),(1,34.0),(2,36.8),(7,38.9)]),
 dict(id='tenbed',f='there-were-ten-in-a-bed',t='Ten in the Bed',ja='ベッドに 10にん',segs=[(0.0,43.0)],
  l=[["There were ten in the bed and the little one said, \"Roll over! Roll over!\"","ベッドに 10にん。ちいさな こが「ころがって！」","🛏️"],["So they all rolled over and one fell out.","みんな ころがって、ひとり おちたよ。","💥"],["There were nine in the bed…","ベッドに 9にん…","9️⃣"],["There were eight in the bed…","ベッドに 8にん…","8️⃣"],["There were seven in the bed…","ベッドに 7にん…","7️⃣"],["There were six in the bed…","ベッドに 6にん…","6️⃣"],["There were five in the bed…","ベッドに 5にん…","5️⃣"]],
  q=[(0,0.0),(1,4.9),(2,7.5),(1,12.1),(3,14.7),(1,19.2),(4,21.8),(1,26.3),(5,28.9),(1,33.5),(6,36.0),(1,40.6)]),
 dict(id='oldman2',f='this-old-man',t='This Old Man',ja='このおじいさん',segs=[(8.0,50.8)],
  l=[["This old man, he played one,","おじいさんが 1つ ならしたよ、","1️⃣"],["He played knick-knack on my thumb,","ぼくの おやゆびで トントン、","👍"],["With a knick-knack, paddywhack, give a dog a bone,","トントン パチパチ、いぬに ほねを あげて、","🦴"],["This old man came rolling home.","おじいさんは ころころ おうちへ かえったよ。","🏠"],["This old man, he played two,","おじいさんが 2つ ならしたよ、","2️⃣"],["He played knick-knack on my shoe,","ぼくの くつで トントン、","👟"],["This old man, he played three, he played knick-knack on my knee,","3つ ならしたよ、ぼくの ひざで トントン、","3️⃣"],["This old man, he played four, he played knick-knack on the floor,","4つ ならしたよ、ゆかで トントン、","4️⃣"],["This old man, he played five, he played knick-knack on my hive,","5つ ならしたよ、はちの すで トントン、","5️⃣"]],
  q=[(0,8.7),(1,11.0),(2,13.0),(3,15.2),(4,17.2),(5,19.4),(2,21.4),(3,23.6),(6,25.7),(2,29.8),(3,32.0),(7,34.0),(2,38.2),(3,40.4),(8,42.4),(2,46.6),(3,48.7)]),
 dict(id='bingo',f='b-i-n-g-o',t='BINGO',ja='ビンゴ',segs=[(8.2,50.0)],
  l=[["There was a farmer had a dog, and Bingo was his name-o.","のうかの おじさんの いぬ、なまえは ビンゴ。","🐶"],["B-I-N-G-O! B-I-N-G-O! B-I-N-G-O!","ビー アイ エヌ ジー オー！","🔤"],["And Bingo was his name-o.","なまえは ビンゴ。","🏷️"],["(clap)-I-N-G-O!","（パン）アイ エヌ ジー オー！","👏"],["(clap)-(clap)-N-G-O!","（パン パン）エヌ ジー オー！","🙌"]],
  q=[(0,8.9),(1,14.0),(2,21.2),(0,23.0),(3,27.6),(2,34.7),(0,36.5),(4,41.1),(2,48.2)]),
 dict(id='baa',f='baa-baa-black-sheep',t='Baa, Baa, Black Sheep',ja='メェメェ くろひつじ',segs=[(2.3,14.7),(31.9,45.3)],
  l=[["Baa, baa, black sheep, have you any wool?","メェメェ くろひつじ、けいとは ある？","🐑"],["Yes sir, yes sir, three bags full.","はい、はい、ふくろ 3つ ぶん。","👜"],["One for the master, one for the dame,","1つは だんなさまに、1つは おくさまに、","👨"],["One for the little boy who lives down the lane.","1つは みちの さきに すむ おとこのこに。","👦"]],
  q=[(0,2.9),(1,6.4),(2,8.8),(3,11.8),(0,32.6),(1,36.1),(2,38.5),(3,41.5)]),
 dict(id='mary2',f='mary-had-a-little-lamb',t='Mary Had a Little Lamb',ja='メリーさんの ひつじ',segs=[(9.6,51.9)],
  l=[["Mary had a little lamb, little lamb, little lamb.","メリーさんの ひつじ、ひつじ、ひつじ。","🐑"],["Mary had a little lamb, its fleece was white as snow.","メリーさんの ひつじは ゆきのように まっしろ。","❄️"],["And everywhere that Mary went, Mary went, Mary went,","メリーさんが どこへ いっても、","👧"],["Everywhere that Mary went, the lamb was sure to go.","ひつじは かならず ついていくよ。","🐾"],["It followed her to school one day, school one day, school one day,","ある日 がっこうまで ついてきたよ、","🏫"],["It followed her to school one day, which was against the rules.","がっこうに ついてきちゃ だめなのに。","🚫"]],
  q=[(0,10.3),(1,18.6),(2,27.2),(3,35.1),(4,42.6),(5,47.8)]),
 dict(id='incy',f='incy-wincy-spider',t='Incy Wincy Spider',ja='ちいさな くも',segs=[(17.8,58.5)],
  l=[["Incy Wincy spider went up the water spout.","ちいさな くもが あまどいを のぼったよ。","🕷️"],["Down came the rain and washed the spider out.","あめが ふって、くもは ながされちゃった。","🌧️"],["Out came the sun and dried up all the rain,","おひさまが でて、あめが かわいたよ、","☀️"],["And Incy Wincy spider went up the spout again.","ちいさな くもは また のぼったよ。","🕸️"]],
  q=[(0,18.6),(1,23.2),(2,26.8),(3,30.7),(0,40.7),(1,45.0),(2,48.9),(3,52.9)]),
 dict(id='bear',f='the-bear-went-over-the-mountain',t='The Bear Went Over the Mountain',ja='くまが やまを こえたよ',segs=[(7.6,67.5)],
  l=[["The bear went over the mountain,","くまが やまを こえたよ、","🐻"],["To see what he could see.","なにが みえるか みるために。","👀"],["And all that he could see,","そして みえたのは、","🔭"],["Was the other side of the mountain,","やまの むこうがわ、","⛰️"],["Was all that he could see.","みえたのは それだけ。","😊"]],
  q=[(0,8.3),(1,14.3),(2,17.8),(3,23.5),(4,29.7),(0,40.7),(1,46.8),(2,50.0),(3,55.7),(4,62.1)]),
 dict(id='hickory',f='hickory-dickory-dock',t='Hickory Dickory Dock',ja='チクタク とけい',segs=[(8.8,56.8)],
  l=[["Hickory, dickory, dock,","ヒッコリー ディッコリー ドック、","🐭"],["The mouse ran up the clock.","ねずみが とけいを かけのぼったよ。","🕰️"],["The clock struck one, the mouse ran down,","とけいが 1じを うって、ねずみは おりたよ、","1️⃣"],["Hickory, dickory, dock.","ヒッコリー ディッコリー ドック。","⏰"]],
  q=[(0,9.5),(1,11.1),(2,13.7),(3,16.1),(0,21.7),(1,23.4),(2,35.6),(3,40.6),(1,42.2),(2,47.9),(3,50.7),(1,51.9)]),
 dict(id='twinkle2',f='twinkle-twinkle-little-star',t='Twinkle, Twinkle, Little Star',ja='きらきら ぼし',segs=[(5.5,45.0)],
  l=[["Twinkle, twinkle, little star,","きらきら ひかる ちいさな ほし、","⭐"],["How I wonder what you are!","あなたは なにかな？","✨"],["Up above the world so high,","せかいの ずっと うえの ほうで、","🌍"],["Like a diamond in the sky.","そらの ダイヤモンドみたい。","💎"]],
  q=[(0,6.2),(1,11.7),(2,17.8),(3,23.2),(0,28.9),(1,34.3)]),
 dict(id='humpty',f='humpty-dumpty',t='Humpty Dumpty',ja='ハンプティ ダンプティ',segs=[(10.8,62.5)],
  l=[["Humpty Dumpty sat on a wall,","ハンプティ ダンプティ、かべに すわった、","🥚"],["Humpty Dumpty had a great fall.","ハンプティ ダンプティ、どすんと おちた。","💥"],["All the king's horses and all the king's men","おうさまの うまも けらいも みんなで","🐴"],["Couldn't put Humpty together again.","もとに もどせなかったよ。","😢"]],
  q=[(0,11.5),(1,14.1),(2,16.7),(3,19.5),(0,30.0),(1,32.4),(2,35.0),(3,37.8),(0,50.9),(1,53.5),(2,55.9),(3,58.9)]),
 dict(id='muffin',f='the-muffin-man',t='The Muffin Man',ja='マフィンやさん',segs=[(0.0,49.5)],
  l=[["Do you know the muffin man, the muffin man, the muffin man?","マフィンやさんを しってる？","🧁"],["Do you know the man who sells his muffins on the street?","とおりで マフィンを うる ひとを しってる？","🛒"],["His muffins are such a treat!","マフィンは とっても おいしいよ！","😋"],["Oh yes, I know the muffin man, the muffin man, the muffin man.","うん、マフィンやさんを しってるよ。","🙋"],["He lives on Drury Lane.","ドルリー・レーンに すんでるよ。","🏠"]],
  q=[(0,0.0),(1,6.4),(0,12.7),(2,21.6),(3,23.7),(4,33.3),(3,36.4),(4,45.3)]),
 dict(id='buns',f='hot-cross-buns',t='Hot Cross Buns',ja='ホットクロスバン',segs=[(4.3,56.0)],
  l=[["Hot cross buns! Hot cross buns!","ホットクロスバン！ ホットクロスバン！","🥯"],["One a penny, two a penny, hot cross buns!","1こ 1ペニー、2こ 1ペニー、ホットクロスバン！","🪙"],["If you have no daughters, give them to your sons.","むすめが いなければ むすこに あげて。","👦"],["Smiling girls, rosy boys,","にこにこ おんなのこ、ほっぺの あかい おとこのこ、","😊"],["Come and buy my little toys.","わたしの おもちゃを かいに おいで。","🧸"],["Monkeys made of gingerbread,","ジンジャーブレッドの おさるさん、","🐒"],["Sugar horses painted red.","あかく ぬった おさとうの おうまさん。","🐴"]],
  q=[(0,5.0),(1,10.9),(2,16.3),(1,21.5),(3,31.2),(4,34.2),(5,36.8),(6,39.5),(3,42.2),(4,45.2),(5,47.7),(6,50.5)]),
]
out=[]
for s in S:
    src=os.path.join(D,'raw',s['f']+'.mp3');segs=s['segs'];fd=1.5;cf=.15
    # もとの じこく → きりだした あとの じこく
    def mp(t):
        acc=0
        for a,b in segs:
            if a<=t<b:return acc+(t-a)
            acc+=b-a
        return None
    qq=[]
    for li,t in s['q']:
        m=mp(t)
        if m is None:print('はんいがい',s['id'],li,t);continue
        qq.append([li,round(max(0,m-.25),2)])
    dur=round(sum(b-a for a,b in segs),2)
    parts=[];fl=[]
    for i,(a,b) in enumerate(segs):
        fl.append(f"[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS"+(f",afade=t=in:d={cf},afade=t=out:st={b-a-cf}:d={cf}" if len(segs)>1 else '')+f"[p{i}]");parts.append(f"[p{i}]")
    fl.append(''.join(parts)+f"concat=n={len(segs)}:v=0:a=1,afade=t=out:st={dur-fd}:d={fd},loudnorm=I=-17:TP=-1.5:LRA=11[o]")
    o=os.path.join(OUT,s['id']+'.mp3')
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',src,'-filter_complex',';'.join(fl),'-map','[o]','-ac','1','-ar','44100','-b:a','80k',o],check=True)
    assert all(0<=x[0]<len(s['l']) for x in qq)
    assert len({x[0] for x in qq})==len(s['l']),('つかわない ぎょう',s['id'])
    out.append(dict(id=s['id'],t=s['t'],ja=s['ja'],l=s['l'],q=qq,d=dur,x=1))
    print(s['id'],dur,'s',os.path.getsize(o)//1024,'KB',len(qq))
json.dump(out,open(os.path.join(D,'songs2_def.json'),'w',encoding='utf-8'),ensure_ascii=False)
print('きょく',len(out))
