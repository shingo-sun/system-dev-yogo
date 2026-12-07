#!/usr/bin/env python3
"""世界一わかりやすい システム開発の用語 ― 本全体（紙面A5ビューア＋スマホ表示）を1つのHTMLに組む。
入力: sorted.json（並べ替え済みの語の一覧）、body/body_*.txt（本文の原稿）
使い方: python3 build_book.py sorted.json body_dir out.html
"""
import html, json, sys, pathlib, re, glob

SRC, BODY_DIR, OUT = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2]), pathlib.Path(sys.argv[3])
# 読み上げ音声（任意）: AUDIO_INDEX=id→ファイル名の表、AUDIO_DIR=MP3のフォルダ、EMBED=1 なら音声をHTMLに埋め込む
import os, base64
AUDIO_INDEX = os.environ.get("AUDIO_INDEX"); AUDIO_DIR = os.environ.get("AUDIO_DIR"); EMBED = os.environ.get("EMBED") == "1"
d = json.loads(SRC.read_text(encoding="utf-8"))
e = html.escape

TITLE, SUB = "世界一わかりやすい システム開発の用語", "企画から運用・AIまで"
AUTHOR = "アルファ・ナレッジ"
COLORS = [("#3b6e8f", "#e8f0f5"), ("#c0664c", "#f8ebe6"), ("#6b7fb5", "#eceff7"), ("#6f9a5c", "#ebf2e7")]
GRAY = ("#5a6475", "#eeeff2")
FIELDS = ["全体像", "企画・要件定義", "設計", "実装", "テスト", "運用・保守", "データベース",
          "ネットワーク・Web", "クラウド・インフラ", "セキュリティ", "PM・契約", "AI・データ", "UI・UXデザイン"]
NAMES = {"あ": "あ行", "か": "か行", "さ": "さ行", "た": "た行", "な": "な行", "は": "は行",
         "ま": "ま行", "や": "や行", "ら": "ら行", "わ": "わ行"}

# ---- 本文の原稿を読む --------------------------------------------------------
body = {}
for f in sorted(BODY_DIR.glob("body_*.txt")):
    for line in f.read_text(encoding="utf-8").splitlines():
        if not line or line.startswith("#"):
            continue
        t, yomi, one, detail, rels, note = line.split("|")
        body[t] = dict(yomi=yomi, one=one, detail=detail, note=note,
                       rels=[r.strip() for r in rels.split("、") if r.strip()])

# ---- 使う場面（どの開発で使う語か、1文）：body/usage_*.txt に「語|文」 ----
USE = {}
for f in sorted(BODY_DIR.glob("usage_*.txt")):
    for line in f.read_text(encoding="utf-8").splitlines():
        if line.strip() and not line.startswith("#"):
            k, v = line.split("|", 1); USE[k] = v
# ---- 語の一覧（並び順どおり）とグループ -----------------------------------------
groups, terms = [], []
def add_group(tab, name, en, items):
    gi = len(groups)
    groups.append(dict(tab=tab, name=name, en=en, color=COLORS[gi % 4], ids=[]))
    for t, r, en_, f, ad in items:
        b = body[t]
        has_kanji = bool(re.search(r"[一-鿿]", t))
        yomi = b["yomi"] or (r if has_kanji else "")
        tid = f"t{len(terms)}"
        terms.append(dict(id=tid, t=t, yomi=yomi, en=en_, f=f, ad=ad, g=gi, use=USE.get(t, ""), **{k: b[k] for k in ("one", "detail", "note", "rels")}))
        groups[gi]["ids"].append(tid)
add_group("A–Z", "アルファベット", "English & Abbreviations",
          [(t, "", en, f, ad) for v in d["alpha"].values() for (t, en, f, ad) in v])
for g, v in d["kana"].items():
    add_group(g, NAMES[g], "", [tuple(x) for x in v])
by_name = {x["t"]: x for x in terms}
for x in terms:
    for r in x["rels"]:
        assert r in by_name, (x["t"], r)
N = len(terms)

# ---- 紙面のブロック（#flow に並べ、JSでページに流す） ------------------------------
B = []   # (html)
def blk(h): B.append(h)

def pgref(ref):   # ページ番号の入る場所（あとでJSが埋める）
    return f'<span class="pg" data-ref="{ref}"></span>'

