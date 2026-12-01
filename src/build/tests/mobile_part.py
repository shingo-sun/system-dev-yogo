"""スマホ向けの組み直し表示（リスト型）。build_toc.py から読み込む。"""
import html, json, re
e = html.escape
FIELDS = ["全体像","企画・要件定義","設計","実装","テスト","運用・保守","データベース","ネットワーク・Web","クラウド・インフラ","セキュリティ","PM・契約","AI・データ"]

def build(groups, colors, title, sub, total):
    secs = []
    idx = []
    for n, (tab, name, en, terms, is_alpha) in enumerate(groups):
        c, tint = colors[n % 4]
        sid = f"g{n}"
        idx.append(f'<a href="#{sid}" style="--ch:{c}">{e(tab)}</a>')
        rows = []
        last = None
        for (t, r, en_, f, ad) in terms:
            if is_alpha:
                L = t[0].upper()
                if L != last:
                    rows.append(f'<li class="lt">{L}</li>'); last = L
            fi = FIELDS.index(f) if f in FIELDS else 0
            rows.append(f'<li class="tm" data-f="{fi}" data-ad="{ad}" data-s="{e((t+" "+r+" "+en_).lower())}">'
                        f'<button type="button" data-t="{e(json.dumps([t,r,en_,f,ad], ensure_ascii=False))}">'
                        f'<span class="t">{e(t)}</span>'
                        f'<span class="m">{(e(r)+" ・ ") if (r and re.search(r"[\u4e00-\u9fff]", t)) else ""}{e(en_)}</span>'
                        f'<span class="fg">{e(f)}</span></button></li>')
        secs.append(f'<section id="{sid}" style="--ch:{c};--tint:{tint}"><h2><span class="k">{e(tab)}</span>'
                    f'<span class="n">{e(name)}</span><span class="c">{len(terms)}語</span></h2><ul>{"".join(rows)}</ul></section>')
    chips = '<button class="on" data-f="-1">すべて</button>' + ''.join(f'<button data-f="{i}">{e(f)}</button>' for i, f in enumerate(FIELDS))
    front = ''.join(f'<li>{e(x)}</li>' for x in ["はじめに", "この本の引き方", f"工程マップ - {total}語が開発のどこで出てくるか"])
    back = ''.join(f'<li>{e(x)}</li>' for x in ["分野別索引", "おわりに", "奥付・お問い合わせ"])
    body = f'''<div id="m">
<header id="mh">
  <div class="tl"><div><p class="en">CONTENTS</p><h1>目次</h1></div><button id="toPaper" type="button">紙面で見る</button></div>
  <p class="bk">{e(title)}<br><span>{e(sub)}</span></p>
  <div class="sr"><input id="q" type="search" placeholder="語・読み・英語で探す" autocomplete="off"><span id="hit"></span></div>
  <nav id="ix">{''.join(idx)}</nav>
  <nav id="fl">{chips}</nav>
</header>
<main>
<ul class="fm">{front}</ul>
{''.join(secs)}
<ul class="fm">{back}</ul>
<p id="none" hidden>見つかりませんでした。別の言い方や英語で探してみてください。</p>
<p class="ft">{e(title)}　目次 v2（{total}語）</p>
</main>
<div id="sheet" aria-hidden="true"><div class="bd"></div><div class="pn"><div class="gr"></div><div id="sc"></div></div></div>
</div>'''
    css = r'''
#m { display:none; }
body.mobile #m { display:block; } body.mobile #stage, body.mobile #bar, body.mobile #card { display:none !important; }
body.mobile { background:#f4f5f7; }
#m { font-size:16px; color:#161616; -webkit-text-size-adjust:100%; padding-bottom:env(safe-area-inset-bottom); }
#mh { position:sticky; top:0; z-index:5; background:#fff; padding:14px 16px 0; box-shadow:0 1px 0 #e3e5ea; }
#mh .tl { display:flex; justify-content:space-between; align-items:flex-end; }
#mh .en { font-size:11px; letter-spacing:.3em; color:#3b6e8f; font-weight:700 }
#mh h1 { font-size:24px; letter-spacing:.14em; line-height:1.2 }
#mh .bk, #mh .en { transition:all .15s } #mh.sc .bk, #mh.sc .en { display:none } #mh.sc h1 { font-size:18px }
#mh .bk { font-size:12px; color:#5a6475; margin-top:4px; line-height:1.5 } #mh .bk span { font-size:11px }
#toPaper { font:inherit; font-size:13px; border:1px solid #c9cdd5; background:#fff; border-radius:16px; padding:6px 12px; color:#3d434e }
.sr { position:relative; margin-top:10px; }
#q { width:100%; font-size:16px; padding:10px 64px 10px 12px; border:1px solid #c9cdd5; border-radius:10px; background:#f7f8fa; outline:none; -webkit-appearance:none }
#q:focus { border-color:#3b6e8f; background:#fff }
#hit { position:absolute; right:12px; top:50%; transform:translateY(-50%); font-size:12px; color:#5a6475 }
#ix, #fl { display:flex; gap:6px; overflow-x:auto; padding:10px 0 8px; scrollbar-width:none; -webkit-overflow-scrolling:touch }
#ix::-webkit-scrollbar, #fl::-webkit-scrollbar { display:none }
#ix a { flex:none; min-width:40px; height:36px; padding:0 10px; display:flex; align-items:center; justify-content:center; border-radius:8px;
        background:var(--ch); color:#fff; font-weight:700; text-decoration:none; font-size:15px }
#fl { padding-top:0; padding-bottom:10px } 
#fl button { flex:none; font:inherit; font-size:13px; padding:6px 12px; border-radius:16px; border:1px solid #c9cdd5; background:#fff; color:#3d434e; white-space:nowrap }
#fl button.on { background:#161616; color:#fff; border-color:#161616 }
#m main { padding:8px 12px 40px; }
#m ul { list-style:none; margin:0; padding:0 }
.fm { background:#fff; border-radius:12px; margin:8px 0 16px; overflow:hidden }
.fm li { padding:13px 16px; font-weight:700; font-size:15px; border-bottom:1px solid #eef0f3 } .fm li:last-child { border:0 }
#m section { margin:0 0 18px; scroll-margin-top:var(--hh,200px) }
#m h2 { display:flex; align-items:center; gap:10px; background:var(--tint); border-radius:12px 12px 0 0; padding:0 14px 0 0; height:48px; overflow:hidden }
#m h2 .k { background:var(--ch); color:#fff; height:100%; min-width:52px; display:flex; align-items:center; justify-content:center; font-size:19px }
#m h2 .n { font-size:17px } #m h2 .c { margin-left:auto; font-size:12px; color:var(--ch); font-weight:700 }
#m section ul { background:#fff; border-radius:0 0 12px 12px; overflow:hidden }
.lt { background:#f7f8fa; color:var(--ch); font-weight:700; font-size:13px; padding:4px 16px; border-bottom:1px solid #eef0f3 }
.tm button { width:100%; text-align:left; font:inherit; color:inherit; background:none; border:0; border-bottom:1px solid #eef0f3;
             padding:11px 16px 11px 18px; display:grid; grid-template-columns:1fr auto; grid-template-areas:"t f" "m f"; column-gap:10px; position:relative; min-height:56px }
.tm button::before { content:""; position:absolute; left:8px; top:20px; width:5px; height:5px; border-radius:50%; background:var(--ch) }
.tm button:active { background:var(--tint) }
.tm .t { grid-area:t; font-size:16px; font-weight:700; line-height:1.4 }
.tm .m { grid-area:m; font-size:12px; color:#5a6475; line-height:1.4; margin-top:2px; overflow-wrap:anywhere }
.tm .fg { grid-area:f; align-self:center; font-size:10.5px; color:var(--ch); border:1px solid var(--ch); border-radius:4px; padding:1px 6px; white-space:nowrap; opacity:.85 }
.tm.new .t { color:#b4232c; background:linear-gradient(transparent 60%, #ffe27a 60%); justify-self:start }
.tm.new .t::after { content:"NEW"; font-size:10px; color:#fff; background:#b4232c; border-radius:4px; padding:1px 6px; margin-left:6px; vertical-align:2px; letter-spacing:.04em }
.tm.new button { background:#fffbea }
#fl button.nf { border-color:#b4232c; color:#b4232c; font-weight:700 } #fl button.nf.on { background:#b4232c; color:#fff }
.tm[hidden], .lt[hidden], #m section[hidden] { display:none }
#none { text-align:center; color:#5a6475; font-size:14px; padding:30px 10px }
.ft { text-align:center; color:#8a909b; font-size:11px; margin-top:20px }
#sheet { position:fixed; inset:0; z-index:20; pointer-events:none }
#sheet .bd { position:absolute; inset:0; background:rgba(0,0,0,.35); opacity:0; transition:opacity .2s }
#sheet .pn { position:absolute; left:0; right:0; bottom:0; background:#fff; border-radius:16px 16px 0 0; padding:8px 20px calc(24px + env(safe-area-inset-bottom));
             transform:translateY(100%); transition:transform .22s ease; border-top:6px solid var(--ch,#3b6e8f) }
#sheet.on { pointer-events:auto } #sheet.on .bd { opacity:1 } #sheet.on .pn { transform:none }
#sheet .gr { width:40px; height:4px; border-radius:2px; background:#d3d6dc; margin:0 auto 14px }
#sc .t { font-size:24px; font-weight:700; line-height:1.3 } #sc .r { font-size:13px; color:#5a6475; margin-top:4px }
#sc .en { font-size:15px; margin-top:12px } #sc .f { display:inline-block; font-size:12px; font-weight:700; color:#fff; background:var(--ch); padding:3px 10px; border-radius:4px; margin-top:12px }
#sc .nb { font-size:12px; color:#8a909b; margin-top:16px; line-height:1.6 }
#sc .cl { margin-top:18px; width:100%; font:inherit; font-size:15px; padding:12px; border-radius:10px; border:1px solid #c9cdd5; background:#fff }
#toMobile { display:none } body.canMobile #toMobile { display:inline-block }
'''
    js = r'''
(() => {
const B = document.body, mh = document.getElementById('mh');
const narrow = () => matchMedia('(max-width: 700px)').matches;
let pref = null; try { pref = localStorage.getItem('tocView'); } catch (e) {}
function setView(mobile, save) { B.classList.toggle('mobile', mobile); if (save) { try { localStorage.setItem('tocView', mobile ? 'm' : 'p'); } catch (e) {} }
  if (!mobile) dispatchEvent(new Event('resize')); fixH(); }
function fixH() { document.documentElement.style.setProperty('--hh', (mh.offsetHeight + 8) + 'px'); }
B.classList.add('canMobile');
setView(pref ? pref === 'm' : narrow(), false);
document.getElementById('toPaper').onclick = () => setView(false, true);
document.getElementById('toMobile').onclick = () => setView(true, true);
addEventListener('resize', fixH);
addEventListener('scroll', () => { const on = scrollY > 60; if (on !== mh.classList.contains('sc')) { mh.classList.toggle('sc', on); fixH(); } }, { passive: true });
// 行へジャンプ（固定ヘッダーの高さだけ下げる）
document.querySelectorAll('#ix a').forEach(a => a.onclick = ev => { ev.preventDefault();
  const s = document.querySelector(a.getAttribute('href')); if (s.hidden) return;
  scrollTo({ top: s.getBoundingClientRect().top + scrollY - mh.offsetHeight - 8, behavior: 'smooth' }); });
// 検索と分野の絞り込み
const NEW_DAYS = 7;
const isNew = ad => { if (!ad) return false; const d = (Date.now() - new Date(ad + 'T00:00:00+09:00')) / 864e5; return d >= 0 && d < NEW_DAYS; };
let nNew = 0; document.querySelectorAll('#m .tm').forEach(li => { if (isNew(li.dataset.ad)) { li.classList.add('new'); nNew++; } });
if (nNew) document.querySelector('#fl button[data-f="-1"]').insertAdjacentHTML('afterend', `<button class="nf" data-f="new">追加した語 ${nNew}</button>`);
const q = document.getElementById('q'), hit = document.getElementById('hit'), none = document.getElementById('none');
let field = -1;
const kata2hira = s => s.replace(/[ァ-ヶ]/g, c => String.fromCharCode(c.charCodeAt(0) - 0x60));
function apply() {
  const w = kata2hira(q.value.trim().toLowerCase()); let n = 0;
  document.querySelectorAll('#m section').forEach(sec => {
    let any = false, lastLt = null, ltAny = false;
    sec.querySelectorAll('li').forEach(li => {
      if (li.classList.contains('lt')) { if (lastLt) lastLt.hidden = !ltAny; lastLt = li; ltAny = false; return; }
      const ok = (field === -1 || (field === 'new' ? li.classList.contains('new') : +li.dataset.f === field)) && (!w || kata2hira(li.dataset.s).includes(w));
      li.hidden = !ok; if (ok) { any = true; ltAny = true; n++; }
    });
    if (lastLt) lastLt.hidden = !ltAny;
    sec.hidden = !any;
    const a = document.querySelector(`#ix a[href="#${sec.id}"]`); if (a) a.style.opacity = any ? 1 : .3;
  });
  const filtering = w || field !== -1;
  hit.textContent = filtering ? n + '語' : '';
  document.querySelectorAll('#m .fm').forEach(f => f.hidden = filtering);
  none.hidden = n > 0;
}
q.addEventListener('input', apply);
document.querySelectorAll('#fl button').forEach(b => b.onclick = () => {
  document.querySelectorAll('#fl button').forEach(x => x.classList.remove('on')); b.classList.add('on');
  field = b.dataset.f === 'new' ? 'new' : +b.dataset.f; apply(); b.scrollIntoView({ inline: 'center', block: 'nearest', behavior: 'smooth' }); });
// 語の札（下から出るシート）
const sheet = document.getElementById('sheet'), sc = document.getElementById('sc');
document.querySelector('#m main').addEventListener('click', ev => {
  const b = ev.target.closest('.tm button'); if (!b) return;
  const [t, r, en, f, ad] = JSON.parse(b.dataset.t);
  sheet.querySelector('.pn').style.setProperty('--ch', getComputedStyle(b).getPropertyValue('--ch'));
  sc.innerHTML = '<div class="t"></div><div class="r"></div><div class="en"></div><span class="f"></span><div class="nb">本文は制作中です。本文ができたら、ここに「ひとことで」「くわしく」「関連語」が出ます。</div><button class="cl" type="button">閉じる</button>';
  sc.querySelector('.t').textContent = t; sc.querySelector('.r').textContent = r;
  sc.querySelector('.en').textContent = en; sc.querySelector('.f').textContent = '分野：' + f; if (ad) sc.querySelector('.f').insertAdjacentHTML('afterend', `<span class="f" style="background:#b4232c;margin-left:6px">${ad} 追加</span>`);
  sc.querySelector('.cl').onclick = close; sheet.classList.add('on'); sheet.setAttribute('aria-hidden', 'false');
});
function close() { sheet.classList.remove('on'); sheet.setAttribute('aria-hidden', 'true'); }
sheet.querySelector('.bd').onclick = close;
let y0 = null; const pn = sheet.querySelector('.pn');
pn.addEventListener('touchstart', ev => y0 = ev.touches[0].clientY, { passive: true });
pn.addEventListener('touchend', ev => { if (y0 !== null && ev.changedTouches[0].clientY - y0 > 60) close(); y0 = null; });
addEventListener('keydown', ev => { if (ev.key === 'Escape') close(); });
apply();
})();
'''
    return body, css, js
