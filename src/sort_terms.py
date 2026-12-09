import json,re,unicodedata,pykakasi
k=pykakasi.kakasi()
rows=json.load(open('terms.json'))
FIX={'閾値':'しきいち','自己選択バイアス':'じこせんたくばいあす','優先度':'ゆうせんど','指摘対応':'してきたいおう','IP制限':'あいぴーせいげん','要件定義書':'ようけんていぎしょ','生成AI':'せいせいえーあい','仮想DOM':'かそうどむ','学習データ':'がくしゅうでーた','2進数':'にしんすう','3層アーキテクチャ':'さんそうあーきてくちゃ','中間者攻撃':'ちゅうかんしゃこうげき','動的IPアドレス・固定IPアドレス':'どうてきあいぴーあどれす・こていあいぴーあどれす','パブリックIPv4アドレス':'ぱぶりっくあいぴーぶいふぉーあどれす','特権ID':'とっけんあいでぃー','切り戻し':'きりもどし','死活監視':'しかつかんし','参照系・更新系':'さんしょうけい・こうしんけい','主ボタン':'しゅぼたん','副ボタン':'ふくぼたん','控えめボタン':'ひかえめぼたん','破壊ボタン':'はかいぼたん','入力欄・テキストフィールド':'にゅうりょくらん・てきすとふぃーるど','ラベル（入力欄）':'らべるにゅうりょくらん','パスワード欄':'ぱすわーどらん','日付ピッカー':'ひづけぴっかー','提案カード':'ていあんかーど','通知':'つうち','散布図':'さんぷず','凡例':'はんれい','引用元の表示':'いんようもとのひょうじ','定型文の呼び出し':'ていけいぶんのよびだし','脅威モデリング':'きょういもでりんぐ','多層防御':'たそうぼうぎょ','専用線':'せんようせん','環境変数':'かんきょうへんすう','冪等性':'べきとうせい','推論モデル':'すいろんもでる','温度パラメーター':'おんどぱらめーたー','構造化出力':'こうぞうかしゅつりょく','蒸留':'じょうりゅう','量子化':'りょうしか','匿名化・仮名化':'とくめいか・かめいか','完成の定義':'かんせいのていぎ','ドメイン駆動設計':'どめいんくどうせっけい','イベント駆動アーキテクチャ':'いべんとくどうあーきてくちゃ','ストリーミング応答':'すとりーみんぐおうとう','ジョブ理論':'じょぶりろん','コントラスト比':'こんとらすとひ','ゼロデイ攻撃':'ぜろでいこうげき','サプライチェーン攻撃':'さぷらいちぇーんこうげき','ストリーム処理':'すとりーむしょり','アラート疲れ':'あらーとづかれ'}
def kata2hira(s): return ''.join(chr(ord(c)-0x60) if 'ァ'<=c<='ヶ' else c for c in s)
VOW={}
for row in ['あかさたなはまやらわがざだばぱぁゃ','いきしちにひみりぎじぢびぴぃ','うくすつぬふむゆるぐずづぶぷぅゅっゔ','えけせてねへめれげぜでべぺぇ','おこそとのほもよろをごぞどぼぽぉょ']:
    for c in row: VOW[c]=row[0]
def reading(t):
    if t in FIX: return FIX[t]
    return ''.join(x['hira'] for x in k.convert(t))
def key(r):
    r=re.sub(r'[・\s&/]','',r); out=''
    for c in r:
        if c=='ー' and out: c=VOW.get(out[-1],'')
        out+=c
    small=str.maketrans('ぁぃぅぇぉっゃゅょゎ','あいうえおつやゆよわ')
    base=unicodedata.normalize('NFD',out.translate(small))
    base=''.join(c for c in base if c not in '゙゚')
    return (base,out)
GYO=[('あ','あいうえお'),('か','かきくけこ'),('さ','さしすせそ'),('た','たちつてと'),('な','なにぬねの'),('は','はひふへほ'),('ま','まみむめも'),('や','やゆよ'),('ら','らりるれろ'),('わ','わをん')]
alpha=[];kana=[]
for row in rows:
    t,e,f=row[:3]; ad=row[3] if len(row)>3 else ''
    if re.match(r'[A-Za-z]',t): alpha.append((t,e,f,ad))
    else:
        r=reading(t); kana.append((t,r,e,f,key(r),ad))
alpha.sort(key=lambda x:x[0].upper())
kana.sort(key=lambda x:x[4])
groups={}
for item in kana:
    g=next(n for n,s in GYO if item[4][0][0] in s); groups.setdefault(g,[]).append(item)
amap={}
for t,e,f,ad in alpha: amap.setdefault(t[0].upper(),[]).append((t,e,f,ad))
json.dump({'alpha':amap,'kana':{g:[list(i[:4])+[i[5]] for i in v] for g,v in groups.items()}},open('sorted.json','w'),ensure_ascii=False,indent=1)
print('A-Z',len(alpha),{k:len(v) for k,v in amap.items()})
print({g:len(v) for g,v in groups.items()}, len(kana))
