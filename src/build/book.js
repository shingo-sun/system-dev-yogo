(() => {
// ===== 共通 =====
const NEW_DAYS = 7;   // 追加した語を目立たせる日数（2026-11-17 のルール）
const isNew = ad => { if (!ad) return false; const d = (Date.now() - new Date(ad + 'T00:00:00+09:00')) / 864e5; return d >= 0 && d < NEW_DAYS; };
const esc = s => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
const IDS = Object.keys(TERMS);
const ID_OF = {}; IDS.forEach(id => ID_OF[TERMS[id][0]] = id);

// 読んだ回数：0=まだ、1〜5=何回目まで読んだか（5回で止まる）
const KEY = 'sdg-read-v1', KEYL = 'sdg-level-v1';
let LV = null;
try { LV = JSON.parse(localStorage.getItem(KEYL)); } catch (e) {}
if (!LV) { LV = {}; try { (JSON.parse(localStorage.getItem(KEY)) || []).forEach(t => { LV[t] = 1; }); } catch (e) {} }   // これまでの✅は「読んだ」として引き継ぐ
try { const P = JSON.parse(localStorage.getItem('sdg-proto-level-v1') || '{}'); for (const t in P) if ((P[t] || 0) > (LV[t] || 0)) LV[t] = P[t]; } catch (e) {}   // 試作の記録があれば高いほうを残す
const lv = t => LV[t] || 0;
const READ = { has: t => lv(t) > 0, add: t => { if (!(lv(t) > 0)) LV[t] = 1; }, delete: t => { delete LV[t]; },
  get size() { return Object.keys(LV).length; }, [Symbol.iterator]: function* () { yield* Object.keys(LV); } };
const saveRead = () => { try { localStorage.setItem(KEYL, JSON.stringify(LV)); localStorage.setItem(KEY, JSON.stringify(Object.keys(LV))); } catch (e) {} touchLocal(); };
const MAXLV = 5;
const LVL = ['まだ', '1回目', '2回目', '3回目', '4回目', '5回目'];
const LVB = ['□ 読んだら押す', '✓ 1回目', '✓ 2回目', '✓ 3回目', '✓ 4回目', '✓ 5回目'];
// 読み上げたら回数を1つ増やす（5回目で止まる）
function markSpoken(t) { const v = lv(t); if (v < MAXLV) setLv(t, v + 1); }
function setLv(t, v) { if (v > 0) LV[t] = v; else delete LV[t]; saveRead(); applyRead(document); updateProgress(); }
function toggleRead(t) { READ.has(t) ? READ.delete(t) : READ.add(t); saveRead(); applyRead(document); updateProgress(); }
function applyRead(root) {
  root.querySelectorAll('[data-ck]').forEach(b => {
    const on = READ.has(b.dataset.ck); b.classList.toggle('on', on); b.setAttribute('aria-pressed', on);
    const host = b.closest('.w'); if (host) host.classList.toggle('read', on);
  });
  root.querySelectorAll('[data-lv]').forEach(b => { const l = lv(b.dataset.lv); b.className = 'lvp l' + l; b.textContent = LVL[l]; const tm = b.closest('.tm'); if (tm) tm.classList.toggle('read', l > 0); });
  root.querySelectorAll('[data-lvb]').forEach(b => { const l = lv(b.dataset.lvb); b.className = 'rd lvb l' + l; b.textContent = LVB[l]; });
}

// ===== 簡易図：data-dg の指定から、その場でSVGを描く（ファイルを軽くするため） =====
const DGW = 400, DGINK = '#2b2f36';
const dgLines = s => s.split('/');
const dgEsc = s => s.replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
function dgLabel(x, y, s, fs, color, bold) {
  const ls = dgLines(s), lh = fs * 1.15, y0 = y - (ls.length - 1) * lh / 2;
  return ls.map((l, i) => `<text x="${x.toFixed(1)}" y="${(y0 + i * lh).toFixed(1)}" font-size="${fs.toFixed(1)}"${color === '#fff' ? ' class="wt"' : color && color !== DGINK ? ` class="mt"` : ''}${bold ? ' font-weight="700"' : ''}>${dgEsc(l)}</text>`).join('');
}
const dgFs = (s, w, mx = 12) => Math.max(6, Math.min(mx, (w - 6) / Math.max(1, ...dgLines(s).map(l => l.length))));
const dgFsW = (s, w, mx) => Math.max(6, Math.min(mx, (w - 8) / Math.max(1, ...dgLines(s).map(l => [...l].reduce((n, c) => n + (c.charCodeAt(0) < 128 ? .56 : 1), 0)))));
const dgBox = (x, y, w, h, s, hl, fs) => `<rect x="${x.toFixed(1)}" y="${y.toFixed(1)}" width="${w.toFixed(1)}" height="${h.toFixed(1)}" rx="5" class="${hl ? 'h' : 'n'}"/>` + dgLabel(x + w / 2, y + h / 2, s, fs || dgFs(s, w), hl ? '#fff' : DGINK, hl);
const dgArw = k => `<defs><marker id="a${k}" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0L10 5L0 10z" class="f"/></marker></defs>`;
const dgLine = (x1, y1, x2, y2, k) => `<line x1="${x1.toFixed(1)}" y1="${y1}" x2="${x2.toFixed(1)}" y2="${y2}" class="l" marker-end="url(#a${k})"/>`;
function dgBrk(n) {
  if (n.length > 7 && n.includes('・')) return n.replace('・', '・/');
  if (n.length > 6 && /[^\x00-\x7f]/.test(n) && !n.includes(' ')) {
    const mx = n.match(/^([\x00-\x7f]+)([^\x00-\x7f].*)$/);   // 英字と日本語の境目で折り返す
    if (mx) return mx[1] + '/' + mx[2];
    const m = Math.floor(n.length / 2); return n.slice(0, m) + '/' + n.slice(m); }
  return n;
}
const DGT = {
  flow(a, k) { const n = a.length, g = 16, w = Math.min(110, (DGW - g * (n - 1)) / n), x0 = (DGW - (w * n + g * (n - 1))) / 2, h = 38, y = 4;
    const fs = Math.min(...a.map(s => dgFs(s.replace(/^\*/, ''), w))); let o = dgArw(k);
    a.forEach((s, i) => { const x = x0 + i * (w + g); o += dgBox(x, y, w, h, s.replace(/^\*/, ''), s[0] === '*', fs); if (i < n - 1) o += dgLine(x + w + 1, y + h / 2, x + w + g - 1, y + h / 2, k); });
    return [46, o]; },
  cmp(a) { const w = 170; let o = '';
    [[a[0], a[1]], [a[2], a[3]]].forEach(([t, d], i) => { const x = i * (DGW - w);
      o += `<rect x="${x}" y="2" width="${w}" height="44" rx="5" class="n"/><rect x="${x}" y="2" width="${w}" height="19" rx="5" class="f"/><rect x="${x}" y="14" width="${w}" height="7" class="f"/>`;
      o += dgLabel(x + w / 2, 11.5, t, dgFs(t, w, 12), '#fff', true) + dgLabel(x + w / 2, 34, d, dgFs(d, w, 12)); });
    return [50, o + dgLabel(DGW / 2, 24, '⇔', 16, '#5a6475')]; },
  lay(a) { const n = a.length, rh = n <= 4 ? 18 : 15, LW = 300, LX = (DGW - LW) / 2, fs = Math.min(11.5, rh * .66); let o = '';
    a.forEach((s, i) => { const [name, note] = s.split('~'), y = 2 + i * rh, cy = y + (rh - 2) / 2;
      o += `<rect x="${LX}" y="${y}" width="${LW}" height="${rh - 2}" rx="3" class="${i % 2 ? 'n' : 'w'}"/>`;
      o += note ? dgLabel(LX + LW * .32, cy, name, fs, DGINK, true) + dgLabel(LX + LW * .78, cy, note, fs * .95, '#5a6475') : dgLabel(DGW / 2, cy, name, fs, DGINK, true); });
    return [n * rh + 2, o]; },
  cyc(a, k) { const n = a.length, H = 66, cx = DGW / 2, cy = 33, rx = 120, ry = 21, bw = 100, bh = 24;
    let o = dgArw(k) + `<ellipse cx="${cx}" cy="${cy}" rx="${rx}" ry="${ry}" class="d"/>`;
    let pts = a.map((_, i) => [cx + rx * Math.cos(-Math.PI / 2 + 2 * Math.PI * i / n), cy + ry * Math.sin(-Math.PI / 2 + 2 * Math.PI * i / n)]);
    if (n === 4) pts = [[cx, cy - ry], [cx + rx, cy], [cx, cy + ry], [cx - rx, cy]];
    const fs = Math.min(...a.map(s => dgFs(s, bw)));
    pts.forEach(([x, y], i) => { o += dgBox(Math.max(0, Math.min(DGW - bw, x - bw / 2)), Math.max(0, Math.min(H - bh, y - bh / 2)), bw, bh, a[i], i === 0, fs); });
    return [H, o]; },
  tree(a) { const root = a[0], kids = a.slice(1), n = kids.length, g = 12, w = Math.min(110, (DGW - g * (n - 1)) / n), x0 = (DGW - (w * n + g * (n - 1))) / 2, rw = 150;
    let o = dgBox((DGW - rw) / 2, 2, rw, 22, root, true, dgFs(root, rw, 12)); const fs = Math.min(...kids.map(s => dgFs(s, w, 12)));
    kids.forEach((s, i) => { const x = x0 + i * (w + g); o += `<path d="M${DGW / 2} 24 V30 H${(x + w / 2).toFixed(1)} V36" class="k"/>` + dgBox(x, 36, w, 26, s, false, fs); });
    return [62, o]; },
  rmap(a, k) { const root = dgBrk(a[0]), rels = a.slice(1, 5).map(dgBrk), rw = 118, g = 10, n = rels.length, x1 = rw + 26, w = (DGW - x1 - g * (n - 1)) / n;
    let o = dgArw(k) + dgBox(0, 4, rw, 32, root, true, dgFsW(root, rw, 12)) + dgLine(rw + 2, 20, x1 - 4, 20, k);
    rels.forEach((r, i) => { const x = x1 + i * (w + g); o += `<rect x="${x.toFixed(1)}" y="6" width="${w.toFixed(1)}" height="28" rx="14" class="w"/>` + dgLabel(x + w / 2, 20, r, Math.min(11, dgFsW(r, w, 11))); });
    return [40, o]; },
};
function dgSvg(spec, k, name) {
  const i = spec.indexOf(':'), t = spec.slice(0, i), a = spec.slice(i + 1).split('|');
  if (!DGT[t]) return '';
  const [H, inner] = DGT[t](a, k);
  return `<svg class="dgs" viewBox="-2 -2 ${DGW + 4} ${H + 4}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="${dgEsc(name)}の図">${inner}</svg>`;
}

// ===== スマホ表示 =====
const B = document.body, mh = document.getElementById('mh');
function fixH() { document.documentElement.style.setProperty('--hh', (mh.offsetHeight + 8) + 'px'); }
B.classList.add('mobile', 'canMobile');   // スマホ表示だけ（紙面の表示はなし）
addEventListener('resize', fixH);
addEventListener('keydown', ev => { if (ev.key === 'Escape') closeSheet(); });
addEventListener('scroll', () => {   // たたむ位置と戻す位置をずらし、境目で揺れ続けないようにする
  const cur = mh.classList.contains('sc'); const on = cur ? scrollY > 10 : scrollY > 120;
  if (on !== cur) { mh.classList.toggle('sc', on); fixH(); } }, { passive: true });
document.querySelectorAll('#ix a').forEach(a => a.onclick = ev => { ev.preventDefault();
  const s = document.querySelector(a.getAttribute('href')); if (s.hidden) return;
  scrollTo({ top: s.getBoundingClientRect().top + scrollY - mh.offsetHeight - 8, behavior: 'smooth' }); });

// 進み具合
function updateProgress() {
  let n1 = 0, n2 = 0; for (const t in LV) { if (!(t in ID_OF)) continue; if (LV[t] >= 2) n2++; else if (LV[t] === 1) n1++; }   // 今の本にない語（削除した語）は数えない
  const all = IDS.length;
  document.getElementById('pbar2').style.width = (n2 / all * 100) + '%';
  document.getElementById('pbar').style.width = (n1 / all * 100) + '%';
  document.getElementById('ptx').innerHTML = `読んだ ${n1 + n2}／${all}・<b>2回以上 ${n2}</b>`;
  if (typeof filter !== 'undefined' && String(filter).startsWith('lv')) apply();
}
// 検索と絞り込み
const q = document.getElementById('q'), hit = document.getElementById('hit'), none = document.getElementById('none');
let filter = 'all';
let nNew = 0; document.querySelectorAll('#m .tm').forEach(li => { if (isNew(li.dataset.ad)) { li.classList.add('new'); nNew++; } });
if (nNew) document.querySelector('#fl .uf2').insertAdjacentHTML('afterend', `<button class="nf" data-f="new">追加した語 ${nNew}</button>`);
const kata2hira = s => s.replace(/[ァ-ヶ]/g, c => String.fromCharCode(c.charCodeAt(0) - 0x60));
function apply() {
  const w = kata2hira(q.value.trim().toLowerCase()); let n = 0;
  document.querySelectorAll('#m section').forEach(sec => {
    let any = false, lastLt = null, ltAny = false;
    sec.querySelectorAll('li').forEach(li => {
      if (li.classList.contains('lt')) { if (lastLt) lastLt.hidden = !ltAny; lastLt = li; ltAny = false; return; }
      const t = TERMS[li.dataset.id][0];
      const okF = filter === 'all' || (String(filter).startsWith('lv') ? lv(t) === +String(filter).slice(2) : filter === 'new' ? li.classList.contains('new') : +li.dataset.f === +filter);
      const ok = okF && (!w || kata2hira(li.dataset.s).includes(w));
      li.hidden = !ok; if (ok) { any = true; ltAny = true; n++; }
    });
    if (lastLt) lastLt.hidden = !ltAny;
    sec.hidden = !any;
    const a = document.querySelector(`#ix a[href="#${sec.id}"]`); if (a) a.style.opacity = any ? 1 : .3;
  });
  hit.textContent = (w || filter !== 'all') ? n + '語' : '';
  none.hidden = n > 0;
}
q.addEventListener('input', apply);
document.getElementById('fl').addEventListener('click', ev => { const b = ev.target.closest('button'); if (!b) return;
  document.querySelectorAll('#fl button').forEach(x => x.classList.remove('on')); b.classList.add('on');
  filter = b.dataset.f; apply(); b.scrollIntoView({ inline: 'center', block: 'nearest', behavior: 'smooth' }); });

// 読み上げ（ブラウザの音声合成。声は端末によって変わる）
const CAN_SPEAK = 'speechSynthesis' in window && 'SpeechSynthesisUtterance' in window;
let curSpeak = null, speaking = false, jaVoice = null, enVoice = null;
function pickVoice() { if (!CAN_SPEAK) return; const vs = speechSynthesis.getVoices(); jaVoice = vs.find(v => /^ja/i.test(v.lang)) || null;
  // 英語名だけはネイティブの英語の声で読む（アメリカ英語の自然な声を優先）
  const en = vs.filter(v => /^en[-_]US/i.test(v.lang)); enVoice = en.find(v => /Samantha|Ava|Allison|Susan|Google US English|Premium|Enhanced/i.test(v.name)) || en[0] || vs.find(v => /^en/i.test(v.lang)) || null; }
if (CAN_SPEAK) { pickVoice(); speechSynthesis.onvoiceschanged = pickVoice; }
// ホーム画面に置いたアプリ（iPhone）では、最初の操作のときに一度声の機能を起こしておかないと音が出ないことがある
let speechUnlocked = false;
function unlockSpeech() {
  if (speechUnlocked || !CAN_SPEAK) return; speechUnlocked = true;
  try { const u = new SpeechSynthesisUtterance(' '); u.volume = 0; u.lang = 'ja-JP'; speechSynthesis.speak(u); } catch (e) {}
  if (!jaVoice) pickVoice();
}
['touchend', 'pointerup', 'click'].forEach(ev => document.addEventListener(ev, unlockSpeech, { once: true, capture: true, passive: true }));
const forSpeech = s => s.replace(/<[^>]*>/g, '').replace(/[{}]/g, '').replace(/／/g, '、').replace(/\s+/g, ' ');
function setSpeakBtn(on) { speaking = on; const b = sc.querySelector('.sp'); if (b) { b.classList.toggle('on', on); b.setAttribute('aria-label', on ? '読み上げを止める' : '読み上げ'); } }
// iPhone・iPadでは、前もって作った音声（MP3）を鳴らす。ファイルのプレビュー表示では端末の声が出ないため
const IS_IOS = /iPhone|iPad|iPod/.test(navigator.userAgent) || (navigator.platform === 'MacIntel' && navigator.maxTouchPoints > 1);
let audioEl = null;
function audioSrc(id) {
  const h = (typeof AUDIO_IDX !== 'undefined') && AUDIO_IDX[id]; if (!h) return null;
  if (typeof AUDIO_DATA !== 'undefined' && AUDIO_DATA && AUDIO_DATA[h]) return 'data:audio/mpeg;base64,' + AUDIO_DATA[h];
  return location.protocol.startsWith('http') ? 'audio/' + h + '.mp3' : null;   // Vercelなどでは audio フォルダから読む
}
// 読み上げの速さ：標準で1.2倍
const SPEAK_RATE = 1.2;   // 日本語は1.2倍速
const EN_RATE = 1.0;      // 英語は普通の速さ（1倍）
let TTS = null;
(async () => { try { if (window.claude && typeof window.claude.use === 'function') { TTS = await window.claude.use('tts'); if (TTS && TTS.onLine) TTS.onLine(({ id }) => { const i = id ? +String(id).replace('seg', '') : -1; if (curSegs[i]) markReading(curSegs[i].hl); }); if (TTS && sc.querySelector('.t') && !sc.querySelector('.sp')) sc.insertAdjacentHTML('afterbegin', '<button class="sp" type="button" aria-label="読み上げ"></button>'); } } catch (e) { TTS = null; } })();
function speechText() { return speechSegments().map(g => g.text).join(' '); }   // 読み上げる文の全体（長さの見積もりに使う）
// 読み上げを、日本語の部分と英語名の部分に分ける
function speechSegments() {
  const { t, yomi, en, one, detail, enb } = curSpeak;
  const clean = x => forSpeech(x).replace(/。\s*$/, '');
  const enT = en && en.toLowerCase() !== t.toLowerCase() ? en.replace(/\s+\/\s+/g, ', ').replace(/\//g, ' ') : '';
  // 見出しが英字だけ（SEO、React など）なら英語の発音で読み、カタカナの読み方は読まない。
  // 漢字やカナを含む見出し（請負契約、A/Bテスト など）は、読み方で正しく読む
  const latin = /^[\x20-\x7E・]+$/.test(t);
  const out = [latin ? { text: t.replace(/\s*・\s*/g, ', ').replace(/\//g, ' ') + '.', en: true, hl: '.t' } : { text: clean(yomi || t) + '。', hl: '.t, .r' }];
  if (enT) out.push({ text: forSpeech(enT) + '.', en: true, hl: '.en' });
  out.push({ text: [one, detail].map(clean).join('。 ') + '。', hl: '.dt' });
  if (enb) out.push({ text: enb, en: true, hl: '.us.enb' });   // 最後に本文の英訳を英語の声で読む
  // 英語どうしが続くときは1つにまとめて、続けて自然に読む
  return out.reduce((acc, g) => { const last = acc[acc.length - 1]; if (last && last.en && g.en) { last.text += ' ' + g.text; last.hl += ', ' + g.hl; } else acc.push({ ...g }); return acc; }, []);
}
// いま読んでいる部分を黄色で示す（sel は CSS の選び方。null で消す）
function markReading(sel) { if (!sc) return; sc.querySelectorAll('.hl-now').forEach(e => e.classList.remove('hl-now')); if (sel) sc.querySelectorAll(sel).forEach(e => e.classList.add('hl-now')); }
let curSegs = [];
let speakSeq = 0;   // 古い読み上げの終わりの合図で、次へ進まないようにする
function startSpeak() {
  if (!curSpeak) return;
  const my = ++speakSeq;
  if (TTS) {
    setSpeakBtn(true); hideSpeakHelp();
    // 英語名の行だけ英語（language: 'en'）として読ませ、ほかは日本語として読ませる
    curSegs = speechSegments();
    const lines = curSegs.map((g, i) => g.en ? { text: g.text, language: 'en', rate: EN_RATE, id: 'seg' + i } : { text: g.text, language: 'ja', rate: SPEAK_RATE, id: 'seg' + i });
    markReading(curSegs[0] && curSegs[0].hl);
    TTS.speak(lines)   // 速さは行ごとに指定（日本語1.2倍・英語1倍）
    .then(() => { setSpeakBtn(false); markReading(null); speakDone(my); }).catch(err => {
      setSpeakBtn(false);
      const c = err && err.code;
      if (c === 'not_granted') { TTS = null; }
      if (c !== 'viewer_stopped' && c !== 'replaced' && c !== 'interrupted') speakWithVoice(my);
    });
    return;
  }
  const src = IS_IOS ? audioSrc(curSpeak.id) : null;
  if (src) {
    if (!audioEl) audioEl = new Audio();
    audioEl.onended = () => { setSpeakBtn(false); speakDone(my); };
    audioEl.onerror = () => { setSpeakBtn(false); speakWithVoice(my); };   // 音声ファイルがなければ端末の声で
    audioEl.src = src; audioEl.currentTime = 0; audioEl.playbackRate = SPEAK_RATE;
    const p = audioEl.play(); if (p && p.catch) p.catch(() => { setSpeakBtn(false); showSpeakHelp(); });
    setSpeakBtn(true); hideSpeakHelp(); return;
  }
  speakWithVoice(my);
}
function speakWithVoice(my) {
  if (!CAN_SPEAK || !curSpeak) { showSpeakHelp(); return; }
  // 語の名前は読みで読ませる（漢字の読み違い・英字の読み崩れを防ぐ）
  const text = speechText();
  const ss = window.speechSynthesis;
  const busy = ss.speaking || ss.pending;
  // iPhoneでは cancel() の直後の speak() が捨てられたり、終わりの合図が乱れたりするので、止めてから少し待って話し始める
  if (busy) ss.cancel();
  if (ss.paused) ss.resume();
  if (!jaVoice) pickVoice();
  setSpeakBtn(true);
  const go = () => {
    if (my !== speakSeq) return;
    // 読み方 → 英語名（英語の声）→ 説明（日本語の声）と、声を切り替えて続けて読む
    const mk = (tx, en) => { const x = new SpeechSynthesisUtterance(tx); if (en) { x.lang = 'en-US'; if (enVoice) x.voice = enVoice; x.rate = EN_RATE; } else { x.lang = 'ja-JP'; if (jaVoice) x.voice = jaVoice; x.rate = SPEAK_RATE; } x.volume = 1; return x; };
    if (!enVoice || !jaVoice) pickVoice();   // 声の一覧があとから届く端末のために、読む直前にもう一度選ぶ
    curSegs = speechSegments();
    const us = curSegs.map((g, i) => { const x = mk(g.text, g.en); x.onstart = () => { if (my === speakSeq) markReading(g.hl); }; return x; });
    const u = us[us.length - 1], u0 = us[0];
    let started = false, finished = false;
    const finish = () => { if (finished || my !== speakSeq) return; finished = true; clearInterval(iv); setSpeakBtn(false); markReading(null); speakDone(my); };
    const t0 = Date.now();
    const s0 = u0.onstart; u0.onstart = () => { started = true; hideSpeakHelp(); if (s0) s0(); };
    // 終わりの合図は、始めてすぐ届いたもの（iPhoneの偽の合図）だけ無視する
    u.onend = () => { if (Date.now() - t0 > 1500) finish(); };
    // 終わりの合図（onend）はiPhoneで早まることがあるので使わず、本当に声が止まったかを見て判断する
    us.forEach(x => x.onerror = ev => { if (my !== speakSeq) return; if (ev.error !== 'interrupted' && ev.error !== 'canceled') { finished = true; clearInterval(iv); setSpeakBtn(false); showSpeakHelp(); } });
    us.forEach(x => ss.speak(x));
    // 話し始めないまま止まったら（ホーム画面のアプリで起きやすい）、一度だけ言い直す
    setTimeout(() => { if (my !== speakSeq || started || finished || ss.speaking) return; try { ss.cancel(); if (ss.paused) ss.resume(); if (!jaVoice) pickVoice(); us.forEach(x => ss.speak(x)); } catch (e) {} }, 1200);
    let seen = false, idle = 0;
    const iv = setInterval(() => {
      if (my !== speakSeq) { clearInterval(iv); return; }
      if (ss.speaking || ss.pending) { seen = true; idle = 0; }
      else if (seen || started) { if (++idle >= 2) finish(); }
    }, 300);
    // 合図がまったく届かない画面でも止まらないよう、読み終わるころを見積もって次へ進む
    const est = text.length * 140 / SPEAK_RATE + 2000;
    const fb = () => { if (my !== speakSeq || finished) return; if (ss.speaking) { setTimeout(fb, 1000); return; } finish(); };
    setTimeout(fb, est);
  };
  if (busy) setTimeout(go, 300); else go();
}
function showSpeakHelp() { return;   // 案内の枠は出さない（iPhoneで音が出ていても出ることがあったため）

  if (sc.querySelector('.sph')) return;
  let vs = []; try { vs = speechSynthesis.getVoices(); } catch (e) {}
  const ja = vs.filter(v => /^ja/i.test(v.lang)).length;
  const diag = `診断：音声合成 ${CAN_SPEAK ? 'あり' : 'なし'}・声 ${vs.length}個（日本語 ${ja}個）・${/CriOS|FxiOS/.test(navigator.userAgent) ? 'Chrome/Firefox' : /Safari/.test(navigator.userAgent) ? 'Safari' : 'アプリ内表示'}`;
  sc.querySelector('.tags').insertAdjacentHTML('afterend', '<div class="sph">音が出ませんでした。<br>・iPhoneの消音モード（横のスイッチ）を解除し、音量を上げてください。<br>・iPhoneのClaudeアプリの中では音が出ないことがあります。この本をSafariで開くと読み上げられます。<br><small>' + diag + '</small></div>');
}
function hideSpeakHelp() { const h = sc.querySelector('.sph'); if (h) h.remove(); }
function stopSpeak() { speakSeq++; markReading(null); if (TTS && speaking) { try { TTS.stop(); } catch (e) {} } if (audioEl) { audioEl.pause(); } if (CAN_SPEAK && (speechSynthesis.speaking || speechSynthesis.pending)) speechSynthesis.cancel(); setSpeakBtn(false); }

// 語の札（下から出るシート）
const sheet = document.getElementById('sheet'), sc = document.getElementById('sc'), pn = sheet.querySelector('.pn');
function dgOf(id) { const x = TERMS[id]; return x && x[11] ? '<div class="dgm">' + dgSvg(x[11], 's' + id, x[0]) + '</div>' : ''; }
let sheetId = null;
function openSheet(id) {
  sheetId = id;
  const [t, yomi, en, f, ad, one, detail, rels, note, g, use, , enb] = TERMS[id];
  const [, , c, tint] = GROUPS[g];
  pn.style.setProperty('--ch', c); pn.style.setProperty('--tint', tint);
  const rd = READ.has(t);
  stopSpeak();
  curSpeak = { id, t, yomi, en, one, detail, use, enb, rels: rels.map(r => TERMS[r][1] || TERMS[r][0]) };
  sc.innerHTML = `<button class="xc" type="button" aria-label="閉じる"></button>${(CAN_SPEAK || TTS) ? '<button class="sp" type="button" aria-label="読み上げ"></button>' : ''}<div class="t">${esc(t)}</div>${yomi ? `<div class="r">${esc(yomi)}</div>` : ''}<div class="en">${esc(en)}</div>
    <div class="tags"><span>${esc(f)}</span>${ad ? `<span class="ad">${esc(ad)} 追加</span>` : ''}</div>
    ${dgOf(id)}<div class="dt">${esc(one)}${esc(detail)}</div>${enb ? `<div class="us enb" lang="en"><b>English</b>${esc(enb)}</div>` : ''}
    <h4>関連語</h4><div class="rels">${rels.map(r => `<button data-open="${r}">${esc(TERMS[r][0])}</button>`).join('')}</div>
    ${note ? `<div class="nt">※ ${esc(note)}</div>` : ''}
    <div class="acts"><button class="nx">次へ</button><button class="rd lvb" data-lvb="${esc(t)}"></button></div>`;
  applyRead(sc); sheet.classList.add('on'); sheet.setAttribute('aria-hidden', 'false'); pn.scrollTop = 0;
}
// 次へ：いまの一覧（絞り込み・検索の結果）で、次に並んでいる語を開く
function nextId(id) {
  // 一覧の並び順で、今の語より後ろにある「いま表示されている語」を選ぶ。
  // 絞り込み中（例：1回目）に読み終えた語は回数が増えて一覧から消えるが、その位置から続きを探すので、ほかの回数の語に飛ばない
  const all = [...document.querySelectorAll('#m .tm[data-id]')];
  const anyVis = all.some(el => el.offsetParent !== null);
  const narrowed = (typeof filter !== 'undefined' && filter !== 'all') || ((document.getElementById('q') || {}).value || '').trim() !== '';
  if (!anyVis && narrowed) return null;   // 絞り込んだ語を読み終えたら止まる（ほかの語に進まない）
  if (!anyVis) { const i = IDS.indexOf(id); return i >= 0 && i + 1 < IDS.length ? IDS[i + 1] : null; }
  const i = all.findIndex(el => el.dataset.id === id);
  if (i < 0) return null;
  for (let k = i + 1; k < all.length; k++) if (all[k].offsetParent !== null) return all[k].dataset.id;
  return null;
}

// ===== 連続再生：読み上げ → 読んだにする → 自動で次の語へ。一時停止・再開できる =====
let AUTO = false, PAUSED = false, lastAuto = null;
const autoBtn = document.getElementById('autoPlay');
function paintAuto() {
  if (autoBtn) { autoBtn.textContent = AUTO ? '■ 一時停止' : PAUSED ? '▶ 続きから' : '▶ 連続再生'; autoBtn.classList.toggle('on', AUTO || PAUSED); }
  const c = sc.querySelector('.ast');
  if (c) { c.textContent = AUTO ? '連続再生中 ・ ■ 一時停止' : PAUSED ? '一時停止中 ・ ▶ 再開' : '▶ ここから連続再生'; c.classList.toggle('ps', !AUTO); }
}
function setAuto(on) { AUTO = on; if (on) PAUSED = false; paintAuto(); }
function addChip() { if (!sc.querySelector('.ast')) sc.insertAdjacentHTML('afterbegin', '<button class="ast" type="button"></button>'); paintAuto(); }
// 説明の画面には、いつも連続再生の帯を出す（開いた語から始められる）
let autoOpening = false;
{ const _open = openSheet; openSheet = function (id) {
    // 連続再生中に、一覧や関連語から別の語を開いたら、その語から読み直して続ける
    const jump = AUTO && !autoOpening && id !== sheetId;
    if (jump) stopSpeak();
    _open(id); addChip();
    if (jump) { lastAuto = id; if (curSpeak) markSpoken(curSpeak.t); startSpeak(); }
  }; }
function autoSpeak(id) {
  autoOpening = true; try { openSheet(id); } finally { autoOpening = false; } lastAuto = id; addChip();
  if (curSpeak) markSpoken(curSpeak.t);
  startSpeak();
}
function pauseAuto() { if (!AUTO) return; AUTO = false; PAUSED = true; lastAuto = sheetId || lastAuto; stopSpeak(); paintAuto(); }
function resumeAuto(id) { setAuto(true); autoSpeak(id || lastAuto); }
function speakDone(my) {
  if (!AUTO || my !== speakSeq) return;
  setTimeout(() => {
    if (!AUTO || my !== speakSeq) return;
    const n = nextId(sheetId);
    if (n) autoSpeak(n); else { AUTO = false; PAUSED = false; lastAuto = null; paintAuto(); closeSheet(); }
  }, 700);
}
if (autoBtn) autoBtn.onclick = () => {
  if (AUTO) { pauseAuto(); return; }
  if (PAUSED && lastAuto) { resumeAuto(lastAuto); return; }
  const vis = [...document.querySelectorAll('#m .tm[data-id]')].filter(el => el.offsetParent !== null);
  // 画面に見えている最初の語から始める（説明を開いていれば、その語から）
  const first = sheet.classList.contains('on') && sheetId ? sheetId
    : ((vis.find(el => el.getBoundingClientRect().bottom > 80) || vis[0] || {}).dataset || {}).id || IDS[0];
  resumeAuto(first);
};
function closeSheet() { if (AUTO) pauseAuto(); stopSpeak(); sheet.classList.remove('on'); sheet.setAttribute('aria-hidden', 'true'); }
sc.addEventListener('click', ev => {
  if (ev.target.closest('.sp')) {
    if (speaking) { if (AUTO) pauseAuto(); else stopSpeak(); return; }
    // 読み上げたら読んだ回数を1つ増やす（5回目で止まる）
    if (curSpeak) markSpoken(curSpeak.t);
    startSpeak(); return;
  }
  const o = ev.target.closest('[data-open]'); if (o) { openSheet(o.dataset.open); return; }
  // 札の左のボタン：理解度を切り替える
  const lb = ev.target.closest('[data-lvb]'); if (lb) { const t = lb.dataset.lvb; setLv(t, (lv(t) + 1) % (MAXLV + 1)); return; }
  if (ev.target.closest('.ast')) { if (AUTO) pauseAuto(); else resumeAuto(sheetId); return; }
  if (ev.target.closest('.xc') || ev.target.closest('.cl')) { closeSheet(); return; }
  if (ev.target.closest('.nx')) { const wasAuto = AUTO; if (AUTO) pauseAuto(); const n = nextId(sheetId); if (n) { openSheet(n); if (wasAuto) resumeAuto(n); else if (PAUSED) { lastAuto = n; addChip(); } } else closeSheet(); }
});
sheet.querySelector('.bd').onclick = closeSheet;
let y0 = null;
pn.addEventListener('touchstart', ev => y0 = pn.scrollTop <= 0 ? ev.touches[0].clientY : null, { passive: true });
pn.addEventListener('touchend', ev => { if (y0 !== null && ev.changedTouches[0].clientY - y0 > 70) closeSheet(); y0 = null; });
document.querySelector('#m main').addEventListener('click', ev => {
  const lp = ev.target.closest('.tm [data-lv]'); if (lp) { const t = lp.dataset.lv; setLv(t, (lv(t) + 1) % (MAXLV + 1)); return; }
  const op = ev.target.closest('.tm .op'); if (op) openSheet(op.closest('.tm').dataset.id);
});

// ===== 思い出す・違いを比べる（スマホ表示の下のタブ） =====
const KR = 'sdg-recall-v1', KP = 'sdg-pairs-v1';
const loadJ = (k, d) => { try { return JSON.parse(localStorage.getItem(k)) || d; } catch (e) { return d; } };
const saveJ = (k, v) => { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) {} touchLocal(); };
let RC = loadJ(KR, null) || loadJ('sdg-proto-recall-v1', {}), PK = loadJ(KP, null) || loadJ('sdg-proto-pairs-v1', {});
const srcSel = document.getElementById('src'), fldSel = document.getElementById('fld'), cardbox = document.getElementById('cardbox');
fldSel.innerHTML = '<option value="">すべての分野</option>' + FIELDS.map(f => `<option>${esc(f)}</option>`).join('');
let deck = [], dpos = 0, okN = 0;
function buildDeck() {
  const sv = srcSel.value, f = fldSel.value;
  deck = IDS.filter(id => { const x = TERMS[id]; if (f && x[3] !== f) return false;
    if (sv === '1') return lv(x[0]) === 1; if (sv === 'ng') return (RC[x[0]] || {}).last === 'ng'; if (sv === 'new') return isNew(x[4]); return true; });
  for (let i = deck.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [deck[i], deck[j]] = [deck[j], deck[i]]; }
  dpos = 0; okN = 0; document.getElementById('dcnt').textContent = `${deck.length}語をランダムな順で出します`; drawCard();
}
function drawCard() {
  if (!deck.length) { cardbox.innerHTML = `<div class="done"><b>出す語がありません</b>${srcSel.value === '1' ? '一覧で「読んだ」にした語が、ここに出ます。' : '条件を変えてみてください。'}</div>`; return; }
  if (dpos >= deck.length) { cardbox.innerHTML = `<div class="done"><b>おつかれさまでした</b>${deck.length}語のうち ${okN}語を「分かった」にしました。<br><br><button class="again" type="button">もう一度</button></div>`; cardbox.querySelector('.again').onclick = buildDeck; return; }
  const id = deck[dpos], x = TERMS[id], c = GROUPS[x[9]][2];
  cardbox.innerHTML = `<div class="card" style="border-top-color:${c}"><div class="pos"><span>${dpos + 1} / ${deck.length}</span><span>${esc(x[3])}</span></div>
  <div class="q">${esc(x[0])}</div><div class="en">${esc(x[2])}</div>
  <div class="ask">どんな意味か、頭の中で説明してみてから、下のボタンで答えを見てください。</div>
  <div class="ans">${esc(x[5])}${esc(x[6])}<div class="rel">関連語：${x[7].map(r => esc(TERMS[r][0])).join('、')}</div></div>
  <div class="acts"><button class="reveal" type="button">答えを見る</button></div></div>`;
  cardbox.querySelector('.reveal').onclick = () => { const cd = cardbox.querySelector('.card'); cd.classList.add('open');
    cd.querySelector('.acts').innerHTML = '<button class="ng" type="button">あいまい</button><button class="ok" type="button">分かった</button>';
    cd.querySelector('.ng').onclick = () => markCard(x[0], 'ng'); cd.querySelector('.ok').onclick = () => markCard(x[0], 'ok'); };
}
function markCard(t, r) { const o = RC[t] || { ok: 0, ng: 0 }; o[r]++; o.last = r; o.at = Date.now(); RC[t] = o; saveJ(KR, RC);
  if (r === 'ok') { setLv(t, 2); okN++; } else if (lv(t) === 0) setLv(t, 1);
  dpos++; drawCard(); scrollTo(0, 0); }
srcSel.onchange = buildDeck; fldSel.onchange = buildDeck;
function drawPairs() { document.getElementById('pairs').innerHTML = PAIRS.map(([a, b2, d], i) => { const A = TERMS[ID_OF[a]], Bt = TERMS[ID_OF[b2]];
  return `<div class="pair"><div class="two"><div class="side" data-open="${ID_OF[a]}"><b>${esc(a)}</b><span>${esc(A[5])}</span></div><div class="side" data-open="${ID_OF[b2]}"><b>${esc(b2)}</b><span>${esc(Bt[5])}</span></div></div>
  <div class="diff"><i>違い：</i>${esc(d)}</div><div class="pk"><button type="button" data-pi="${i}" class="${PK[i] ? 'on' : ''}">${PK[i] ? '✓ 分かった' : '分かった'}</button></div></div>`; }).join(''); }
document.getElementById('pairs').addEventListener('click', ev => {
  const o = ev.target.closest('[data-open]'); if (o) { openSheet(o.dataset.open); return; }
  const bt = ev.target.closest('[data-pi]'); if (!bt) return; const i = bt.dataset.pi; PK[i] = !PK[i]; saveJ(KP, PK);
  if (PK[i]) PAIRS[i].slice(0, 2).forEach(t => { if (lv(t) === 0) setLv(t, 1); }); drawPairs(); });
const TABV = { list: 'mv-list', card: 'mv-card', cmp: 'mv-cmp' };
document.getElementById('mtabs').addEventListener('click', ev => { const bt = ev.target.closest('button'); if (!bt) return;
  document.querySelectorAll('#mtabs button').forEach(x => x.classList.remove('on')); bt.classList.add('on');
  for (const k in TABV) document.getElementById(TABV[k]).hidden = k !== bt.dataset.v;
  B.classList.toggle('mt-other', bt.dataset.v !== 'list'); fixH();
  if (bt.dataset.v === 'card') buildDeck(); if (bt.dataset.v === 'cmp') drawPairs(); scrollTo(0, 0); });

// ===== 理解度の記録のバックアップ（書き出し・読み込み） =====
const bk = document.getElementById('bk'), bkMsg = document.getElementById('bkMsg'), bkText = document.getElementById('bkText');
const BOOK_ID = 'sekaiichi-sysdev-yogo';
function exportData() { const lvS = {}; Object.keys(LV).sort().forEach(t => lvS[t] = LV[t]); return JSON.stringify({ book: BOOK_ID, version: 3, exported: new Date().toISOString(), count: READ.size, level: lvS }); }
function openBk() { bk.hidden = false; bkMsg.textContent = ''; bk.querySelector('.bks').textContent = `いま、${READ.size}語に理解度の記録があります（全${IDS.length}語）。` + (SYNC.on ? '記録はあなたのアカウントに保存され、本の新しい版や、ほかの端末で開いても引き継がれます。念のための控えとして、書き出しもできます。' : '記録はこのブラウザの中にだけ保存されています。公開ページ（claude.aiのリンク）で開くと、記録がアカウントに保存され、新しい版でも引き継がれます。書き出しておくと、ほかの端末に移したり、消えたときに戻したりできます。'); }
function closeBk() { bk.hidden = true; }
document.querySelectorAll('.bkopen').forEach(b => b.onclick = openBk);
document.getElementById('bkClose').onclick = closeBk;
bk.addEventListener('click', ev => { if (ev.target === bk) closeBk(); });
document.getElementById('bkSave').onclick = () => {
  try {
    const blob = new Blob([exportData()], { type: 'application/json' });
    const a = document.createElement('a'); a.href = URL.createObjectURL(blob);
    const d = new Date(); a.download = `システム開発の用語_理解度_${d.getFullYear()}${String(d.getMonth() + 1).padStart(2, '0')}${String(d.getDate()).padStart(2, '0')}.json`;
    document.body.appendChild(a); a.click(); a.remove(); setTimeout(() => URL.revokeObjectURL(a.href), 2000);
    bkMsg.textContent = `${READ.size}語の記録をファイルに保存しました。保存されないときは「文字列をコピー」を使ってください。`;
  } catch (e) { bkMsg.textContent = 'この画面ではファイルに保存できません。「文字列をコピー」を使ってください。'; }
};
document.getElementById('bkCopy').onclick = async () => {
  const txt = exportData();
  let ok = false;
  try { if (navigator.clipboard && window.isSecureContext) { await navigator.clipboard.writeText(txt); ok = true; } } catch (e) {}
  if (!ok) { bkText.value = txt; bkText.select(); try { ok = document.execCommand('copy'); } catch (e) {} }
  bkMsg.textContent = ok ? `${READ.size}語の記録を文字列でコピーしました。メモなどに貼って保存してください。` : '自動でコピーできませんでした。下の枠の文字列を長押しして、すべて選択してコピーしてください。';
  if (!ok) { bkText.value = txt; bkText.focus(); bkText.select(); }
};
function importText(txt) {
  txt = String(txt || '').trim();
  let data = null, partial = false;
  try { data = JSON.parse(txt); } catch (e) { data = null; }
  let list = [], lvIn = {};
  if (data && typeof data === 'object') {
    if (data.book && data.book !== BOOK_ID) { bkMsg.textContent = '別の本の記録のデータです。'; return; }
    if (Array.isArray(data)) list = data;
    if (Array.isArray(data.read)) list = data.read;
    if (data.level && typeof data.level === 'object') { lvIn = data.level; list = list.concat(Object.keys(data.level)); }
  } else {
    // 途中で切れた文字列でも、読み取れた語は拾う（メモやメッセージに貼ると、長い文字列は切れることがある）
    if (/"book"\s*:\s*"/.test(txt) && !txt.includes('"' + BOOK_ID + '"')) { bkMsg.textContent = '別の本の記録のデータです。'; return; }
    const re = /"((?:[^"\\]|\\.)*)"(\s*:\s*([1-5]))?/g; let mt;
    while ((mt = re.exec(txt))) { let t; try { t = JSON.parse('"' + mt[1] + '"'); } catch (e) { continue; }
      if (ID_OF[t]) { list.push(t); if (mt[3]) lvIn[t] = Math.max(+mt[3], lvIn[t] || 0); } }
    partial = true;
  }
  list = [...new Set(list.filter(t => typeof t === 'string'))];
  const known = list.filter(t => ID_OF[t]);
  const unknown = list.length - known.length;
  if (!known.length) { bkMsg.textContent = '読み込めませんでした。書き出したときの文字列を、最初から最後までそのまま貼り付けてください。'; return; }
  const mode = (bk.querySelector('input[name=bkmode]:checked') || {}).value || 'merge';
  const before = READ.size;
  if (mode === 'replace') { for (const t in LV) delete LV[t]; }
  known.forEach(t => { const v = Math.min(MAXLV, Math.max(1, +lvIn[t] || 1)); if (v > lv(t)) LV[t] = v; });
  saveRead(); applyRead(document); updateProgress();
  bkMsg.textContent = (partial ? '文字列が途中で切れていたため、読み取れた語だけを読み込みました。' : '') +
    `${known.length}語を読み込みました（${mode === 'replace' ? '置き換え' : '足し合わせ'}）。記録のある語は ${before}語 → ${READ.size}語 になりました。` +
    (unknown ? `本にない語 ${unknown}件は読み飛ばしました。` : '') +
    (partial ? '切れた部分の語と読んだ回数の記録は戻せていません。元のファイルか、切れていない文字列があれば、もう一度読み込んでください。' : '');
}
document.getElementById('bkLoad').onclick = () => { if (!bkText.value.trim()) { bkMsg.textContent = '枠に文字列を貼り付けてから押してください。'; return; } importText(bkText.value); };
document.getElementById('bkFile').onchange = ev => { const f = ev.target.files[0]; if (!f) return; const r = new FileReader(); r.onload = () => importText(String(r.result)); r.readAsText(f); ev.target.value = ''; };
addEventListener('keydown', ev => { if (ev.key === 'Escape' && !bk.hidden) closeBk(); });

// ===== 記録をアカウントに保存（公開ページで開いたとき） =====
// 公開ページでは、本人だけが読み書きできる場所（data/users/<id>/progress）に記録を置く。
// 本を新しい版に更新しても、ほかの端末で開いても、同じ記録が残る。HTMLファイルとして開いたときは何もしない。
var SYNC = { on: false, ref: null, timer: null, busy: false, again: false };
function localUpdated() { try { return +localStorage.getItem('sdg-updated') || 0; } catch (e) { return 0; } }
function touchLocal() { try { localStorage.setItem("sdg-updated", String(Date.now())); } catch (e) {} if (typeof SYNC !== "undefined" && SYNC && SYNC.on) pushSoon(); }
function snapshot() { return { v: 1, updated: localUpdated() || Date.now(), level: LV, recall: RC, pairs: PK }; }
function pushSoon() { clearTimeout(SYNC.timer); SYNC.timer = setTimeout(pushNow, 1200); }
async function pushNow() {
  if (!SYNC.on) return; if (SYNC.busy) { SYNC.again = true; return; }
  SYNC.busy = true;
  try { await SYNC.ref.set(JSON.parse(JSON.stringify(snapshot()))); } catch (e) {}
  SYNC.busy = false; if (SYNC.again) { SYNC.again = false; pushSoon(); }
}
function replaceInPlace(dst, src) { for (const k in dst) delete dst[k]; for (const k in (src || {})) dst[k] = src[k]; }
async function initSync() {
  if (!window.claude || typeof window.claude.use !== 'function') return;
  try {
    const db = await window.claude.use('db'), user = await window.claude.use('user');
    if (!db || !user) return;
    const id = await user.id(); if (!id) return;
    SYNC.ref = db.collection('data/users/' + id).doc('progress');
    const got = await Promise.race([SYNC.ref.get(), new Promise(r => setTimeout(() => r('timeout'), 10000))]);
    if (got === 'timeout') return;
    const remote = got && typeof got.data === 'function' ? got.data() : got;
    SYNC.on = true;
    if (remote && remote.level && (+remote.updated || 0) > localUpdated()) {   // サーバーのほうが新しい：サーバーの記録を使う
      replaceInPlace(LV, remote.level); replaceInPlace(RC, remote.recall); replaceInPlace(PK, remote.pairs);
      try { localStorage.setItem(KEYL, JSON.stringify(LV)); localStorage.setItem(KEY, JSON.stringify(Object.keys(LV)));
            localStorage.setItem(KR, JSON.stringify(RC)); localStorage.setItem(KP, JSON.stringify(PK)); localStorage.setItem('sdg-updated', String(remote.updated)); } catch (e) {}
      applyRead(document); updateProgress(); apply();
    } else if (Object.keys(LV).length || Object.keys(RC).length || Object.keys(PK).length) {   // 端末のほうが新しい：サーバーへ送る
      pushNow();
    }
  } catch (e) { SYNC.on = false; }
}
initSync();

applyRead(document); updateProgress(); apply();
fixH();
})();