# 扉
blk(f'''<div class="b fixed" data-kind="title"><div class="ttl">
<p class="ser">世界一わかりやすい</p><h1>システム開発の<br>用語</h1><p class="sub">{e(SUB)}　{N}語</p>
<div class="bar3"><i style="background:{COLORS[0][0]}"></i><i style="background:{COLORS[1][0]}"></i><i style="background:{COLORS[2][0]}"></i><i style="background:{COLORS[3][0]}"></i></div>
<p class="au">{e(AUTHOR)}</p></div></div>''')

# 目次
blk(f'''<div class="b brk" data-kind="toc" id="s-toc"><div class="toc-head"><p class="en">CONTENTS</p><h1>目次</h1>
<p class="bk">{e(TITLE)}　{e(SUB)} {N}語</p><hr></div><div class="lg-slot"></div></div>''')
for sid, label in [("s-hajime", "はじめに"), ("s-hiki", "この本の引き方"), ("s-map", f"工程マップ - {N}語が開発のどこで出てくるか")]:
    blk(f'<div class="b it fx" data-kind="toc" data-go="{sid}"><span class="tt">{e(label)}</span><span class="ld"></span>{pgref(sid)}</div>')
for gi, g in enumerate(groups):
    c, tint = g["color"]
    blk(f'<div class="b it ch" data-kind="toc" data-go="g{gi}" style="--ch:{c};--tint:{tint}"><span class="cn">{e(g["tab"])}</span>'
        f'<span class="ct"><b>{e(g["name"])}</b><i>{len(g["ids"])}語{("　" + e(g["en"])) if g["en"] else ""}</i></span>{pgref(f"g{gi}")}</div>')
    blk(f'<div class="b terms" data-kind="toc" style="--ch:{c}" data-ids="{" ".join(g["ids"])}"></div>')
for sid, label in [("s-index", "分野別索引"), ("s-owari", "おわりに"), ("s-oku", "奥付・お問い合わせ")]:
    blk(f'<div class="b it fx" data-kind="toc" data-go="{sid}"><span class="tt">{e(label)}</span><span class="ld"></span>{pgref(sid)}</div>')

# はじめに
HAJIME = [
 "会議で「それは非機能要件ですね」「準委任なので…」「ステージングで確認します」と言われて、うなずきながら意味が分からなかった経験はないでしょうか。",
 "システム開発の現場では、工程、技術、契約、運用、そしてAIまで、たくさんの言葉が飛び交います。この本は、その中から現場でよく出てくる言葉を選び、1語ずつ短く説明した用語集です。",
 "読者として、2種類の方を考えました。1つは、発注する側、企画、営業、管理職など、開発者と話す立場の方です。もう1つは、新人のエンジニアや学生の方です。そこで各語は、仕組みや使い方まで、短い文で説明しました。",
 "どの語にも英語の呼び方を添えました。海外のチームや英語の資料に出会ったときにも使えるようにするためです。",
 "言葉は、つながりの中で覚えると忘れにくくなります。各語の終わりにある「関連語」をたどって、となりの言葉も読んでみてください。",
]
blk('<div class="b brk sec-h" data-kind="front" id="s-hajime"><p class="en">PREFACE</p><h2>はじめに</h2></div>')
for p in HAJIME:
    blk(f'<div class="b para" data-kind="front"><p>{e(p)}</p></div>')
blk(f'<div class="b para sig" data-kind="front"><p>{e(AUTHOR)}</p></div>')

# この本の引き方
blk('<div class="b brk sec-h" data-kind="front" id="s-hiki"><p class="en">HOW TO USE</p><h2>この本の引き方</h2></div>')
blk('''<div class="b para" data-kind="front"><h3>語の並び</h3><ul>
<li>前半は、英字で始まる語（略語など）を<b>アルファベット順</b>に、後半は、かなや漢字で始まる語を<b>五十音順</b>に並べています。</li>
<li>五十音順では、清音を濁音・半濁音より先にし、長音（ー）は直前の母音として並べています。「・」は無視します。</li>
<li>「IPアドレス」「ER図」のように英字で始まる語は、前半のアルファベットの側にあります。</li>
<li>ページの端の色のつまみで、A–Z、あ行、か行……の位置が分かります。ページの上には、そのページの最初と最後の語を示しています。</li></ul></div>''')
sample = by_name["認証"]
blk(f'''<div class="b para" data-kind="front"><h3>1語の読み方</h3>
<div class="anat"><div class="ent" style="--ch:{groups[sample['g']]['color'][0]};--tint:{groups[sample['g']]['color'][1]}">
<div class="eh"><span class="et">認証</span><span class="ey">にんしょう</span><span class="ef">セキュリティ</span></div>
<div class="ee">Authentication</div>
<div class="ed">相手が本人であることを確かめること。パスワード、スマホへの確認コード、指紋や顔などで確かめる。……</div>
<div class="er">→ 認可・多要素認証……</div></div>
<ol class="callout"><li><b>見出し語</b>と読み（漢字の語・英字の語）</li><li><b>分野</b>：13分野のどれに入る語か。巻末の分野別索引で、分野ごとにも引けます</li>
<li><b>英語</b>の呼び方と、略語の元の形</li><li><b>説明</b>：意味、仕組み、使い方</li><li><b>関連語</b>：あわせて読みたい語と、そのページ</li></ol></div>
<p class="note">※ 製品名・事業者名は、説明のための2026年11月時点の例です。順不同で、推奨するものではありません。</p></div>''')
blk('''<div class="b para" data-kind="front"><h3>画面で読むとき（HTML版）</h3><ul>
<li>目次や関連語の語をタップすると、そのページへ移ります。</li>
<li>スマホでは、各語を何回読んだかを「まだ → 1回目 → … → 5回目」と記録できます。読み上げるたびに1回ずつ増え、ボタンを押しても増やせます。紙面の □ は読んだ印です。記録はお使いのブラウザに保存され、「バックアップ」で書き出せます（印刷とPDFには出ません）。</li><li>スマホの下のタブの「思い出す」では、語の名前だけを見て意味を思い出す練習ができます。「違いを比べる」では、取り違えやすい語の組を並べて読めます。</li>
<li>スマホでは、画面に合わせた一覧の表示になり、検索や分野での絞り込みができます。</li>
<li>新しく追加した語は、追加から1週間、<span class="newmk">赤字</span><span class="nw">NEW</span> で示します。</li></ul></div>''')

# 工程マップ
cnt = {f: [x for x in terms if x["f"] == f] for f in FIELDS}
def mapbox(f, cls=""):
    xs = cnt[f]
    sample = "・".join(x["t"] for x in xs[:4])
    return (f'<div class="mb {cls}" data-go="f{FIELDS.index(f)}"><b>{e(f)}</b><span class="mc">{len(xs)}語</span>'
            f'<span class="ms">{e(sample)} ほか</span><span class="mp">→ {pgref("f" + str(FIELDS.index(f)))}</span></div>')
blk('<div class="b brk sec-h" data-kind="front" id="s-map"><p class="en">PROCESS MAP</p><h2>工程マップ</h2></div>')
blk(f'''<div class="b para" data-kind="front"><p>{N}語を13の分野に分け、開発の流れの中に置きました。いちばん上が全体像、2段目が工程の流れ、3段目がそれを支える技術、いちばん下が全体を通して関わる分野です。箱をタップすると、分野別索引へ移ります。</p></div>''')
blk(f'''<div class="b" data-kind="front"><div class="map">
<div class="mrow top">{mapbox("全体像", "wide")}</div>
<div class="mrow flow">{mapbox("企画・要件定義")}<i class="ar"></i>{mapbox("設計")}<i class="ar"></i>{mapbox("実装")}<i class="ar"></i>{mapbox("テスト")}<i class="ar"></i>{mapbox("運用・保守")}</div>
<div class="mlabel">支える技術</div>
<div class="mrow tech">{mapbox("データベース")}{mapbox("ネットワーク・Web")}{mapbox("クラウド・インフラ")}{mapbox("セキュリティ")}</div>
<div class="mlabel">全体を通して</div>
<div class="mrow side">{mapbox("UI・UXデザイン")}{mapbox("PM・契約")}{mapbox("AI・データ")}</div>
</div></div>''')

# 本文
import diagrams
def dg_html(x):
    sp = diagrams.spec(x['t'], x['rels'])
    return f'<span class="dg" data-dg="{e(sp)}"></span>' if sp else ''
def entry_html(x):
    c, tint = groups[x["g"]]["color"]
    rels = "".join(f'<a class="rl" data-go="{by_name[r]["id"]}">{e(r)}<small>{pgref(by_name[r]["id"])}</small></a>' for r in x["rels"])
    note = f'<div class="en2">※ {e(x["note"])}</div>' if x["note"] else ""
    return (f'<div class="b ent" data-kind="body" data-g="{x["g"]}" id="{x["id"]}" data-t="{e(x["t"])}" data-ad="{x["ad"]}" style="--ch:{c};--tint:{tint}">'
            f'<div class="eh"><button class="ck" data-ck="{e(x["t"])}" aria-label="読んだ"></button><span class="et">{e(x["t"])}</span>'
            f'{("<span class=ey>" + e(x["yomi"]) + "</span>") if x["yomi"] else ""}<span class="nw nwx">NEW</span><span class="ef">{e(x["f"])}</span></div>'
            f'<div class="ee">{e(x["en"])}</div>'
            f'<div class="ed">{dg_html(x)}{e(x["one"])}{e(x["detail"])}</div>'
            f'{("<div class=eu><b>使う場面</b>" + e(x["use"]) + "</div>") if x["use"] else ""}'
            f'<div class="er">→ {rels}</div>{note}</div>')
for gi, g in enumerate(groups):
    c, tint = g["color"]
    blk(f'<div class="b brk gh" data-kind="body" data-g="{gi}" id="g{gi}" style="--ch:{c};--tint:{tint}"><span class="cn">{e(g["tab"])}</span>'
        f'<span class="ct"><b>{e(g["name"])}</b><i>{len(g["ids"])}語{("　" + e(g["en"])) if g["en"] else ""}</i></span></div>')
    for tid in g["ids"]:
        blk(entry_html(terms[int(tid[1:])]))

# 分野別索引
blk('<div class="b brk sec-h" data-kind="back" id="s-index"><p class="en">INDEX BY FIELD</p><h2>分野別索引</h2></div>')
for fi, f in enumerate(FIELDS):
    xs = cnt[f]
    blk(f'<div class="b ih" data-kind="back" id="f{fi}"><b>{e(f)}</b><span>{len(xs)}語</span></div>')
    blk(f'<div class="b terms ix" data-kind="back" style="--ch:#5a6475" data-ids="{" ".join(x["id"] for x in xs)}"></div>')

# おわりに・奥付
blk('<div class="b brk sec-h" data-kind="back" id="s-owari"><p class="en">AFTERWORD</p><h2>おわりに</h2></div>')
for p in ["ここまで読んでいただき、ありがとうございました。",
          "システム開発の言葉は、技術の進歩とともに増え、意味も少しずつ変わっていきます。この本では、いま現場でよく使われる言葉を選びましたが、数年後には新しい言葉が加わっているはずです。",
          "分からない言葉に出会ったら、まずその語の説明を読み、関連語をたどって、まわりの言葉と一緒に覚えてみてください。言葉が分かると、会議や資料の中身が見えるようになり、開発に関わることがもっと面白くなります。",
          "この本が、開発者とそうでない人の間の、小さな橋渡しになれば幸いです。"]:
    blk(f'<div class="b para" data-kind="back"><p>{e(p)}</p></div>')
blk(f'''<div class="b brk fixed" data-kind="back" id="s-oku"><div class="oku">
<p class="ot">{e(TITLE)}</p><p class="os">{e(SUB)} {N}語</p>
<table><tr><th>発行日</th><td>2026年○月○日　第1版（未定）</td></tr><tr><th>著者</th><td>{e(AUTHOR)}</td></tr><tr><th>発行者</th><td>{e(AUTHOR)}</td></tr></table>
<p class="oc"><b>お問い合わせ・正誤表</b><br>サイトのアドレスが決まったら、ここにURLとQRコードを載せます。</p>
<p class="on">本書に記載した製品名・事業者名は、各社の商標または登録商標です。本書の内容は2026年11月時点の情報にもとづきます。</p></div></div>''')

# ---- スマホ表示 ---------------------------------------------------------------
mrows = []
for gi, g in enumerate(groups):
    c, tint = g["color"]
    li, last = [], None
    for tid in g["ids"]:
        x = terms[int(tid[1:])]
        if gi == 0:
            L = x["t"][0].upper()
            if L != last:
                li.append(f'<li class="lt">{L}</li>'); last = L
        sub = (e(x["yomi"]) + " ・ " if x["yomi"] and re.search(r"[一-鿿]", x["t"]) else "") + e(x["en"])
        li.append(f'<li class="tm" data-id="{tid}" data-f="{FIELDS.index(x["f"])}" data-ad="{x["ad"]}" data-s="{e((x["t"] + " " + x["yomi"] + " " + x["en"]).lower())}">'
                  f'<button class="lvp" data-lv="{e(x["t"])}" aria-label="理解度"></button>'
                  f'<button class="op" type="button"><span class="t">{e(x["t"])}</span><span class="m">{sub}</span></button></li>')
    mrows.append(f'<section id="m{gi}" style="--ch:{c};--tint:{tint}"><h2><span class="k">{e(g["tab"])}</span><span class="n">{e(g["name"])}</span>'
                 f'<span class="c">{len(g["ids"])}語</span></h2><ul>{"".join(li)}</ul></section>')
mix = "".join(f'<a href="#m{gi}" style="--ch:{g["color"][0]}">{e(g["tab"])}</a>' for gi, g in enumerate(groups))
mfl = '<button class="on" data-f="all">すべて</button><button class="uf" data-f="lv0">まだ</button><button class="uf" data-f="lv1">1回目</button><button class="uf" data-f="lv2">2回目</button><button class="uf" data-f="lv3">3回目</button><button class="uf" data-f="lv4">4回目</button><button class="uf uf2" data-f="lv5">5回目</button>' + "".join(f'<button data-f="{i}">{e(f)}</button>' for i, f in enumerate(FIELDS))
MOBILE = f'''<div id="m">
<header id="mh"><div class="tl"><div><p class="en">CONTENTS</p><h1>目次</h1></div><div class="hb"><button id="autoPlay" type="button">▶ 連続再生</button><button id="toPaper" type="button">紙面で見る</button></div></div>
<p class="bk">{e(TITLE)}<span>　{N}語</span></p>
<div class="pr"><div class="pb"><i id="pbar2"></i><i id="pbar"></i></div><span id="ptx"></span><button class="bkopen" type="button">バックアップ</button></div>
<div class="sr"><input id="q" type="search" placeholder="語・読み・英語で探す" autocomplete="off"><span id="hit"></span></div>
<nav id="ix">{mix}</nav><nav id="fl">{mfl}</nav></header>
<main id="mv-list">{"".join(mrows)}<p id="none" hidden>見つかりませんでした。別の言い方や英語で探してみてください。</p>
<p class="ft">{e(TITLE)}　{N}語</p></main>
<section id="mv-card" class="mview" hidden><div class="deck"><label>出す語</label><select id="src"><option value="1">読んだけど、まだ試していない語</option><option value="ng">「あいまい」だった語</option><option value="new">追加した語</option><option value="all">すべての語</option></select>
<label>分野</label><select id="fld"></select><div class="cnt" id="dcnt"></div></div><div id="cardbox"></div></section>
<section id="mv-cmp" class="mview" hidden><p class="sec">取り違えやすい語の組。読んで違いが分かったら「分かった」を押します。</p><div id="pairs"></div></section>
<nav id="mtabs"><div><button class="on" data-v="list"><b>☰</b>一覧</button><button data-v="card"><b>⟳</b>思い出す</button><button data-v="cmp"><b>⇄</b>違いを比べる</button></div></nav>
<div id="sheet" aria-hidden="true"><div class="bd"></div><div class="pn"><div class="gr"></div><div id="sc"></div></div></div></div>'''

DATA = {x["id"]: [x["t"], x["yomi"], x["en"], x["f"], x["ad"], x["one"], x["detail"], [by_name[r]["id"] for r in x["rels"]], x["note"], x["g"], x["use"]] for x in terms}
PAIRS = [
 ("認証", "認可", "認証は「誰か」を確かめる。認可は、その人が「何をしてよいか」を決める。認証のあとに認可が来る。"),
 ("請負契約", "準委任契約", "請負は「完成」に責任を負い、成果物にお金を払う。準委任は「作業をすること」に責任を負い、作業にお金を払う。"),
 ("SSR", "SSG", "SSRは開くたびにサーバーで画面を作る。SSGはビルドのときに前もって全部作っておく。内容がよく変わるならSSR、変わらないならSSG。"),
 ("ステージング環境", "ステージングエリア", "ステージング環境は、本番の前に確かめるための「場所（サーバー）」。ステージングエリアは、Gitで次のコミットに入れる変更を置く「控え室」。"),
 ("オーバーライド", "デタッチ", "オーバーライドは、原本とのつながりを保ったまま一部の値だけ変える。デタッチは、つながりそのものを切る。"),
 ("プリミティブトークン", "セマンティックトークン", "プリミティブは「生の値」（gray-900）。セマンティックは「役割」（background-subtle）で、中身はプリミティブを参照する。"),
 ("移行", "マイグレーション", "移行はシステム全体の引っ越し。マイグレーションは、主にデータベースの構造の変更を手順ファイルで順に当てること。"),
 ("プッシュ", "プル", "プッシュは手元の変更を共有に「送る」。プルは共有の最新を手元に「取り込む」。"),
 ("ダイアログ", "トースト", "ダイアログは操作を止めて確認や入力を求める。トーストは操作を止めずに、短く知らせて自動で消える。"),
 ("ブラックボックステスト", "ホワイトボックステスト", "ブラックボックスは中身を見ずに入力と出力で確かめる。ホワイトボックスは中身の処理の通り道を見て確かめる。"),
]
for a, c, _ in PAIRS:
    assert a in by_name and c in by_name, (a, c)
GDATA = [[g["tab"], g["name"], g["color"][0], g["color"][1]] for g in groups]

AIDX, ADATA = {}, None
if AUDIO_INDEX:
    AIDX = json.loads(pathlib.Path(AUDIO_INDEX).read_text(encoding="utf-8"))
    if EMBED:
        ADATA = {h: base64.b64encode((pathlib.Path(AUDIO_DIR) / f"{h}.mp3").read_bytes()).decode() for h in set(AIDX.values())}
CSS = (pathlib.Path(__file__).with_name("book.css")).read_text(encoding="utf-8")
JS = (pathlib.Path(__file__).with_name("book.js")).read_text(encoding="utf-8")
doc = f"""<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{e(TITLE)}</title><style>{CSS}</style></head><body>
<div id="flow">{''.join(B)}</div>
<div id="stage"></div>
<div id="bar"><span id="jump"></span><button id="prev">← 前</button><span id="info"></span><button id="next">次 →</button><button id="mode">見開き／1ページ</button><button id="toMobile">スマホ表示</button><button class="bkopen">記録のバックアップ</button></div>
<div id="print"></div>
{MOBILE}
<div id="bk" hidden><div class="bkd" role="dialog" aria-modal="true" aria-labelledby="bkt">
<h3 id="bkt">記録のバックアップ</h3><p class="bks"></p>
<h4>書き出す</h4>
<div class="bkr"><button id="bkSave" type="button">ファイルに保存</button><button id="bkCopy" type="button">文字列をコピー</button></div>
<p class="bkn">ファイルに保存できない画面（iPhoneのファイル表示など）では「文字列をコピー」を使い、メモなどに貼って保存してください。</p>
<h4>読み込む</h4>
<div class="bkr"><label class="bkf">ファイルを選ぶ<input id="bkFile" type="file" accept=".json,application/json,text/plain"></label></div>
<textarea id="bkText" rows="3" placeholder="コピーしておいた文字列をここに貼り付け"></textarea>
<div class="bkm"><label><input type="radio" name="bkmode" value="merge" checked> いまのチェックに足す</label><label><input type="radio" name="bkmode" value="replace"> 置き換える</label></div>
<div class="bkr"><button id="bkLoad" type="button" class="pri">貼り付けた文字列を読み込む</button></div>
<p id="bkMsg" role="status"></p>
<div class="bkr end"><button id="bkClose" type="button">閉じる</button></div></div></div>
<script>const AUDIO_IDX={json.dumps(AIDX)};const AUDIO_DATA={json.dumps(ADATA) if ADATA else "null"};</script>
<script>const TERMS={json.dumps(DATA, ensure_ascii=False)};const GROUPS={json.dumps(GDATA, ensure_ascii=False)};const FIELDS={json.dumps(FIELDS, ensure_ascii=False)};const PAIRS={json.dumps(PAIRS, ensure_ascii=False)};</script>
<script>{JS}</script></body></html>"""
OUT.write_text(doc, encoding="utf-8")
print("written", OUT, "terms:", N, "blocks:", len(B))
