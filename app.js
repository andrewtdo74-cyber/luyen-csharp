/* Luyen C# - dashboard tu hoc C#. Khong framework, du lieu trong data/lessons.json, tien do trong localStorage. */
{
'use strict';
const KEY = 'luyen-csharp:v1';
const $ = (s, el = document) => el.querySelector(s);
const $$ = (s, el = document) => [...el.querySelectorAll(s)];
const esc = v => String(v ?? '').replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
const pad = n => String(n).padStart(2, '0');
const dstr = d => `${d.getFullYear()}-${pad(d.getMonth() + 1)}-${pad(d.getDate())}`;
const today = () => dstr(new Date());
const parseD = s => { const [y, m, d] = s.split('-').map(Number); return new Date(y, m - 1, d); };
const addDays = (s, n) => { const d = parseD(s); d.setDate(d.getDate() + n); return dstr(d); };
const ym = s => s.slice(0, 7);
const daysBetween = (a, b) => Math.round((parseD(b) - parseD(a)) / 864e5);
function hashStr(s) { let h = 2166136261; for (const c of s) { h ^= c.charCodeAt(0); h = Math.imul(h, 16777619); } return h >>> 0; }
function rng(seed) { let a = hashStr(seed); return () => { a |= 0; a = a + 0x6D2B79F5 | 0; let t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }
function shuffle(arr, r) { const a = arr.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(r() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; }

/* ---------- Trang thai ---------- */
let storageOk = true;
function blank() {
  return { schema: 1, settings: { reminder: '20:00', notify: false, name: '', theme: 'auto', startDate: today() },
    lessons: {}, ex: {}, lt: {}, log: {}, days: {}, unlocked: [], tests: {}, learnLevel: 0, hwFilter: 'all', notified: '' };
}
function load() {
  try { const raw = localStorage.getItem(KEY); if (raw) return Object.assign(blank(), JSON.parse(raw)); }
  catch (e) { storageOk = false; }
  return blank();
}
let S = load();
let saveT = 0;
function save(now) { // now = vua xong mot viec: luu ngay va dua len kho chung som (xem "Nhip ghi")
  if (now) SY.gap = 1;
  clearTimeout(saveT);
  const go = () => { syncTrack(); persist(); syncSchedule(); };
  if (now) go(); else saveT = setTimeout(go, 400);
}
function persist() { try { localStorage.setItem(KEY, JSON.stringify(S)); } catch (e) { storageOk = false; flash(); } }
function flash() {
  const f = $('#flash');
  if (!storageOk) { f.hidden = false; f.textContent = 'Trình duyệt này đang chặn bộ nhớ (ví dụ chế độ ẩn danh), nên tiến độ sẽ mất khi đóng trang. Hãy mở bằng cửa sổ thường, hoặc Xuất tiến độ ở tab Thống kê trước khi đóng.'; }
}
const exS = id => (S.ex[id] ||= { status: 'new', attempts: 0, hints: 0, lessonOpen: false, solution: false, quizWrong: 0, timeSec: 0 });
function logDone(entry, date = today()) { const a = (S.log[date] ||= []); if (!a.includes(entry)) a.push(entry); }

/* ---------- Du lieu bai hoc ---------- */
let D, LV = {}, LS = {}, EX = {};
const exOf = (lid, part) => D.exercises.filter(e => e.lesson === lid && (!part || e.part === part));
const levelEx = n => D.exercises.filter(e => e.level === n);
const keyOf = n => D.exercises.find(e => e.level === n && e.key);
const lessonDone = lid => !!S.lessons[lid];
const exDone = id => S.ex[id]?.status === 'done';
const isHW = e => e.part === 'homework';
const isDrill = e => e?.part === 'drill';
const scored = e => isHW(e) || isDrill(e); // bai tinh diem, mo tro giup bi tru diem

function levelUnlocked(n) {
  const L = LV[n]; if (!L || L.upcoming) return false;
  if (n === 0 || S.unlocked.includes(n)) return true;
  if (n === 1) return LV[0].lessons.every(lessonDone);
  const k = keyOf(n - 1);
  const ok = !!k && S.ex[k.id]?.status === 'done' && S.ex[k.id].mode === 'independent' && KeHoach.tiLeSai(S, D, n - 1).ok;
  if (ok) { S.unlocked.push(n); save(); } // da mo thi giu, khong khoa lai khi ti le sai thay doi
  return ok;
}
function levelComplete(n) {
  const L = LV[n]; if (!L || L.upcoming) return false;
  if (!L.lessons.every(lessonDone)) return false;
  const k = keyOf(n); return !k || (exDone(k.id) && S.ex[k.id].mode === 'independent');
}
function levelPct(n) {
  const L = LV[n]; if (!L || L.upcoming) return 0;
  const hw = levelEx(n).filter(e => isHW(e) && !e.extra);
  const total = L.lessons.length + hw.length;
  const done = L.lessons.filter(lessonDone).length + hw.filter(e => exDone(e.id)).length;
  return total ? done / total : 0;
}
function currentLevel() {
  for (const L of D.levels) { if (L.upcoming) break; if (levelUnlocked(L.n) && !levelComplete(L.n)) return L.n; }
  const open = D.levels.filter(l => !l.upcoming && levelUnlocked(l.n)); return open.length ? open[open.length - 1].n : 0;
}
function lessonReady(lid) { return exOf(lid, 'guided').every(e => exDone(e.id)); }
function homeworkOpen(e) { return levelUnlocked(e.level) && lessonDone(e.lesson); }

/* ---------- Diem, cap bac ---------- */
function base(e) {
  const d = Math.max(1, Math.min(3, e.difficulty || 1)) - 1;
  if (e.type === 'task') return 5;
  if (e.type === 'quiz' || e.type === 'read') return [5, 10, 15][d];
  return [10, 20, 35][d];
}
function penalty(e, st) {
  if (st.solution) return 1;
  let p = 0;
  if (st.hints >= 1) p += .2;
  if (st.hints >= 2) p += .1 * (st.hints - 1);
  if (st.lessonOpen) p += .2;
  return Math.min(1, p);
}
function totalXP() {
  let xp = 0;
  for (const st of Object.values(S.ex)) xp += (st.points || 0) + (st.reviewPts || 0);
  xp += Object.values(S.days).filter(d => d.met).length * 15;
  for (const [k, t] of Object.entries(S.tests)) if (t.attempts?.some(a => a.passed)) xp += k[0] === 'L' ? 100 : 200; // L<n>: kiem tra cuoi level
  return Math.round(xp);
}
const RANKS = [[0, 'Tập sự'], [300, 'Intern'], [900, 'Junior'], [1800, 'Middle'], [3000, 'Senior']];
const rankOf = xp => RANKS.filter(r => xp >= r[0]).pop()[1];

/* ---------- Ke hoach ngay ---------- */
function reviewsDue(date) {
  return Object.values(EX).filter(e => { const st = S.ex[e.id]; return st?.status === 'done' && st.review && st.review.due <= date; })
    .sort((a, b) => (S.ex[b.id].mode === 'solution') - (S.ex[a.id].mode === 'solution') || S.ex[a.id].review.due.localeCompare(S.ex[b.id].review.due));
}
function nextLessons() {
  const out = [];
  for (const L of D.levels) { if (L.upcoming || !levelUnlocked(L.n)) continue; for (const lid of L.lessons) if (!lessonDone(lid)) out.push(lid); }
  return out;
}
function pendingHW() { const p = D.exercises.filter(e => isHW(e) && homeworkOpen(e) && !exDone(e.id)); return p.filter(e => !e.extra).concat(p.filter(e => e.extra)); }
// Ke hoach ngay: uu tien ban Claude soan luc 23:30 (data/ke-hoach.json), neu khong co thi tu soan bang cung thuat toan (ke-hoach.js).
let K = { plans: {} };
function claudePlan(date) {
  const p = K.plans?.[date]; if (!p?.plan) return null;
  return p.plan.filter(it => it.t === 'lesson' ? LS[it.id] : EX[it.id]);
}
function makeDay(date) {
  const cp = claudePlan(date), r = KeHoach.lapKeHoach(S, D, date);
  const plan = cp || r.plan, p = K.plans?.[date];
  return { goal: plan.length, plan, met: false, src: cp ? 'claude' : 'auto', moi: plan.some(x => x.t === 'lesson'), note: cp ? (p.note || '') : '', ghichu: cp ? (p.ghichu || []) : r.ghichu,
    drills: plan.filter(x => x.t === 'drill').map(x => x.id) };
}
function ensureDay(date = today()) {
  let day = S.days[date];
  const untouched = d => !d.plan.some(it => itemDone(it, date)) && !(S.log[date] || []).length;
  // ke hoach tu soan lap truoc khi tai xong tien do (trinh duyet moi): co bai hoc da xong tu hom truoc -> soan lai
  const cu = d => d.src === 'auto' && !(S.log[date] || []).length && d.plan.some(it => it.t === 'lesson' && S.lessons[it.id] < date);
  if (!day?.plan || cu(day) || (!day.src && untouched(day)) || (day.src === 'auto' && claudePlan(date) && untouched(day))) {
    day = S.days[date] = makeDay(date);
    save();
  }
  return day;
}

/* ---------- Luyen ngau nhien: mau bai + nhieu boi canh ---------- */
// Moi mau (D.drills) luyen mot ky nang; moi dong VAL la mot boi canh khac -> bai cu the "<mau>.<k>".
const fillVars = (s, vars, vals) => s == null ? s : s.replace(/\{\{(\w+)\}\}/g, (m, k) => { const i = vars.indexOf(k); return i < 0 ? m : vals[i]; });
const variantsOf = t => t.vals.map((_, k) => `${t.id}.${k + 1}`);
function expandDrills() {
  for (const t of D.drills || []) {
    t.vals.forEach((v, k) => {
      const e = { id: `${t.id}.${k + 1}`, tpl: t.id, part: 'drill', type: t.type, lesson: t.lesson, needs: t.needs, mix: !!t.mix, parts: t.parts,
        level: LS[t.lesson]?.level ?? 0, difficulty: t.difficulty, pasteCheck: !!t.pasteCheck, hints: (t.hints || []).map(h => fillVars(h, t.vars, v)) };
      for (const f of ['title', 'task', 'starter', 'expect', 'solution']) if (t[f]) e[f] = fillVars(t[f], t.vars, v);
      EX[e.id] = e;
    });
  }
}
const drillOpen = e => (e.needs || [e.lesson]).every(lessonDone);
function drillScope() {
  const learned = D.lessons.filter(l => l.level > 0 && lessonDone(l.id));
  return learned.length ? learned[learned.length - 1] : null;
}
function pickDrill(date, salt = 0) {
  const assigned = new Set(Object.values(S.days).flatMap(d => d.drills || []));
  const recent = new Set();
  for (let i = 0; i <= 3; i++) (S.days[addDays(date, -i)]?.drills || []).forEach(id => recent.add(EX[id]?.tpl));
  const latest = drillScope()?.id;
  const cand = [];
  for (const t of D.drills || []) {
    if (!t.needs.every(lessonDone)) continue;
    // thu tu boi canh co dinh theo mau, lan luot dung boi canh chua gap
    const v = shuffle(variantsOf(t), rng('v' + t.id)).find(id => !assigned.has(id) && !S.ex[id]);
    if (!v) continue;
    let w = 1;
    if (t.lesson === latest) w += 2;   // uu tien kien thuc vua hoc
    if (t.mix) w += 2;                 // bai tong hop dai hon
    if (recent.has(t.id)) w *= .15;    // tranh lap lai cung dang bai may ngay lien
    cand.push([v, w]);
  }
  if (!cand.length) return null;
  let x = rng(`drill${date}:${salt}`)() * cand.reduce((s, c) => s + c[1], 0);
  for (const [v, w] of cand) { x -= w; if (x <= 0) return v; }
  return cand[cand.length - 1][0];
}
function moreDrill() {
  const day = ensureDay(), date = today();
  const v = pickDrill(date, (day.drills || []).length + 1 + day.plan.length);
  if (!v) return toast('Đã dùng hết kho bài luyện cho phần bạn đã học — nhắn Claude để soạn thêm.');
  (day.drills ||= []).push(v); save(true); location.hash = '#' + hashFor(v);
}
function drillSection() {
  const day = ensureDay(), scope = drillScope();
  const box = $('#drills'); if (!box) return;
  if (!(D.drills || []).length) { box.innerHTML = ''; return; }
  if (!scope) { box.innerHTML = `<div class="sec"><h2>Luyện ngẫu nhiên</h2><p class="muted">Học xong bài đầu tiên của Level 1, mỗi ngày sẽ có 1 bài luyện bốc ngẫu nhiên từ phần bạn đã học.</p></div>`; return; }
  const inPlan = new Set(day.plan.map(x => x.id)), extra = (day.drills || []).filter(id => EX[id] && !inPlan.has(id));
  const past = Object.entries(S.days).filter(([d]) => d < today()).sort((a, b) => b[0].localeCompare(a[0]))
    .flatMap(([, d]) => d.drills || []).filter(id => EX[id]).slice(0, 40);
  const total = (D.drills || []).filter(t => t.needs.every(lessonDone)).reduce((s, t) => s + t.vals.length, 0);
  const used = new Set(Object.values(S.days).flatMap(d => d.drills || []));
  box.innerHTML = `<div class="sec"><h2>Luyện ngẫu nhiên</h2>
  <p class="muted" style="margin:0 0 10px;font-size:14.5px">Bốc thêm một bài chỉ dùng kiến thức tới bài <b>${esc(scope.title)}</b>. Còn ${total - [...used].filter(id => EX[id] && drillOpen(EX[id])).length}/${total} bài chưa gặp. Mở bài giải khi chưa làm xong thì bị trừ điểm.</p>
  ${extra.length ? `<div class="list">${extra.map(id => exRow(EX[id])).join('')}</div>` : ''}
  <div class="row" style="margin-top:10px"><button class="btn small ghost" data-drill-more>Bốc thêm 1 bài khác</button></div>
  ${past.length ? `<details class="xtra"><summary>Bài luyện các ngày trước · ${past.filter(exDone).length}/${past.length} đã làm</summary><div class="list">${past.map(id => exRow(EX[id])).join('')}</div></details>` : ''}</div>`;
}
function doneToday(date = today()) { return (S.log[date] || []).filter(x => !x.startsWith('g:')).length; }
function effGoal(day) { return Math.max(1, Math.min(day.goal, day.plan.length || day.goal)); }
function itemDone(it, date = today()) {
  const log = S.log[date] || [];
  if (it.t === 'lesson') return lessonDone(it.id);
  if (it.t === 'review') return log.includes('r:' + it.id);
  if (it.t === 'drill') return exDone(it.id);
  return exDone(it.id);
}
function refreshMet(date = today()) {
  const day = ensureDay(date);
  const met = doneToday(date) >= effGoal(day);
  if (met !== day.met) { day.met = met; save(); }
}
function streakInfo() {
  // dem lui tu hom nay; moi thang duoc 2 ngay nghi khong mat chuoi
  let cur = 0, d = today(), frozen = {};
  const metOn = x => S.days[x]?.met || S.lt.nhanh?.ngay?.[x]?.xong; // mot luot 10 phut cung giu chuoi
  if (!metOn(d)) d = addDays(d, -1);
  const start = S.settings.startDate || today();
  for (let i = 0; i < 400 && d >= start; i++) {
    if (metOn(d)) cur++;
    else { const m = ym(d); frozen[m] = (frozen[m] || 0) + 1; if (frozen[m] > 2) break; }
    d = addDays(d, -1);
  }
  let best = 0, run = 0, fz = {};
  for (let x = start; x <= today(); x = addDays(x, 1)) {
    if (metOn(x)) { run++; best = Math.max(best, run); }
    else if (x !== today()) { const m = ym(x); fz[m] = (fz[m] || 0) + 1; if (fz[m] > 2) run = 0; }
  }
  return { cur, best: Math.max(best, cur) };
}

/* ---------- Markdown + to mau C# ---------- */
const KW = 'abstract as base bool break byte case catch char checked class const continue decimal default delegate do double else enum event explicit extern false finally fixed float for foreach goto if implicit in int interface internal is lock long namespace new null object operator out override params private protected public readonly record ref return sbyte sealed short sizeof stackalloc static string struct switch this throw true try typeof uint ulong unchecked unsafe ushort using var virtual void volatile while get set init value async await yield or and not when with'.split(' ');
const TOK = new RegExp(String.raw`(\/\/[^\n]*)|(\/\*[\s\S]*?\*\/)|(\$?@?"(?:[^"\\\n]|\\.)*")|('(?:[^'\\\n]|\\.)')|(\b\d+(?:\.\d+)?[mMdDfFL]?\b)|(\b(?:${KW.join('|')})\b)`, 'g');
function hl(code, lang) {
  if (!/^(csharp|cs|c#)?$/i.test(lang || 'csharp')) return esc(code);
  let out = '', last = 0;
  code.replace(TOK, (m, c1, c2, s, ch, n, k, off) => {
    out += esc(code.slice(last, off));
    const cls = c1 || c2 ? 'c' : s || ch ? 's' : n ? 'nu' : 'k';
    out += `<span class="${cls}">${esc(m)}</span>`; last = off + m.length; return m;
  });
  return out + esc(code.slice(last));
}
const codeBlock = (code, lang) => `<div class="cb${lang === 'text' ? ' may' : ''}"><pre><code>${hl(code, lang === 'text' ? 'text' : lang)}</code></pre><button type="button" class="cp" data-copy>Sao chép</button></div>`;
function inline(s) {
  const codes = [];
  let t = esc(s).replace(/`([^`]+)`/g, (m, c) => { codes.push(c); return `\u0000${codes.length - 1}\u0000`; });
  t = t.replace(/\*\*([^*]+)\*\*/g, '<b>$1</b>').replace(/\[([^\]]+)\]\((https:\/\/[^)\s]+)\)/g, '<a href="$2" target="_blank" rel="noopener">$1</a>');
  return t.replace(/\u0000(\d+)\u0000/g, (m, i) => `<code>${codes[i]}</code>`);
}
function cells(row) { return row.trim().replace(/^\||\|$/g, '').split(/(?<!\\)\|/).map(c => c.trim().replace(/\\\|/g, '|')); }
const CALLOUT = { note: 'Ghi nhớ', warn: 'Cẩn thận', key: 'Quan trọng' }; // khoi luon mo (khong gap)
/* Khung keo so sanh ":::doi Chu thich" — cac dong truoc '---' la ben Sai, sau '---' la ben Dung.
   Dong 'NHAN: Truoc | Sau' doi nhan; 'NHANKQ: ...' doi nhan khung ket qua; dong '@@...' chi dung khi chay thu; 'NGOAILE: ...' loi khi chay (exception); 'LOI: ...' (do, khong chay), 'VANG: ...' (canh bao vang), 'KQ: ...' (ket qua chay, nhieu dong KQ = nhieu dong in ra);
   con lai la code C#, phan boc [[...]] (hoac ⟦...⟧ khi code co dau ngoac vuong) duoc gach do (ben Sai) hoac to xanh (ben Dung). */
function doiHTML(lines, cap) {
  let lab = ['Sai', 'Đúng'], nhanKQ = 'Kết quả chạy'; const sides = [[], []]; let k = 0;
  for (const l of lines) { let m;
    if (l.trim() === '---') { k = 1; continue; }
    if ((m = l.match(/^NHAN:\s*(.*?)\s*\|\s*(.*)$/))) { lab = [m[1], m[2]]; continue; }
    if ((m = l.match(/^NHANKQ:\s*(.*)$/))) { nhanKQ = m[1]; continue; }
    if (/^@@/.test(l)) continue; // dong chi de chay thu (tools/verify_doi.py), khong hien
    sides[k].push(l); }
  const codeLine = (l, cls) => l.split(/\[\[|\]\]|⟦|⟧/).map((seg, j) => j % 2 ? `<mark class="${cls}">${hl(seg, 'csharp')}</mark>` : hl(seg, 'csharp')).join('');
  const side = (L, i) => {
    const code = [], loi = [], vang = [], kq = [], nl = [];
    for (const l of L) { let m;
      if ((m = l.match(/^LOI:\s?(.*)$/))) loi.push(m[1]); else if ((m = l.match(/^VANG:\s?(.*)$/))) vang.push(m[1]);
      else if ((m = l.match(/^KQ:\s?(.*)$/))) kq.push(m[1]); else if ((m = l.match(/^NGOAILE:\s?(.*)$/))) nl.push(m[1]); else code.push(l); }
    while (code.length && !code[code.length - 1].trim()) code.pop();
    const cls = i ? 'fix' : 'bug';
    return `<div class="doi-s doi-${i ? 'b' : 'a'}"><span class="doi-tag">${i ? '✓' : '✗'} ${esc(lab[i])}</span>`
      + `<pre class="doi-code"><code>${code.map(l => codeLine(l, cls)).join('\n')}</code></pre>`
      + loi.map(t => `<div class="doi-msg bad"><b>Rider báo lỗi</b><code>${esc(t)}</code><small>Chương trình không chạy được</small></div>`).join('')
      + vang.map(t => `<div class="doi-msg warn"><b>Rider cảnh báo (gạch vàng)</b><code>${esc(t)}</code></div>`).join('')
      + (kq.length ? `<div class="doi-msg out"><b>${esc(nhanKQ)}</b><pre>${kq.map(esc).join('\n')}</pre></div>` : '')
      + nl.map(t => `<div class="doi-msg bad"><b>Chương trình dừng giữa chừng (lỗi khi chạy)</b><code>${esc(t)}</code></div>`).join('')
      + `</div>`;
  };
  return sliderHTML(side(sides[0], 0) + side(sides[1], 1), lab, cap);
}
/* Khung keo so sanh canh game ":::canh Chu thich": hinh truoc, dong '---', hinh sau (SVG mot dong hoac link anh https). 'NHAN: Truoc | Sau' doi nhan. */
function canhHTML(lines, cap) {
  let lab = ['Trước', 'Sau']; const im = ['', '']; let k = 0;
  for (const l of lines) { const m = l.match(/^NHAN:\s*(.*?)\s*\|\s*(.*)$/);
    if (m) lab = [m[1], m[2]]; else if (l.trim() === '---') k = 1; else im[k] += l; }
  const side = i => `<div class="doi-s canh-s doi-${i ? 'b' : 'a'}"><span class="doi-tag">${esc(lab[i])}</span>${/^https:/.test(im[i]) ? `<img src="${esc(im[i])}" alt="${esc(lab[i])}">` : im[i]}</div>`;
  return sliderHTML(side(0) + side(1), lab, cap, ' canh');
}
function sliderHTML(sides, lab, cap, cls = '') {
  return `<figure class="doi${cls}" style="--p:50%"><div class="doi-box">${sides}`
    + `<div class="doi-bar" aria-hidden="true"></div><span class="doi-knob" aria-hidden="true">&#8249;&#8250;</span>`
    + `<input type="range" class="doi-r" min="0" max="100" step="0.5" value="50" aria-label="Kéo sang trái để xem bản ${esc(lab[1])}, sang phải để xem bản ${esc(lab[0])}"></div>`
    + `<figcaption>${cap ? inline(cap) + ' · ' : ''}Kéo thanh giữa qua lại để so sánh</figcaption></figure>`;
}
/* Khung "Chay tung dong" ":::chay Chu thich": than khoi la 1 dong JSON do tools/build_chay.py ghi lai khi chay code that.
   { nhan, ban: [{ t: ten lua chon, c: code, s: [buoc] }] }; buoc: n giai thich, l [dong dau, dong cuoi], c [cot dau, cot cuoi] phan dang chay trong dong,
   v [[ten, kieu, gia tri]] cac hop sau buoc nay, o chu in them (\u0001...\u0002 la chu nguoi dung go), d 0/1 dieu kien sai/dung, g [lan lap ngoai, trong], w dang cho go, x loi */
const CHAY = new Map(); // khoa = JSON: nho buoc dang xem khi trang ve lai
let chayAuto = null;
function chayHTML(lines, cap) {
  const src = lines.join('\n'); let D0; try { D0 = JSON.parse(src); } catch (e) { return ''; }
  const id = 'chay-' + [...src].reduce((h, c) => (h * 31 + c.charCodeAt(0)) >>> 0, 7).toString(36);
  if (!CHAY.has(id)) CHAY.set(id, { ...D0, k: 0, i: 0 });
  return `<figure class="chay" data-chay="${id}" aria-label="Chạy từng dòng: ${esc(cap)}">${chayBody(id, cap)}</figure>`;
}
function chayCode(b, s) { // s = buoc dang xem (null: chua chay)
  const hoi = new Set(b.s.filter(x => x.d != null).map(x => x.l[0])); // chua san cho cho nhan Dung/Sai de dong code khong nhay
  return b.c.split('\n').map((l, n) => {
    const on = s && n >= s.l[0] && n <= s.l[1];
    const code = on && s.c && s.l[0] === s.l[1] ? hl(l.slice(0, s.c[0])) + `<mark>${hl(l.slice(...s.c))}</mark>` + hl(l.slice(s.c[1])) : hl(l);
    return `<span class="chay-l${on ? ' on' : ''}"${on && n === s.l[0] ? ' aria-current="step"' : ''}><i>${n + 1}</i><span>${code || ' '}</span>${on && n === s.l[0] && s.d != null ? `<b class="chay-d ${s.d ? 'ok' : 'no'}">${s.d ? 'Đúng' : 'Sai'}</b>` : hoi.has(n) ? '<b class="chay-d an" aria-hidden="true">Đúng</b>' : ''}</span>`;
  }).join('');
}
const chayOut = t => esc(t).replace(/\u0001([^\u0002]*)\u0002/g, '<span class="ty" title="Bạn gõ">$1</span>');
function chayBody(id, cap) {
  const T = CHAY.get(id), b = T.ban[T.k], n = b.s.length, s = T.i ? b.s[T.i - 1] : null, cu = T.i > 1 ? b.s[T.i - 2] : null;
  if (cap != null) T.cap = cap;
  const old = Object.fromEntries((cu?.v || []).map(v => [v[0], v[2]])), auto = chayAuto?.id === id;
  const boxes = (s?.v || []).map(([ten, kieu, gt]) => `<span class="chay-h${!(ten in old) || old[ten] !== gt ? ' moi' : ''}${gt == null ? ' rong' : ''}"><small>${esc(kieu)}</small><b>${gt == null ? 'trống' : esc(gt)}</b><em>${esc(ten)}</em></span>`).join('');
  const out = b.s.slice(0, T.i - 1 < 0 ? 0 : T.i - 1).map(x => x.o || '').join('');
  const full = b.s.map(x => x.o || '').join(''), rows = full.replace(/\n$/, '').split('\n').length + 1;
  const hasBox = T.ban.some(x => x.s.some(y => y.v.length));
  const vong = s?.g ? `<span class="chay-v">${s.g.length > 1 ? `Vòng ngoài lần ${s.g[0]} · vòng trong lần ${s.g[1]}` : `Vòng lặp lần ${s.g[0]}`}</span>` : '';
  const note = s ? inline(s.n) + (T.i === n ? ' <b class="chay-het">Hết chương trình.</b>' : '') : 'Chưa dòng nào chạy. Bấm <b>Bước tiếp</b> để máy chạy dòng đầu tiên.';
  return `<figcaption><b>Chạy từng dòng</b> ${inline(T.cap || '')}</figcaption>`
    + (T.ban.length > 1 ? `<div class="chay-c" role="group" aria-label="${esc(T.nhan || 'Chọn')}"><span>${esc(T.nhan || 'Chọn')}</span>${T.ban.map((x, k) => `<button type="button" data-chay-k="${k}" aria-pressed="${k === T.k}">${esc(x.t)}</button>`).join('')}</div>` : '')
    + `<div class="chay-g"><div class="chay-m"><pre class="chay-code"><code>${chayCode(b, s)}</code></pre>`
    + `<div class="chay-b"><button type="button" class="btn ghost small" data-chay-go="dau" ${T.i ? '' : 'disabled'} title="Về đầu">Về đầu</button><button type="button" class="btn ghost small" data-chay-go="lui" ${T.i ? '' : 'disabled'}>Lùi</button>`
    + `<button type="button" class="btn small" data-chay-go="tiep" ${T.i < n ? '' : 'disabled'}>Bước tiếp</button><button type="button" class="btn ghost small" data-chay-go="auto" aria-pressed="${auto}">${auto ? 'Dừng' : 'Tự chạy'}</button><span class="chay-n">Bước ${T.i}/${n}</span></div>`
    + `<div class="chay-t${s?.x ? ' loi' : ''}" aria-live="polite">${vong}<p>${note}</p></div></div>`
    + `<div class="chay-r">${hasBox ? `<div class="chay-p"><b class="chay-h1">Các hộp (biến)</b><div class="chay-hs">${boxes || '<span class="chay-e">Chưa có hộp nào</span>'}</div></div>` : ''}`
    + `<div class="chay-p"><b class="chay-h1">Màn hình kết quả</b><pre class="chay-o" style="min-height:${(rows * 1.6 + 1.3).toFixed(1)}em">${chayOut(out)}${s?.o ? `<span class="moi">${chayOut(s.o)}</span>` : ''}<span class="chay-cur${s?.w ? ' cho' : ''}" aria-hidden="true"></span></pre></div></div></div>`;
}
function chayDraw(id, focus) {
  document.querySelectorAll(`[data-chay="${id}"]`).forEach(f => { f.innerHTML = chayBody(id);
    if (focus && f === focus.f) { const q = [...f.querySelectorAll(focus.sel)].find(x => !x.disabled) || f.querySelector('[data-chay-go]:not(:disabled)'); q?.focus({ preventScroll: true }); } });
}
function chayStop() { if (chayAuto) { clearTimeout(chayAuto.t); const id = chayAuto.id; chayAuto = null; chayDraw(id); } }
function chayTick() { // tu chay: cau giai thich dai thi dung lau hon
  const id = chayAuto.id, T = CHAY.get(id), n = T.ban[T.k].s.length;
  if (![...document.querySelectorAll(`[data-chay="${id}"]`)].some(f => f.offsetParent)) { // da roi trang; cung mot khung co the vua o trang bai (dang an) vua o cua so noi
    chayAuto = null; return; }
  if (T.i >= n) return chayStop();
  T.i++; chayDraw(id); const s = T.ban[T.k].s[T.i - 1];
  chayAuto.t = setTimeout(chayTick, Math.max(1600, s.n.length * 38));
}
function chayClick(t) {
  const f = t.closest('[data-chay]'), id = f.dataset.chay, T = CHAY.get(id), go = t.dataset.chayGo, had = chayAuto?.id === id;
  chayStop();
  if (t.dataset.chayK != null) { T.k = +t.dataset.chayK; T.i = 0; return chayDraw(id, { f, sel: `[data-chay-k="${T.k}"]` }); }
  const n = T.ban[T.k].s.length;
  if (go === 'auto') { if (!had) { if (T.i >= n) T.i = 0; chayAuto = { id }; chayTick(); } }
  else T.i = go === 'dau' ? 0 : Math.max(0, Math.min(n, T.i + (go === 'lui' ? -1 : 1)));
  chayDraw(id, { f, sel: `[data-chay-go="${go}"]` });
}
function md(src) {
  const L = (src || '').split('\n'); const out = []; let i = 0;
  while (i < L.length) {
    const l = L[i]; let m;
    if (/^```/.test(l)) { const lang = l.slice(3).trim(); const b = []; i++; while (i < L.length && !/^```/.test(L[i])) b.push(L[i++]); i++; out.push(codeBlock(b.join('\n'), lang)); continue; }
    if ((m = l.match(/^:::(\w+)\s*(.*)$/))) { const b = []; i++; while (i < L.length && L[i].trim() !== ':::') b.push(L[i++]); i++;
      if (m[1] === 'fig') { out.push(`<figure class="fig">${b.join('\n')}${m[2] ? `<figcaption>${inline(m[2])}</figcaption>` : ''}</figure>`); continue; } // hinh SVG viet san trong content
      if (m[1] === 'doi') { out.push(doiHTML(b, m[2])); continue; } // khung keo so sanh Sai / Dung
      if (m[1] === 'chay') { out.push(chayHTML(b, m[2])); continue; } // khung chay code tung dong
      if (m[1] === 'canh') { out.push(canhHTML(b, m[2])); continue; } // khung keo so sanh canh game truoc / sau
      if (CALLOUT[m[1]]) { out.push(`<div class="call ${m[1]}"><b class="call-t">${inline(m[2] || CALLOUT[m[1]])}</b>${md(b.join('\n'))}</div>`); continue; }
      out.push(`<details class="${esc(m[1])}"><summary>${inline(m[2])}</summary><div>${md(b.join('\n'))}</div></details>`); continue; }
    if ((m = l.match(/^(#{2,3})\s+(.*)/))) { const h = m[1].length; out.push(`<h${h}>${inline(m[2])}</h${h}>`); i++; continue; }
    if (/^\|/.test(l)) {
      const rows = []; while (i < L.length && /^\|/.test(L[i])) rows.push(L[i++]);
      const head = cells(rows[0]); const body = rows.slice(2).map(cells);
      out.push(`<div class="scroll"><table><thead><tr>${head.map(h => `<th>${inline(h)}</th>`).join('')}</tr></thead><tbody>${body.map(r => `<tr>${r.map(c => `<td>${inline(c)}</td>`).join('')}</tr>`).join('')}</tbody></table></div>`); continue;
    }
    if (/^\s*[-*] /.test(l) || /^\s*\d+\. /.test(l)) {
      const ol = /^\s*\d+\. /.test(l), so = parseInt(l); const items = [];
      while (i < L.length && (ol ? /^\s*\d+\. /.test(L[i]) : /^\s*[-*] /.test(L[i]))) items.push(L[i++].replace(/^\s*(?:[-*]|\d+\.)\s+/, ''));
      out.push(`<${ol ? 'ol' + (so > 1 ? ` start="${so}"` : '') : 'ul'}>${items.map(x => `<li>${inline(x)}</li>`).join('')}</${ol ? 'ol' : 'ul'}>`); continue; // danh sach bi ngat giua chung thi danh so tiep
    }
    if (!l.trim()) { i++; continue; }
    const p = []; while (i < L.length && L[i].trim() && !/^(```|:::|#{2,3}\s|\||\s*[-*] |\s*\d+\. )/.test(L[i])) p.push(L[i++]);
    out.push(`<p>${inline(p.join(' '))}</p>`);
  }
  return out.join('');
}
const expectHTML = s => esc(s).replace(/\[\[(.*?)\]\]/g, '<span class="ty" title="Bạn gõ">$1</span>');
const stars = d => '★'.repeat(d || 1) + '<span class="off">' + '★'.repeat(3 - (d || 1)) + '</span>';
const TYPE = { code: 'Viết code', fix: 'Tìm & sửa lỗi', read: 'Đọc code', quiz: 'Trắc nghiệm', task: 'Thực hành', project: 'Dự án' };

/* ---------- Tien ich giao dien ---------- */
let toastT;
function toast(msg) { const t = $('#toast'); t.textContent = msg; t.hidden = false; clearTimeout(toastT); toastT = setTimeout(() => t.hidden = true, 2600); }
function modal(title, html) { $('#modal-title').textContent = title; $('#modal-body').innerHTML = html; $('#modal').hidden = false; $('#modal-close').focus(); }
function closeModal() { $('#modal').hidden = true; }
async function copyText(text, label = 'Đã sao chép') {
  try { await navigator.clipboard.writeText(text); toast(label); return true; }
  catch (e) {
    const ta = document.createElement('textarea'); ta.value = text; document.body.appendChild(ta); ta.select();
    let ok = false; try { ok = document.execCommand('copy'); } catch (_) {}
    ta.remove();
    if (ok) { toast(label); return true; }
    modal('Sao chép thủ công', `<p class="muted">Trình duyệt không cho tự sao chép. Bấm vào ô dưới, Ctrl+A rồi Ctrl+C.</p><textarea class="in mono" style="min-height:240px" readonly>${esc(text)}</textarea>`);
    return false;
  }
}
function download(name, text, type = 'application/json') {
  try { const a = document.createElement('a'); a.href = URL.createObjectURL(new Blob([text], { type })); a.download = name; document.body.appendChild(a); a.click(); a.remove(); return true; }
  catch (e) { return false; }
}
const hashFor = id => 'ex-' + id.replace(/\./g, '-');
const idFromHash = h => h.replace(/^ex-/, '').replace(/-/g, '.');

/* ---------- Thanh tren ---------- */
function renderMeta() {
  const u = uState();
  if (u) { $('#m-ubuoi').textContent = `${u.passed}/${u.tot}`; $('#m-ugio').innerHTML = `Đã học <b>${uPhut(u.L.buoi.reduce((a, b) => a + uSec(uId(b.buoi)), 0))}</b>`; }
  $('#m-streak').textContent = streakInfo().cur;
  const xp = totalXP(); $('#m-xp').textContent = xp.toLocaleString('vi-VN'); $('#m-rank').textContent = rankOf(xp);
}

/* ---------- HOM NAY ---------- */
// Trang C# khong nhac toi khoa Unity (Andrew chot hai giao dien rieng): ly do va loi nhan trong ke hoach chi noi "co lop"
const boUnity = s => String(s || '').replace(/lớp Unity(?: buổi \d+)?/g, 'lớp').replace(/\b(bài) ([st]\d+[a-z])\b/gi, (m, chu, id) => LS[id] ? `${chu} "${LS[id].title}"` : m);
function planLabel(it) { const p = planLabel0(it); if (it.why) p.sub = `${boUnity(it.why)} · ${p.sub}`; return p; }
function planLabel0(it) {
  if (it.t === 'lesson') { const l = LS[it.id]; return { tag: 'Bài học', title: l.title, sub: `Level ${l.level} · đọc bài giảng và làm bài có hướng dẫn`, href: '#lesson-' + it.id }; }
  const e = EX[it.id];
  if (!e) return { tag: '—', title: it.id, sub: 'Bài không còn trong dữ liệu', href: '#today' };
  if (it.t === 'drill') return { tag: e.mix ? 'Tổng hợp' : 'Luyện', title: e.title, sub: `${e.custom ? 'Bài luyện riêng' : 'Bài luyện'} · ${TYPE[e.type]} · ${e.mix ? 'bài tổng hợp nhiều kiến thức' : `ôn bài "${LS[e.lesson].title}"`}`, href: '#' + hashFor(e.id) };
  return { tag: it.t === 'review' ? 'Ôn tập' : 'Về nhà', title: `${e.id} · ${e.title}`, sub: `${TYPE[e.type]} · Level ${e.level}${e.key ? ' · nhiệm vụ bắt buộc' : ''}${it.t === 'review' ? ' · làm lại từ trang trống' : ''}`, href: '#' + hashFor(e.id) };
}
function nextAction() {
  const day = ensureDay();
  const it = day.plan.find(x => !itemDone(x));
  if (it) return { ...planLabel(it), it };
  // khong bao gio 2 bai moi mot ngay; hom nhieu van de thi khong goi y bai moi
  const newOk = !day.moi && !(day.ghichu || []).length && !(S.log[today()] || []).some(x => x.startsWith('L:'));
  const extra = newOk && nextLessons()[0] ? { t: 'lesson', id: nextLessons()[0] } : pendingHW()[0] ? { t: 'ex', id: pendingHW()[0].id } : null;
  return extra ? { ...planLabel(extra), it: extra, bonus: true } : null;
}
/* Trang Hom nay chi co mot nut dam: viec nen lam truoc. Moi thu khac la hang trong danh sach (hang). */
const theTruoc = o => `<div class="truoc-o"><div class="truoc${o.xong ? ' xong' : ''}"><div class="truoc-t"><div class="lbl"><b>${o.lbl}</b>${o.phai ? `<span>${o.phai}</span>` : ''}</div><h2>${o.ten}</h2><p>${o.sub}</p>${o.href ? `<div class="row"><a class="btn${o.xong ? ' ghost' : ''}" href="${esc(o.href)}"${/^http/.test(o.href) ? ' target="_blank" rel="noopener"' : ''}>${o.nut}</a>${o.phu || ''}</div>` : ''}</div>${o.man || ''}</div></div>`;
/* Man hinh ben canh viec nen lam truoc: lay tu chinh bai do. Bai viet code: ket qua can in ra; doc code, trac nghiem: doan code cua cau hoi
   (khong hien ket qua vi do la dap an); bai hoc: doan code dau tien trong bai giang. Bai khong co gi de hien thi the chi con cot chu. */
const manHinh = (ten, phu, dong) => { const d = dong.length > 9 ? [...dong.slice(0, 8), '<span class="mo">...</span>'] : dong;
  return `<div class="con" aria-hidden="true"><div class="con-h">${ten}<span>${phu}</span></div><pre class="con-b">${d.map((x, i) => `<span style="--i:${i}">${x || ' '}${i === d.length - 1 ? '<i class="con-tro"></i>' : ''}</span>`).join('')}</pre></div>`; };
function manHinhViec(it) {
  const dong = (s, f) => s.replace(/\r/g, '').replace(/^\n+|\s+$/g, '').split('\n').map(f);
  if (it.t === 'lesson') { const m = (LS[it.id]?.md || '').match(/^```(?:csharp|cs)?\n([\s\S]*?)^```/m); return m ? manHinh('Code trong bài', '', dong(m[1], x => hl(x))) : ''; }
  const e = EX[it.id]; if (!e) return '';
  if (e.type === 'quiz' || e.type === 'read') return e.code ? manHinh('Code của câu hỏi', esc(e.id), dong(e.code, x => hl(x))) : '';
  return e.expect ? manHinh('Kết quả cần đạt', esc(e.id), dong(e.expect, expectHTML)) : '';
}
const manHinhXong = (k, n) => manHinh('Hôm nay', '', [n ? `Xong ${k}/${n} việc` : 'Không có việc bắt buộc', '', '<span class="mo">Process finished with exit code 0.</span>']);
// Tien do theo phan tram: 20 o ly, moi o 5%
const oLy = (pc, nhan) => `<div class="oly" role="img" aria-label="${nhan}"><b>${pc}%</b><i style="--p:${pc}%"></i></div>`;
const hang = (href, tag, ten, sub, chip, mau = '') => `<a class="item" href="${href}"><span class="tag">${tag}</span><span><span class="t">${ten}</span><br><span class="s">${sub}</span></span><span class="chip ${mau}">${chip}</span></a>`;
function viecTruoc(day, t) {
  const kt = KiemTra.dangDo(); // bai kiem tra dang chay dong ho thi luon la viec truoc nhat
  if (kt) return { lbl: 'Làm việc này trước', ten: `Làm nốt bài kiểm tra Level ${kt.n}`, sub: `Đồng hồ đang chạy, còn ${kt.gio}.`, href: `#test-${kt.n}`, nut: 'Làm tiếp' };
  if (t.running) return { lbl: 'Làm việc này trước', ten: `Làm nốt bài kiểm tra tháng ${esc(t.label)}`, sub: 'Bạn đang làm dở, đồng hồ vẫn chạy.', href: '#test', nut: 'Làm tiếp' };
  const na = nextAction(), n = day.plan.length, k = day.plan.filter(x => itemDone(x)).length;
  if (!na) return { xong: 1, lbl: 'Hôm nay', ten: 'Đã làm hết bài hiện có', sub: 'Hãy ôn lại các bài có trợ giúp ở trang Thống kê, hoặc nhắn Claude để thêm bài cho mục bạn thấy còn yếu.', href: '#stats', nut: 'Mở Thống kê', man: manHinhXong(k, n) };
  if (na.bonus) return { xong: 1, lbl: n ? `Đã xong ${k}/${n} việc hôm nay` : 'Hôm nay không có việc bắt buộc', ten: n ? 'Hôm nay vậy là đủ' : 'Học thêm nếu còn sức', sub: `Còn sức thì học thêm: ${esc(na.title)}.`, href: na.href, nut: 'Học thêm', man: manHinhXong(k, n) };
  const { it } = na, e = EX[it.id], moi = !Object.keys(S.ex).length && !Object.keys(S.lessons).length, ket = it.t === 'lesson' ? lessonStuck(it.id) : exStuck(it.id);
  const giay = it.t !== 'lesson' && e ? KeHoach.tbThoiGian(S, D)[e.type] : 0, dang = it.t === 'lesson' ? lessonSec(it.id) > 60 : S.ex[it.id]?.status === 'doing';
  return { it, lbl: moi ? 'Bắt đầu từ đây' : 'Làm việc này trước', phai: n > 1 ? `Việc ${k + 1} trong ${n} việc hôm nay` : '', ten: esc(na.title),
    sub: (na.sub.startsWith(na.tag) ? '' : esc(na.tag) + ' · ') + esc(na.sub) + (giay ? ` · khoảng ${Math.max(5, Math.round(giay / 300) * 5)} phút` : '') + (ket ? ' <span class="chip bad">Đang kẹt</span>' : ''), href: na.href, nut: moi ? 'Bắt đầu học' : dang ? 'Làm tiếp' : 'Bắt đầu', man: manHinhViec(it) };
}
function renderToday() {
  const day = ensureDay(); refreshMet();
  const d = new Date();
  $('#hello').textContent = `Chào ${S.settings.name?.trim() || 'bạn'}`;
  $('#h-today').textContent = d.toLocaleDateString('vi-VN', { weekday: 'long', day: 'numeric', month: 'numeric', year: 'numeric' }).replace(/^./, c => c.toUpperCase());
  const t = testStatus(), lopHom = KeHoach.buoiUnity(D.lichUnity, vnNow().d);
  const tr = viecTruoc(day, t); $('#lam-truoc').innerHTML = theTruoc(tr);
  $('#them').innerHTML = gtHang() + n10Hang() + (t.available && !t.running ? hang('#test', 'Kiểm tra', `Kiểm tra tháng ${esc(t.label)}`, esc(t.msg), t.attempt ? 'Xem kết quả' : 'Bắt đầu') : '') + KiemTra.nhac(!!lopHom) + (day.met && !lopHom ? GameChu.nhac() : '');
  const g = effGoal(day), done = doneToday();
  const fg = $('#ring-fg'); fg.style.strokeDashoffset = 314.16 * (1 - Math.min(1, done / g));
  $('#ring-num').innerHTML = `${done}<small>/ ${g} bài</small>`;
  $('#goal-title').textContent = day.met ? 'Đã đạt mục tiêu hôm nay' : `Hôm nay cần ${g} bài`;
  if (lopHom) $('#goal-sub').textContent = `Tối nay có lớp lúc ${D.lichUnity.gio_bat_dau} nên kế hoạch nhẹ: tối đa ${KeHoach.TOI_DA_NGAY_LOP} việc ôn tập, không học bài mới. Nhắc học lúc ${S.settings.reminder}.`;
  else $('#goal-sub').textContent = `${day.src === 'claude' ? 'Claude soạn lúc 23:30 tối qua' : day.src === 'auto' ? 'Tự soạn' : 'Kế hoạch cũ'} theo thống kê: tối đa 1 bài mới, phần lớn luyện chỗ còn vướng, 1 bài tổng hợp. Nhắc học lúc ${S.settings.reminder}.`;
  tickCountdown();
  // tuan
  const wk = []; const base0 = new Date(); const dow = (base0.getDay() + 6) % 7;
  const DN = ['T2', 'T3', 'T4', 'T5', 'T6', 'T7', 'CN'], wkDays = [];
  for (let i = 0; i < 7; i++) { const x = addDays(today(), i - dow); wkDays.push(x); const met = S.days[x]?.met, ng = !met && n10Ngay(x)?.xong; wk.push(`<span class="${met || ng ? 'on' : ''} ${x === today() ? 'today' : ''}" title="${x}${met ? ' · đạt mục tiêu' : ng ? ' · học 10 phút' : ''}">${DN[i]}<b>${Number(x.slice(8))}</b></span>`); }
  $('#week').innerHTML = wk.join('');
  $('#cal-title').textContent = `Tháng ${d.getMonth() + 1}, ${d.getFullYear()}`;
  const si = streakInfo();
  $('#cal-streak').innerHTML = `Chuỗi <b style="color:var(--ink)">${si.cur} ngày</b> liên tiếp · ô xanh là ngày đạt mục tiêu hoặc học xong 10 phút`;
  // tong quan
  const exs = Object.values(S.ex), lvs = D.levels.filter(L => !L.upcoming);
  const kp = [[exs.filter(x => x.status === 'doing').length, 'Bài đang làm dở'], [exs.filter(x => x.status === 'done').length + Object.keys(S.lessons).length, 'Bài học và bài tập đã xong'], [`${lvs.filter(L => levelComplete(L.n)).length}/${lvs.length}`, 'Level hoàn thành'], [reviewsDue(today()).length, 'Bài ôn tập đến hạn']];
  $('#ov-kpis').innerHTML = kp.map(([b, t]) => `<div class="kpi"><b>${b}</b><span>${t}</span></div>`).join('');
  // bieu do tuan
  const cnt = wkDays.map(x => (S.log[x] || []).filter(y => !y.startsWith('g:')).length), mx = Math.max(4, ...cnt);
  const metN = wkDays.filter(x => S.days[x]?.met).length, tot = cnt.reduce((a, b) => a + b, 0);
  $('#wk-chart').innerHTML = `<div class="bars" style="--n:${mx}" role="img" aria-label="Số việc đã làm mỗi ngày trong tuần: ${cnt.map((c, i) => DN[i] + ' ' + c).join(', ')}">${cnt.map((c, i) => `<div class="${wkDays[i] === today() ? 'now' : ''}" title="${wkDays[i]}: ${c} việc"><span class="tr"><i style="height:${Math.round(c / mx * 100)}%"></i></span><span>${DN[i]}</span></div>`).join('')}</div>
    <div class="wkst"><div><span>Việc trong tuần</span><b>${tot}</b></div><div><span>Ngày đạt mục tiêu</span><b>${metN}/7</b></div><div><span>Chuỗi hiện tại</span><b>${si.cur} ngày</b></div></div>`;
  const cl = currentLevel(), L = LV[cl];
  const pc = Math.round(levelPct(cl) * 100);
  $('#lv-title').textContent = `Tiến độ Level ${cl}`;
  $('#lv-sub').textContent = L.name;
  $('#lv-gauge').innerHTML = oLy(pc, `Level ${cl} hoàn thành ${pc}%`);
  $('#lv-text').textContent = pc >= 100 ? 'Đã hoàn thành level này' : 'Làm tiếp bài học và bài về nhà để lên level';
  $('#lv-bar').style.width = pc + '%';
  // danh sach cap do: level hien tai va 2 level ke tiep
  $('#lv-list').innerHTML = lvs.filter(x => x.n >= cl).slice(0, 3).map(x => { const open = levelUnlocked(x.n), p = Math.round(levelPct(x.n) * 100);
    return `<a class="lvi ${x.n === cl ? 'cur' : levelComplete(x.n) ? 'full' : ''}" href="#learn" data-level="${x.n}"><span class="n">${pad(x.n)}</span><span><span class="t">${esc(x.name)}</span><span class="s">${open ? p + '% hoàn thành' : 'Chưa mở'}</span></span></a>`; }).join('');
  // loi nhan soan luc 23:30 toi truoc nen noi ro la cua toi qua; chuyen toi co lop da ghi o the muc tieu
  const nhan = [day.note, ...(day.ghichu || []).filter(x => !lopHom || !/có lớp/.test(x))].filter(Boolean);
  $('#plan-note').hidden = !nhan.length;
  $('#plan-note').innerHTML = (day.note ? '<b class="phe-t">Claude nhận xét tối qua</b>' : '') + nhan.map(x => `<p class="loi-nhan">${inline(boUnity(x))}</p>`).join('');
  const dw = (new Date().getDay() + 6) % 7; $('#week-report-link') && ($('#week-report-link').hidden = !(dw === 6 || dw === 0));
  const sau = day.plan.filter(it => it !== tr.it); // viec dau tien da nam o the lon
  $('#plan-ten').textContent = !sau.length || sau.some(it => !itemDone(it)) ? 'Việc còn lại hôm nay' : 'Đã làm hôm nay';
  $('#plan').innerHTML = sau.length ? sau.map(it => { const p = planLabel(it), dn = itemDone(it), sk = !dn && (it.t === 'lesson' ? lessonStuck(it.id) : exStuck(it.id)); return `<a class="item ${dn ? 'done' : ''}" href="${p.href}"><span class="tag">${esc(p.tag)}</span><span><span class="t">${esc(p.title)}</span><br><span class="s">${esc(p.sub)}</span></span><span class="chip ${dn ? 'ok' : sk ? 'bad' : ''}">${dn ? 'Xong' : sk ? 'Đang kẹt' : 'Chưa làm'}</span></a>`; }).join('')
    : `<p class="muted" style="margin:0">${tr.it ? 'Xong việc ở trên là đủ cho hôm nay.' : 'Hôm nay không có việc nào trong kế hoạch.'}</p>`;
  drillSection();
}
function tickCountdown() {
  const el = $('#countdown'); if (!el || !D) return;
  const day = S.days[today()]; if (!day) return;
  const now = new Date(), end = new Date(now); end.setHours(24, 0, 0, 0);
  const ms = end - now, h = Math.floor(ms / 36e5), m = Math.floor(ms % 36e5 / 6e4);
  const left = Math.max(0, effGoal(day) - doneToday());
  el.textContent = day.met ? 'Hoàn thành. Hẹn gặp lại ngày mai.' : `Còn ${h} giờ ${pad(m)} phút để làm nốt ${left} bài`;
  el.classList.toggle('late', !day.met && h < 2);
}

/* ---------- CHE DO 10 PHUT (#nhanh) ----------
   Cau ngan tra loi bang mot cham, dung duoc tren dien thoai. Chon cau: nhanh.js; kho cau: data/nhanh.json.
   Dang lam thi chi luu tren may (persist), het luot hoac roi trang moi gui len kho chung mot lan. */
let N10 = null; // luot dang lam: { d, ds: [cau], i, sec, dung, sai: [cau], tl: cau tra loi cua cau hien tai }
const N10_KEY = 'luyen-csharp:nhanh';
const n10Keep = () => { try { N10 ? localStorage.setItem(N10_KEY, JSON.stringify(N10)) : localStorage.removeItem(N10_KEY); } catch (e) { /* bo nho bi chan */ } };
const n10Do = () => { try { const x = JSON.parse(localStorage.getItem(N10_KEY)); return x?.d === today() && x.ds?.length ? x : null; } catch (e) { return null; } }; // luot do dang cua hom nay
const n10Ngay = d => S.lt.nhanh?.ngay?.[d];
const NGUON = { lai: 'Câu từng sai', loi: 'Từ lỗi bạn đã mắc', on: 'Bài đến hạn ôn', hoc: 'Kiến thức đã học' };
const n10Luot = () => Nhanh.chonLuot(S, D, D.nhanh, EX, today(), Math.random);
function n10Hang() { // hang moi vao luot 10 phut tren trang Hom nay
  const n = n10Ngay(today()), dd = n10Do();
  return !D.nhanh ? '' : hang('#nhanh', '10 phút', n?.xong ? 'Đã học 10 phút hôm nay' : 'Ngày bận? Học 10 phút', n?.xong ? `Đúng ${n.dung}/${n.n} câu, còn sức thì làm thêm một lượt` : 'Câu ngắn, chạm để trả lời, không cần mở Rider', dd ? 'Làm tiếp' : n?.xong ? 'Làm thêm' : 'Bắt đầu', n?.xong ? 'ok' : '');
}
function renderNhanh() {
  const v = $('#v-nhanh');
  document.documentElement.classList.toggle('n10-on', !!N10);
  if (N10) return n10Cau();
  if (!D.nhanh) { v.innerHTML = '<div class="notice warn">Không tải được kho câu hỏi. Hãy tải lại trang.</div>'; return; }
  const dd = n10Do(), xem = n10Luot(), dem = {}, o = S.lt.nhanh || {}, q = Object.values(o.q || {});
  for (const x of xem) dem[x.nguon] = (dem[x.nguon] || 0) + 1;
  if (!xem.length) { v.innerHTML = '<div class="pagehead"><div><h1>Học 10 phút</h1></div></div><div class="notice">Học xong bài đầu tiên ở tab <a href="#learn">Học</a> thì phần này mới có câu hỏi.</div>'; return; }
  const days = Array.from({ length: 7 }, (_, i) => addDays(today(), i - 6)), tuan = days.map(n10Ngay).filter(Boolean);
  const tong = tuan.reduce((a, x) => a + x.n, 0), dung = tuan.reduce((a, x) => a + x.dung, 0);
  v.innerHTML = `<div class="n10"><div class="pagehead"><div><h1>Học 10 phút</h1><p class="muted">Dành cho ngày bận. Chạm để trả lời, không cần mở Rider.</p></div></div>
    <div class="card n10-bd"><b class="t">${dd ? `Lượt đang làm dở: câu ${dd.i + 1}/${dd.ds.length}` : `Lượt này có ${xem.length} câu`}</b>
      ${dd ? '' : `<ul>${Object.keys(NGUON).filter(k => dem[k]).map(k => `<li><b>${dem[k]}</b> ${NGUON[k].toLowerCase()}</li>`).join('')}</ul>`}
      <button class="btn n10-to" data-nb="${dd ? 'tiep' : 'moi'}">${dd ? 'Làm tiếp' : 'Bắt đầu'}</button>${dd ? '<button class="btn ghost n10-to" data-nb="moi">Bỏ lượt dở, làm lượt mới</button>' : ''}
      <p class="muted">Xong một lượt là giữ được chuỗi ngày học. Bài ôn dạng viết code vẫn cần làm lại trong Rider.</p></div>
    <div class="kpis" style="margin-top:16px">${[[tuan.filter(x => x.xong).length, 'Ngày học 10 phút trong 7 ngày qua'], [tong ? Math.round(dung / tong * 100) + '%' : '—', 'Trả lời đúng trong 7 ngày qua'], [q.length, 'Câu đã gặp'], [q.filter(x => x.w && !x.s).length, 'Câu sai cần gặp lại']].map(([b, t]) => `<div class="kpi"><b>${b}</b><span>${t}</span></div>`).join('')}</div></div>`;
}
const n10Con = () => Math.max(0, Nhanh.PHUT * 60 - N10.sec);
const n10Chu = s => /[`]/.test(s) ? inline(s) : esc(s);
function n10Cau() {
  const q = N10.ds[N10.i], t = N10.tl, xong = t != null, dung = xong && t === (q.k === 'loi' ? q.dong : q.dung);
  const cls = i => !xong ? '' : i === (q.k === 'loi' ? q.dong : q.dung) ? ' dung' : i === t ? ' sai' : ' mo';
  let code = '';
  if (q.k === 'loi') code = `<div class="n10-dong" role="group" aria-label="Các dòng code">${q.code.split('\n').map((s, i) => `<button type="button" class="${cls(i)}" data-nd="${i}"${xong ? ' disabled' : ''}><span class="ln">${i + 1}</span><code>${hl(s) || '&nbsp;'}</code></button>`).join('')}</div>`;
  else if (q.code) code = `<pre class="n10-code"><code>${hl(q.code).replace('___', () => `<mark>${xong ? esc(q.chon[q.dung]) : '&nbsp;?&nbsp;'}</mark>`)}</code></pre>`;
  if (q.so) code = `<div class="n10-so"><span>Cần ra</span><pre>${esc(q.so[0])}</pre><span>Bạn ra</span><pre>${esc(q.so[1])}</pre></div>`;
  const chon = q.chon ? `<div class="n10-chon${q.k === 'doan' || q.k === 'dien' ? ' ma' : ''}">${q.tt.map(i => `<button type="button" class="${cls(i)}" data-nc="${i}"${xong ? ' disabled' : ''}>${q.k === 'doan' || q.k === 'dien' ? esc(q.chon[i]) : n10Chu(q.chon[i])}</button>`).join('')}</div>` : '';
  const cuoi = N10.i + 1 >= N10.ds.length || !n10Con();
  $('#v-nhanh').innerHTML = `<div class="n10 n10-lam"><div class="n10-top"><button class="iconbtn" data-nb="nghi" aria-label="Dừng lượt này">✕</button><div class="bar" role="img" aria-label="Câu ${N10.i + 1} trên ${N10.ds.length}"><i style="width:${Math.round((N10.i + xong) / N10.ds.length * 100)}%"></i></div><b id="n10-gio" title="Thời gian còn lại">${fmtT(n10Con())}</b></div>
    <p class="n10-ng"><span class="chip${q.nguon === 'hoc' ? '' : ' warn'}">${q.lap ? 'Làm lại câu vừa sai' : NGUON[q.nguon]}</span> <span class="muted">${esc(q.ten || LS[q.bai]?.title || '')}</span></p>
    <h2 class="n10-hoi">${inline(q.hoi)}</h2>${code}${chon}
    ${xong ? `<div class="n10-kq ${dung ? 'ok' : 'bad'}" role="status"><b>${dung ? 'Đúng rồi' : 'Chưa đúng'}</b><p>${inline(q.vi)}</p>${q.sua ? `<p>Dòng đúng:</p><pre class="n10-code"><code>${hl(q.sua)}</code></pre>` : ''}${dung ? '' : `<p class="muted">${q.lap ? 'Câu này sẽ quay lại ngày mai.' : 'Bạn sẽ gặp lại câu này ở cuối lượt nếu còn giờ, và ngày mai.'}</p>`}</div>
    <div class="n10-duoi"><button class="btn n10-to" data-nb="sau">${cuoi ? 'Xem kết quả' : 'Câu tiếp theo'}</button></div>` : ''}</div>`;
  if (xong) { $('.n10-kq').scrollIntoView({ block: 'nearest' }); $('[data-nb=sau]').focus({ preventScroll: true }); }
}
function n10TraLoi(i) {
  if (!N10 || N10.tl != null) return;
  const q = N10.ds[N10.i], dung = i === (q.k === 'loi' ? q.dong : q.dung), d = today();
  N10.tl = i;
  if (!q.lap) {
    const o = ltS('nhanh'), n = ((o.ngay ||= {})[d] ||= { n: 0, dung: 0 });
    n.n++; if (dung) { n.dung++; N10.dung++; } else { N10.sai.push(q); N10.ds.push({ ...q, lap: true }); }
    Nhanh.ghi(o, q.id, dung, d);
    const e = q.goc && EX[q.goc]; if (e && inReview(e)) { ghiLuotOn(e, dung); refreshMet(); } // cau trac nghiem den han on: tinh luon la mot luot on
  }
  syncTrack(); persist(); n10Keep(); n10Cau();
}
function n10Sau() {
  if (N10.i + 1 < N10.ds.length && n10Con()) { N10.i++; N10.tl = null; n10Keep(); n10Cau(); window.scrollTo(0, 0); return; }
  const k = N10, o = ltS('nhanh'), n = ((o.ngay ||= {})[today()] ||= { n: 0, dung: 0 });
  n.xong = (n.xong || 0) + 1; N10 = null; n10Keep(); save(true); renderMeta();
  document.documentElement.classList.remove('n10-on');
  const tl = k.dung + k.sai.length;
  $('#v-nhanh').innerHTML = `<div class="n10"><div class="pagehead"><div><h1>Xong lượt 10 phút</h1><p class="muted">${Math.max(1, Math.round(k.sec / 60))} phút, chuỗi ngày học: ${streakInfo().cur} ngày</p></div></div>
    <div class="card n10-bd"><b class="so">${k.dung}/${tl}</b><span class="muted">câu đúng ngay lần đầu</span></div>
    ${k.sai.length ? `<div class="sec"><h2>Xem lại câu sai</h2>${k.sai.map(q => `<div class="erritem"><b>${inline(q.hoi)}</b>${q.code ? `<pre class="n10-code"><code>${hl(q.code)}</code></pre>` : ''}<p style="margin:6px 0">${q.chon ? `Đáp án: ${q.k === 'doan' || q.k === 'dien' ? `<code class="n10-da">${esc(q.chon[q.dung])}</code>` : n10Chu(q.chon[q.dung])}` : `Dòng ${q.dong + 1} sửa thành <code>${esc(q.sua)}</code>`}</p><p style="margin:6px 0">${inline(q.vi)}</p>${LS[q.bai] ? `<a href="#lesson-${q.bai}">Mở bài giảng "${esc(LS[q.bai].title)}"</a>` : ''}</div>`).join('')}</div>` : ''}
    <div class="row" style="margin-top:18px"><a class="btn" href="#today">Về Hôm nay</a><button class="btn ghost" data-nb="moi">Làm thêm một lượt</button></div></div>`;
  window.scrollTo(0, 0);
}
function n10Nut(k) {
  if (k === 'sau') return n10Sau();
  if (k === 'nghi') { stopTimer(); return renderNhanh(); }
  N10 = k === 'tiep' ? n10Do() : null;
  if (!N10) { const ds = n10Luot(); if (!ds.length) return renderNhanh(); N10 = { d: today(), ds, i: 0, sec: 0, dung: 0, sai: [], tl: null }; }
  n10Keep(); renderNhanh(); window.scrollTo(0, 0);
}

/* ---------- HOC ---------- */
function renderLearn() {
  const sel = S.learnLevel ?? currentLevel();
  const lvs = D.levels.filter(L => !L.upcoming), allL = lvs.flatMap(L => L.lessons), hwAll = D.exercises.filter(e => isHW(e) && !e.extra);
  $('#learn-kpis').innerHTML = [[`${lvs.filter(L => levelComplete(L.n)).length}/${lvs.length}`, 'Level hoàn thành'], [`Level ${currentLevel()}`, LV[currentLevel()].name], [`${allL.filter(lessonDone).length}/${allL.length}`, 'Bài học đã xong'], [`${hwAll.filter(e => exDone(e.id)).length}/${hwAll.length}`, 'Bài về nhà đã làm']].map(([b, t]) => `<div class="kpi"><b>${b}</b><span>${esc(t)}</span></div>`).join('');
  $('#ladder').innerHTML = D.levels.map(L => {
    const pc = L.upcoming ? 'Sắp có' : levelUnlocked(L.n) ? `${Math.round(levelPct(L.n) * 100)}% hoàn thành` : 'Chưa mở';
    return `<button class="rung ${!L.upcoming && levelUnlocked(L.n) ? '' : 'lock'} ${levelComplete(L.n) ? 'full' : ''}" aria-pressed="${L.n === sel}" data-level="${L.n}"><span class="n">${L.n}</span><span><span class="nm">${esc(L.name)}</span><br><span class="pc">${pc}</span>${!L.upcoming && levelUnlocked(L.n) ? `<span class="bar" style="display:block"><i style="width:${Math.round(levelPct(L.n) * 100)}%"></i></span>` : ''}</span></button>`;
  }).join('');
  const L = LV[sel];
  if (L.upcoming) { $('#level-detail').innerHTML = `<div class="lvhead"><div><span class="muted">Level ${L.n}</span><h2>${esc(L.name)}</h2><p class="muted">${esc(L.goal)}</p></div></div><div class="notice">Level này đang được soạn và sẽ xuất hiện ở bản cập nhật sau.</div>`; return; }
  const open = levelUnlocked(L.n), k = keyOf(L.n);
  let lock = '';
  if (!open) {
    const ts = L.n > 1 ? KeHoach.tiLeSai(S, D, L.n - 1) : null;
    const why = L.n === 1 ? 'Học xong 5 bài của "Bắt đầu ở đây" để mở.' : `Tự làm (không dùng trợ giúp) nhiệm vụ bắt buộc của Level ${L.n - 1}${keyOf(L.n - 1) ? ` — bài ${keyOf(L.n - 1).id} "${keyOf(L.n - 1).title}"` : ''}, và tỉ lệ bài còn vấn đề ở Level ${L.n - 1} dưới ${Math.round(KeHoach.NGUONG_SAI_LEVEL * 100)}% (hiện ${ts.n ? `${ts.bad}/${ts.n} bài = ${Math.round(ts.rate * 100)}%` : 'chưa có bài'}${ts.n < KeHoach.IT_NHAT_DE_XET ? `, chỉ xét khi đã xong từ ${KeHoach.IT_NHAT_DE_XET} bài` : ''}) hoặc đạt bài kiểm tra Level ${L.n - 1}. Bài "có vấn đề" là bài phải dùng trợ giúp, mở lời giải hoặc so sai từ 2 lần; ôn lại đạt thì không tính nữa.`;
    lock = `<div class="notice"><b>Chưa mở.</b> ${esc(why)}<div class="row" style="margin-top:10px"><button class="btn small ghost" data-unlock="${L.n}">Tôi đã biết phần này — mở sớm</button></div><div id="unlock-confirm"></div></div>`;
  }
  const rows = L.lessons.map((lid, i) => {
    const l = LS[lid], g = exOf(lid, 'guided'), h = exOf(lid, 'homework').filter(e => !e.extra), hx = exOf(lid, 'homework').filter(e => e.extra);
    const st = lessonDone(lid) ? ['Đã học', 'ok'] : lessonStuck(lid) || g.some(e => exStuck(e.id)) ? ['Đang kẹt', 'bad'] : g.some(e => exDone(e.id)) ? ['Đang học', 'warn'] : ['Chưa học', ''];
    const hd = h.filter(e => exDone(e.id)).length;
    return `<a class="item ${lessonDone(lid) ? '' : ''}" href="#lesson-${lid}"><span class="tag">Bài ${i + 1}</span><span><span class="t">${esc(l.title)}</span><br><span class="s">${g.length} bài có hướng dẫn${h.length ? ` · về nhà ${hd}/${h.length}` : ''}${hx.length ? ` · ${hx.length} bài luyện thêm` : ''}${l.video ? ' · có video' : ''}</span></span><span class="chip ${st[1]}">${st[0]}</span></a>`;
  }).join('');
  const keyLine = k ? `<div class="card" style="margin-top:16px"><span class="chip key">Nhiệm vụ bắt buộc</span> <b>${esc(k.id)} · ${esc(k.title)}</b><p class="muted" style="margin:6px 0 0">Tự làm bài này (không mở trợ giúp) để mở Level ${L.n + 1}. ${exDone(k.id) ? (S.ex[k.id].mode === 'independent' ? 'Đã đạt.' : 'Bạn đã làm nhưng có dùng trợ giúp — làm lại khi đến lượt ôn để đạt.') : ''}</p></div>` : '';
  $('#level-detail').innerHTML = `<div class="lvhead"><div><span class="muted">Level ${L.n}</span><h2>${esc(L.name)}</h2><p class="muted" style="margin:6px 0 0">${esc(L.goal)}</p></div><div style="min-width:180px"><div class="bar"><i style="width:${Math.round(levelPct(L.n) * 100)}%"></i></div><span class="muted" style="font-size:13px">${Math.round(levelPct(L.n) * 100)}% hoàn thành</span></div></div>${lock}<div class="list">${rows}</div>${keyLine}${GameChu.the(L.n)}${KiemTra.the(L.n)}${linksHTML(L)}`;
}

function linksHTML(L) {
  if (!L.links?.length) return '';
  return `<div class="sec"><h2 style="font-size:19px">Luyện thêm bên ngoài</h2><p class="muted" style="margin:0 0 10px;font-size:14px">Các trang luyện tập miễn phí, đúng chủ đề level này. Mở trong tab mới.</p><div class="list">${L.links.map(k => `<a class="item" href="${esc(k.url)}" target="_blank" rel="noopener"><span class="tag">Link</span><span><span class="t">${esc(k.title)}</span><br><span class="s">${esc(k.note)}</span></span><span class="chip">Mở ↗</span></a>`).join('')}</div></div>`;
}

/* ---------- BAI HOC ---------- */
// Video bài giảng: link YouTube (watch, youtu.be, shorts, embed) hoặc file .mp4/.webm
function videoHTML(url) {
  if (!url) return `<div class="novid"><b>Bài này chưa có video</b><span>Đọc bài giảng dạng chữ bên dưới. Video sẽ được thêm sau.</span></div>`;
  const m = url.match(/(?:youtu\.be\/|youtube(?:-nocookie)?\.com\/(?:watch\?(?:.*&)?v=|embed\/|shorts\/|live\/))([\w-]{11})/);
  if (m) return `<div class="vid"><iframe src="https://www.youtube-nocookie.com/embed/${m[1]}?rel=0" title="Video bài giảng" loading="lazy" allow="accelerometer; encrypted-media; gyroscope; picture-in-picture; fullscreen" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe></div>`;
  if (/\.(mp4|webm)(\?.*)?$/i.test(url)) return `<div class="vid"><video src="${esc(url)}" controls preload="metadata"></video></div>`;
  return `<p><a href="${esc(url)}" target="_blank" rel="noopener">Xem video bài giảng</a></p>`;
}
function renderLesson(lid) {
  const l = LS[lid]; const v = $('#v-lesson');
  if (!l) { v.innerHTML = '<p>Không tìm thấy bài học.</p>'; return; }
  const open = levelUnlocked(l.level), g = exOf(lid, 'guided'), h = exOf(lid, 'homework');
  const L = LV[l.level], idx = L.lessons.indexOf(lid), nextL = L.lessons[idx + 1];
  const ready = lessonReady(lid);
  let foot;
  if (!open) foot = `<div class="notice">Level ${l.level} chưa mở. Bạn vẫn đọc được bài giảng, nhưng chưa làm bài được.</div>`;
  else if (lessonDone(lid)) foot = `<div class="donebox"><b>Đã học xong bài này.</b> ${h.length ? `Bài về nhà đã mở: ${h.length} bài.` : ''}<div class="row" style="margin-top:10px">${h.length ? '<a class="btn" href="#homework">Làm bài về nhà</a>' : ''}${nextL ? `<a class="btn" href="#lesson-${nextL}">Bài học tiếp theo</a>` : ''}</div></div>`;
  else if (ready) foot = `<button class="btn accent" data-finish-lesson="${lid}">Tôi đã học xong bài này</button>`;
  else foot = `<p class="muted">Làm xong ${g.length} bài có hướng dẫn ở trên để hoàn thành bài học.</p>`;
  const prevL = L.lessons[idx - 1], gDone = g.filter(e => exDone(e.id)).length;
  const status = lessonDone(lid) ? ['Đã học xong', 'ok'] : lessonStuck(lid) ? ['Đang kẹt', 'bad'] : ['Đang học', 'warn'];
  const side = `<aside class="lside" aria-label="Điều hướng bài học">
    <div class="lcard"><div class="lrow"><span class="chip ${status[1]}">${status[0]}</span><span class="timer ls-timer" title="Thời gian học thật trên trang bài này">${fmtT(lessonSec(lid))}</span></div>
    ${g.length ? `<div class="lmini"><span>Bài có hướng dẫn</span><b>${gDone}/${g.length}</b></div><div class="bar"><i style="width:${Math.round(gDone / g.length * 100)}%"></i></div>` : ''}</div>
    <div class="lcard" id="ls-tocbox"><h3>Trong bài này</h3><nav class="toc" id="ls-toc"></nav></div>
    <div class="lcard"><h3>Level ${l.level} · ${esc(L.name)}</h3><ol class="lvl">${L.lessons.map(x => `<li${x === lid ? ' class="cur" aria-current="page"' : ''}><a href="#lesson-${x}"><span class="dot${lessonDone(x) ? ' ok' : ''}" aria-hidden="true">${lessonDone(x) ? '✓' : ''}</span>${esc(LS[x]?.title || x)}</a></li>`).join('')}</ol>
    <div class="lnav">${prevL ? `<a class="btn small ghost" href="#lesson-${prevL}">← Bài trước</a>` : '<span></span>'}${nextL ? `<a class="btn small ghost" href="#lesson-${nextL}">Bài sau →</a>` : ''}</div></div>
  </aside>`;
  v.innerHTML = `<div class="lgrid"><div class="reader"><a class="crumb" href="#learn">← Level ${l.level} · ${esc(L.name)}</a><h1 style="font-size:clamp(28px,3.4vw,40px);margin:4px 0 6px">${esc(l.title)}</h1><div class="row" style="gap:8px;margin:0 0 10px">${lessonStuck(lid) ? `<span class="chip bad" title="${esc(stuckWhy(S.lt[lid], lessonSec(lid), STUCK_LESSON))}">Đang kẹt</span>` : ''}<span class="timer ls-timer" id="ls-timer" title="Thời gian học thật trên trang bài này (tự dừng khi chuyển tab hoặc không thao tác)">${fmtT(lessonSec(lid))}</span></div>
  ${videoHTML(l.video)}<div class="md">${md(l.md)}</div>
  ${g.length ? `<div class="gex"><h2 style="font-size:21px;margin-bottom:4px">Bài tập có hướng dẫn</h2><p class="muted" style="margin:0 0 12px">Ở phần này bạn được mở gợi ý, bài giảng và lời giải thoải mái, không bị trừ điểm.</p><div class="list">${g.map(e => exRow(e, open)).join('')}</div></div>` : ''}
  ${gtHTML(lid)}${lessonErrBox(lid)}<div style="margin-top:24px">${foot}</div></div>${side}</div>`;
  buildToc(v);
  gtDaXem(lid);
}
/* ---------- Giai thich lai bai bang loi minh ----------
   S.lt['gt' + ma bai]: nhap (ban dang go), t (ban da gui), at (ms luc gui, cung la ma cua ban do), d (ngay gui), xem (at cua nhan xet da doc).
   De rieng khoi S.lt[ma bai] vi muc do bi dong ho tinh gio ghi lien tuc: hai may cung mo mot bai thi ban viet co the bi ghi de.
   Nhan xet cua Claude nam trong data/nhan-xet.json (lich 23:30 ghi, tools/giai_thich.mjs), khop voi ban da gui qua at. */
let NX = {};
const GT_IT = 20, GT_MAX = 1200;
const GT_KET = { dung: ['Hiểu đúng', 'ok'], gan: ['Gần đúng, còn thiếu ý', 'warn'], sai: ['Có chỗ hiểu chưa đúng', 'bad'] };
const gtO = lid => S.lt['gt' + lid] || {};
const gtNx = lid => { const o = gtO(lid); return o.at ? (NX[lid] || []).find(x => x.at === o.at) : null; };
const gtMoi = () => D.lessons.map(l => l.id).filter(lid => gtNx(lid) && gtO(lid).xem !== gtO(lid).at); // co nhan xet chua doc
const gtGuiDuoc = lid => { const o = gtO(lid), t = (o.nhap ?? '').trim(); return t.length >= GT_IT && t !== o.t; };
function gtNxHTML(x, cu) {
  const [ten, mau] = GT_KET[x.ket] || GT_KET.gan;
  return `<div class="gt-nx"><div class="row" style="gap:8px"><b>${cu ? 'Nhận xét cho bản trước' : 'Claude nhận xét'}</b><span class="chip ${mau}">${ten}</span></div><div class="md">${md(x.md)}${x.hoi ? `<p><b>Thử nghĩ thêm:</b> ${inline(x.hoi)}</p>` : ''}</div></div>`;
}
function gtHTML(lid) {
  if (!lessonDone(lid)) return '';
  const o = gtO(lid), nx = gtNx(lid), cu = nx ? null : (NX[lid] || []).at(-1);
  const luc = o.at ? new Date(o.at).toLocaleString('vi-VN', { hour: '2-digit', minute: '2-digit', day: '2-digit', month: '2-digit' }) : '';
  return `<section class="gex" id="gt-box"><h2 style="font-size:21px;margin-bottom:4px">Giải thích lại bằng lời của bạn</h2>
  <p class="muted" style="margin:0 0 12px" id="gt-hd">Viết 2–3 câu như đang kể cho một người bạn chưa học C#: bài này dùng để làm gì, dùng khi nào, chỗ nào dễ nhầm. Không cần mở lại bài giảng.</p>
  <label class="f" for="gt-t" style="margin-top:0">Bạn hiểu bài này thế nào?</label>
  <textarea class="in" id="gt-t" data-gt="${lid}" maxlength="${GT_MAX}" aria-describedby="gt-hd" style="min-height:120px">${esc(o.nhap ?? o.t ?? '')}</textarea>
  <div class="row" style="margin-top:10px"><button type="button" class="btn small" data-gt-gui="${lid}" ${gtGuiDuoc(lid) ? '' : 'disabled'}>${o.at ? 'Gửi bản mới' : 'Gửi cho Claude đọc'}</button><span class="muted" style="font-size:13.5px" role="status">${o.at && !nx ? `Đã gửi lúc ${luc}. Claude đọc lúc 23:30, nhận xét sẽ hiện ở đây.` : nx ? 'Muốn viết lại cho rõ hơn thì sửa rồi gửi bản mới.' : 'Claude đọc lúc 23:30 mỗi tối. Không tính điểm.'}</span></div>
  ${nx ? gtNxHTML(nx) : cu ? gtNxHTML(cu, true) : ''}</section>`;
}
function gtDaXem(lid) { const o = S.lt['gt' + lid]; if (o && gtNx(lid) && o.xem !== o.at) { o.xem = o.at; save(); } }
function gtGui(lid) {
  if (!gtGuiDuoc(lid)) return;
  const o = ltS('gt' + lid); o.t = o.nhap.trim(); o.at = Date.now(); o.d = today(); delete o.nhap;
  save(true); $('#gt-box').outerHTML = gtHTML(lid); toast('Đã gửi, Claude sẽ đọc lúc 23:30');
}
function gtHang() { // trang Hom nay: nhan xet moi, va bai vua hoc xong chua giai thich lai
  const moi = gtMoi(), nhac = D.lessons.filter(l => l.level > 0 && S.lessons[l.id] >= addDays(today(), -3) && !gtO(l.id).at).slice(-1);
  return moi.map(lid => { const [ten, mau] = GT_KET[gtNx(lid).ket] || GT_KET.gan; return hang(`#lesson-${lid}-gt`, 'Nhận xét', esc(LS[lid].title), 'Claude đã đọc phần bạn giải thích lại', ten, mau); }).join('')
    + nhac.map(l => hang(`#lesson-${l.id}-gt`, 'Viết lại', esc(l.title), 'Giải thích lại bài vừa học bằng 2–3 câu · không bắt buộc', 'Chưa viết')).join('');
}
// Muc luc cot phai: lay cac heading h2 cua bai, bam de cuon toi, to dam muc dang doc
let tocObs = null;
function buildToc(v, sel = '.reader .md h2, .reader .gex > h2') {
  const toc = v.querySelector('#ls-toc'); if (!toc) return;
  tocObs?.disconnect();
  const hs = [...v.querySelectorAll(sel)];
  if (!hs.length) { v.querySelector('#ls-tocbox').hidden = true; return; }
  toc.innerHTML = hs.map((h, i) => `<button type="button"${h.tagName === 'H3' ? ' class="sub"' : ''}>${esc(h.textContent)}</button>`).join('');
  const btns = [...toc.children];
  btns.forEach((b, i) => b.onclick = () => hs[i].scrollIntoView({ behavior: 'smooth', block: 'start' }));
  const mark = () => { let cur = 0; hs.forEach((h, i) => { if (h.getBoundingClientRect().top < innerHeight * 0.3) cur = i; }); btns.forEach((b, j) => b.classList.toggle('on', j === cur)); };
  mark();
  tocObs = new IntersectionObserver(mark, { rootMargin: '0px 0px -60% 0px', threshold: [0, 1] });
  hs.forEach(h => tocObs.observe(h));
}
function exRow(e, open = true) {
  const st = S.ex[e.id]; const dn = st?.status === 'done';
  const chip = !open ? ['Khóa', ''] : dn ? (st.mode === 'independent' || st.mode === 'learned' ? ['Xong', 'ok'] : st.mode === 'solution' ? ['Xem lời giải', 'bad'] : ['Có trợ giúp', 'warn']) : exStuck(e.id) ? ['Đang kẹt', 'bad'] : st?.status === 'doing' ? ['Đang làm', 'warn'] : ['Chưa làm', ''];
  const inner = `<span class="tag">${esc(e.id)}</span><span><span class="t">${esc(e.title)}</span>${e.key ? ' <span class="chip key">Bắt buộc</span>' : ''}${e.extra ? ' <span class="chip">Luyện thêm</span>' : ''}${e.mix ? ' <span class="chip">Tổng hợp</span>' : ''}<br><span class="s">${TYPE[e.type]} · ${stars(e.difficulty)}</span></span><span class="chip ${chip[1]}">${chip[0]}</span>`;
  const sol = e.type === 'task' ? '' : `<button class="btn small ghost solbtn" data-sol="${esc(e.id)}" aria-label="Bài giải ${esc(e.id)}">Bài giải</button>`;
  return `<div class="rowx">${open ? `<a class="item" href="#${hashFor(e.id)}">${inner}</a>` : `<div class="item" style="opacity:.6">${inner}</div>`}${sol}</div>`;
}

/* ---------- BAI VE NHA ---------- */
function renderHomework() {
  const F = [['all', 'Tất cả'], ['todo', 'Chưa làm'], ['helped', 'Có trợ giúp'], ['indep', 'Đã tự làm']];
  $('#hw-filter').innerHTML = F.map(([k, n]) => `<button class="btn small ${S.hwFilter === k ? '' : 'ghost'}" data-hwf="${k}">${n}</button>`).join('');
  const match = e => { const st = S.ex[e.id]; const dn = st?.status === 'done';
    return S.hwFilter === 'all' || (S.hwFilter === 'todo' && !dn) || (S.hwFilter === 'helped' && dn && st.mode !== 'independent') || (S.hwFilter === 'indep' && dn && st.mode === 'independent'); };
  const out = [];
  for (const L of D.levels) {
    if (L.upcoming || !L.lessons) continue;
    const blocks = L.lessons.map(lid => {
      const hw = exOf(lid, 'homework'); if (!hw.length) return '';
      const l = LS[lid];
      if (!levelUnlocked(L.n) || !lessonDone(lid)) return S.hwFilter === 'all' ? `<div class="item" style="opacity:.6"><span class="tag">Khóa</span><span><span class="t">${esc(l.title)}</span><br><span class="s">Học xong bài này ở tab Học để mở ${hw.length} bài về nhà</span></span><a class="btn small ghost" href="#lesson-${lid}">Mở bài học</a></div>` : '';
      const list = hw.filter(e => !e.extra && match(e)), xs = hw.filter(e => e.extra && match(e));
      if (!list.length && !xs.length) return '';
      return `<h3 style="font-size:15px;margin:16px 0 8px" class="muted">${esc(l.title)}</h3><div class="list">${list.map(e => exRow(e)).join('')}</div>${xs.length ? `<details class="xtra"${S.hwFilter === 'all' ? '' : ' open'}><summary>Luyện thêm · ${xs.filter(e => exDone(e.id)).length}/${xs.length} bài</summary><div class="list">${xs.map(e => exRow(e)).join('')}</div></details>` : ''}`;
    }).join('');
    if (blocks.trim()) out.push(`<div class="sec"><h2>Level ${L.n} · ${esc(L.name)}</h2>${blocks}</div>`);
  }
  $('#hw-list').innerHTML = out.join('') || `<div class="notice">Chưa có bài về nhà nào mở. Học xong một bài ở tab Học, bài về nhà của bài đó sẽ xuất hiện ở đây.</div>`;
}

/* ---------- LAM BAI ---------- */
let W = null; // phien lam bai hien tai
function compareOut(actual, expect) {
  const clean = s => s.replace(/\r/g, '').split('\n').map(x => x.replace(/\s+$/, ''));
  // Dan nhieu lan chay (khung Run cu chua xoa, hoac dan noi tiep vao o) -> chi lay lan chay CUOI CUNG.
  const segs = [[]]; for (const x of clean(actual)) { if (/^Process finished with exit code/i.test(x)) segs.push([]); else segs[segs.length - 1].push(x); }
  const runs = segs.filter(g => g.some(x => x.trim()));
  let act = runs.length ? runs[runs.length - 1] : [];
  while (act.length && !act[0]) act.shift();
  if (act.length && /\.(exe|dll)\b/i.test(act[0])) act.shift();
  // Rider in dong duong dan .exe o dau moi lan chay: neu con dong .exe o giua thi cung chi lay phan sau dong .exe cuoi.
  const lastExe = act.findLastIndex(x => /^\S.*\.(exe|dll)\s*$/i.test(x) && /[\\/]/.test(x));
  if (lastExe >= 0) act = act.slice(lastExe + 1);
  const multi = runs.length > 1 || lastExe >= 0;
  const exp = clean(expect.replace(/\[\[(.*?)\]\]/g, '$1'));
  const trim = a => { while (a.length && !a[a.length - 1]) a.pop(); while (a.length && !a[0]) a.shift(); return a; };
  trim(act); trim(exp);
  const loose = s => s.replace(/(\d)[.,](?=\d)/g, '$1#').replace(/\s+%/g, '%');
  const diff = f => { for (let i = 0; i < Math.max(act.length, exp.length); i++) if (f(act[i] ?? '') !== f(exp[i] ?? '')) return i; return -1; };
  const strict = diff(x => x);
  if (strict < 0) return { ok: true, multi };
  if (diff(loose) < 0) return { ok: true, loose: true, multi };
  // near: chi khac chu hoa, dau cau, khoang trang, dau tieng Viet (kiem tra cuoi level cho nua diem)
  const near = diff(x => loose(x).normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/đ/gi, 'd').toLowerCase().replace(/[\s.,:;!?'"()]/g, '')) < 0;
  return { ok: false, near, multi, line: strict, exp: exp[strict] ?? '(hết, không còn dòng nào)', act: act[strict] ?? '(hết, không còn dòng nào)' };
}
function claudePrompt(e, mode) {
  const st = exS(e.id), code = (W?.review ? st.reviewCode : st.code) || '';
  const hw = scored(e) || mode === 'test';
  return [`Chấm giúp mình bài C# này. ${hw ? 'Đây là bài tự làm: chỉ trả lời ĐẠT hoặc CHƯA ĐẠT, chỉ ra dòng sai và vì sao sai, KHÔNG gợi ý cách sửa và KHÔNG viết lại code.' : 'Đây là bài đang học: nếu sai, chỉ ra lỗi và gợi ý MỘT bước kiểm tra tiếp theo, không viết lại toàn bộ lời giải.'} Trả lời bằng tiếng Việt, ngắn gọn.`,
    '', `Bài ${e.id} – ${e.title} (${TYPE[e.type]}, Level ${e.level})`, '', 'Đề:', e.task || e.question || '',
    '', 'Kết quả mong đợi (phần trong [[...]] là người dùng gõ):', e.expect || '', '', 'Code của mình:', '```csharp', code, '```',
    st.out ? `\nOutput thực tế khi chạy trong Rider:\n${st.out}` : '', '', 'Trả lời theo mẫu:', 'Kết quả: ĐẠT / CHƯA ĐẠT', 'Lỗi: (dòng – mô tả)', hw ? '' : 'Bước kiểm tra tiếp theo: ...'].join('\n');
}
function stuckPrompt(e) {
  const st = exS(e.id);
  return [`Mình đang học C# và bị kẹt ở bài dưới. Hãy giải thích lỗi bằng tiếng Việt dễ hiểu và gợi ý MỘT bước kiểm tra, KHÔNG đưa lời giải.`, '',
    `Bài ${e.id} – ${e.title}`, 'Đề:', e.task || e.question || '', '', 'Kết quả mong đợi:', e.expect || '', '', 'Code hiện tại:', '```csharp', (W?.review ? st.reviewCode : st.code) || '', '```',
    st.out ? `\nOutput/lỗi khi chạy:\n${st.out}` : '', '', 'Mình đã thử: (ghi vào đây)'].join('\n');
}
function inReview(e) { const st = S.ex[e.id]; return scored(e) && st?.status === 'done' && st.review && st.review.due <= today(); }
function openEx(id) {
  const e = EX[id]; const v = $('#v-ex');
  if (!e) { v.innerHTML = '<p>Không tìm thấy bài.</p>'; return; }
  if (isDrill(e) ? !drillOpen(e) : e.part === 'guided' ? !levelUnlocked(e.level) : !homeworkOpen(e)) {
    if (isDrill(e)) { v.innerHTML = `<a class="crumb" href="#today">← Hôm nay</a><div class="notice">Bài luyện này cần học xong: ${e.needs.map(l => esc(LS[l].title)).join(', ')}.</div>`; return; }
    v.innerHTML = `<a class="crumb" href="#homework">← Bài về nhà</a><div class="notice">Bài ${esc(e.id)} chưa mở. ${e.part === 'guided' ? `Level ${e.level} chưa mở.` : `Học xong bài "${esc(LS[e.lesson].title)}" để mở.`} <a href="#lesson-${e.lesson}">Mở bài học</a></div>`; return;
  }
  const st = exS(e.id);
  const review = inReview(e);
  if (review && st.reviewCode == null) st.reviewCode = e.type === 'fix' ? (e.starter || '') : '';
  if (!review && st.code == null) st.code = e.starter || '';
  W = { id, review, start: Date.now(), tick: 0, confirm: null, stuckTab: 0, quizOrder: null, reviewHelp: false, rv: { hints: 0, lessonOpen: false, solution: false } };
  if (review && (e.type === 'quiz' || e.type === 'read')) W.quizOrder = shuffle(e.options.map((_, i) => i), rng(id + today()));
  renderEx();
}
function renderEx() {
  const e = EX[W.id], st = exS(e.id), v = $('#v-ex'), hw = scored(e), dn = st.status === 'done' && !W.review;
  const back = e.part === 'guided' ? `#lesson-${e.lesson}` : isDrill(e) ? '#today' : '#homework';
  const badge = isDrill(e) ? `<span class="chip">Luyện ngẫu nhiên</span>${e.mix ? '<span class="chip">Tổng hợp</span>' : ''}<span class="chip" title="Phạm vi kiến thức">Kiến thức tới: ${esc(LS[e.lesson].title)}</span>` : W.review ? '<span class="chip warn">Ôn tập</span>' : hw ? '<span class="chip">Về nhà</span>' : '<span class="chip ok">Có hướng dẫn</span>';
  const L = [];
  L.push(`<a class="crumb" href="${back}">← ${e.part === 'guided' ? esc(LS[e.lesson].title) : isDrill(e) ? 'Hôm nay' : 'Bài về nhà'}</a>`);
  L.push(`<div class="ws-top"><span class="tag">${esc(e.id)}</span><h1>${esc(e.title)}</h1>${badge}${e.key ? '<span class="chip key">Nhiệm vụ bắt buộc</span>' : ''}<span class="chip">${TYPE[e.type]} · ${stars(e.difficulty)}</span>${exStuck(e.id) ? `<span class="chip bad" title="${esc(stuckWhy(st, st.timeSec || 0, STUCK_EX))}">Đang kẹt</span>` : ''}<span class="timer" id="ex-timer" title="Thời gian học thật trên bài này (tự dừng khi chuyển tab hoặc không thao tác)">${fmtT(st.timeSec)}</span>${e.type !== 'task' ? `<button class="btn small ghost" data-sol="${esc(e.id)}">Bài giải</button>` : ''}</div>`);
  if (dn) L.push(doneBox(e, st));
  const head = L.splice(0).join('');
  L.push('<div class="ws"><div>');
  // cot trai: de bai
  if (e.type === 'quiz' || e.type === 'read') {
    L.push(`<div class="panel"><h3>Câu hỏi</h3><div class="md">${md(e.question)}</div>${e.code ? codeBlock(e.code, 'csharp') : ''}</div>`);
  } else {
    L.push(`<div class="panel"><h3>Đề bài</h3><div class="md">${md(e.task)}</div></div>`);
    if (e.expect) L.push(`<div class="panel"><h3>Kết quả cần đạt khi chạy</h3><div class="legend"><span>Chữ thường: máy in ra</span><span><span class="ty">tô vàng</span>: bạn gõ khi chạy</span></div><div class="expect">${expectHTML(e.expect)}</div>${!e.pasteCheck && e.type !== 'task' ? '<p class="muted" style="font-size:13.5px;margin:8px 0 0">Bài này có phần ngẫu nhiên hoặc rút gọn ("..."), nên tự đối chiếu bằng mắt thay vì dán output.</p>' : ''}</div>`);
  }
  L.push(helpPanel(e, st, hw));
  L.push(exErrPanel(e));
  if (e.type !== 'task') L.push(`<div class="panel"><h3>Sổ tay lỗi (ghi cho chính mình)</h3><label class="f" for="n1">Tôi thấy gì?</label><textarea class="in" id="n1" data-note="seen">${esc(st.note?.seen || '')}</textarea><label class="f" for="n2">Nguyên nhân là gì?</label><textarea class="in" id="n2" data-note="cause">${esc(st.note?.cause || '')}</textarea><label class="f" for="n3">Tôi đã kiểm tra lại bằng cách nào?</label><textarea class="in" id="n3" data-note="check">${esc(st.note?.check || '')}</textarea></div>`);
  L.push('</div><div>');
  L.push(workPanel(e, st, hw));
  L.push('</div></div>');
  // video bai giang nam trong khung rieng, khong ve lai khi mo goi y / so ket qua nen video dang phat khong bi dung.
  // Chi hien o bai co huong dan: o bai ve nha, mo bai giang tinh la tro giup (tru diem).
  if (!$('#ex-body', v)) v.innerHTML = '<div id="ex-head"></div><div id="ex-vhost"></div><div id="ex-body"></div>';
  $('#ex-head', v).innerHTML = head + '<div id="ex-warn"></div>'; showSlowWarn();
  const vkey = e.part === 'guided' && !W.review ? e.lesson : '', host = $('#ex-vhost', v);
  if (host.dataset.key !== vkey) {
    host.dataset.key = vkey;
    host.innerHTML = vkey ? `<details class="panel exvid" ${LS[vkey].video ? 'open' : ''}><summary>Video bài giảng · ${esc(LS[vkey].title)}${LS[vkey].video ? '' : ' · chưa có'}</summary>${videoHTML(LS[vkey].video)}</details>` : '';
  }
  $('#ex-body', v).innerHTML = L.join('');
}
function fmtT(s) { s = Math.floor(s || 0); const h = Math.floor(s / 3600), m = Math.floor(s % 3600 / 60); return `${h ? h + ':' + pad(m) : m}:${pad(s % 60)}`; }
function doneBox(e, st) {
  const nx = nextAfter(e);
  const mode = { learned: 'Đã học', independent: 'Tự làm, không dùng trợ giúp', helped: 'Làm có trợ giúp', solution: 'Đã xem lời giải' }[st.mode] || '';
  const rv = st.review ? ` Lần ôn tới: ${parseD(st.review.due).toLocaleDateString('vi-VN')}.` : '';
  return `<div class="donebox"><b>Hoàn thành · +${Math.round(st.points || 0)} điểm</b> — ${mode}.${rv}<div class="row" style="margin-top:10px">${nx ? `<a class="btn" href="${nx.href}">${esc(nx.label)}</a>` : ''}<a class="btn" href="#today">Về Hôm nay</a></div></div>`;
}
function nextAfter(e) {
  if (isDrill(e)) { const n = (S.days[today()]?.drills || []).find(id => id !== e.id && EX[id] && !exDone(id)); return n ? { href: '#' + hashFor(n), label: 'Bài luyện tiếp theo' } : null; }
  if (e.part === 'guided') { const g = exOf(e.lesson, 'guided'); const i = g.indexOf(e); return g[i + 1] ? { href: '#' + hashFor(g[i + 1].id), label: 'Bài tiếp theo' } : { href: '#lesson-' + e.lesson, label: 'Quay lại bài học' }; }
  const n = pendingHW()[0]; return n ? { href: '#' + hashFor(n.id), label: `Bài về nhà tiếp: ${n.id}` } : null;
}
function helpPanel(e, st0, hw) {
  const st = hw && W.review ? W.rv : st0;
  const nH = (e.hints || []).length; const out = [];
  const shownHints = hw ? st.hints : (W.freeHints ?? (st.hints || 0));
  const hintsHTML = (e.hints || []).slice(0, shownHints).map((h, i) => `<div class="hint"><b>Gợi ý ${i + 1}.</b> ${inline(h)}</div>`).join('');
  const solShown = hw ? st.solution : W.freeSol;
  const generic = (e.type === 'code' || e.type === 'fix' || e.type === 'project') ? `<div class="tabs" role="tablist">${['Không chạy được', 'Chạy rồi dừng vì lỗi', 'Chạy ra sai'].map((t, i) => `<button role="tab" aria-selected="${W.stuckTab === i}" data-stab="${i}">${t}</button>`).join('')}</div><div class="md" style="font-size:15px">${md(STUCK[W.stuckTab])}</div>` : '';
  if (hw) {
    const steps = [];
    for (let i = 0; i < nH; i++) steps.push({ k: 'hint', i, label: `Gợi ý ${i + 1}`, cost: i === 0 ? '−20% điểm' : '−10% điểm', on: st.hints > i, can: st.hints === i });
    steps.push({ k: 'lesson', label: 'Xem lại bài giảng', cost: '−20% điểm', on: st.lessonOpen, can: st.hints >= nH && !st.lessonOpen });
    steps.push({ k: 'sol', label: 'Lời giải', cost: 'còn 0 điểm', on: st.solution, can: st.lessonOpen && !st.solution });
    out.push(`<div class="panel"><h3>Tôi đang kẹt</h3>${generic ? `<p class="muted" style="margin:0 0 8px;font-size:14px">Mẹo chung, xem miễn phí:</p>${generic}` : ''}
    <p class="muted" style="margin:14px 0 8px;font-size:14px">Trợ giúp theo bài (mở lần lượt, mỗi bậc trừ điểm bài này):</p><div class="help">${steps.map(s => `<button class="ladderbtn" data-help="${s.k}" ${s.on || !s.can ? 'disabled' : ''}><span>${s.on ? '✓ ' : ''}${s.label}</span><small>${s.cost}</small></button>`).join('')}</div>
    ${W.confirm ? `<div class="confirm">Mở <b>${esc(W.confirm.label)}</b> sẽ ${esc(W.confirm.cost)} của bài này và bài sẽ được ghi là "làm có trợ giúp". Mở?<div class="row" style="margin-top:8px"><button class="btn small" data-help-yes>Mở</button><button class="btn small ghost" data-help-no>Thôi, tự thử tiếp</button></div></div>` : ''}
    ${hintsHTML}${st.lessonOpen ? `<button class="btn small ghost" data-theory="${e.lesson}" style="margin-top:8px">Mở lại bài giảng</button>` : ''}${solShown && e.solution ? `<h3 style="margin-top:14px">Lời giải</h3>${codeBlock(e.solution, 'csharp')}` : ''}
    <div class="row" style="margin-top:12px"><button class="btn small ghost" data-copy-stuck>Sao chép câu hỏi gửi Claude</button></div></div>`);
  } else {
    out.push(`<div class="panel"><h3>Trợ giúp (miễn phí ở phần học)</h3>${generic}<div class="row" style="margin-top:10px">${nH ? `<button class="btn small ghost" data-free="hint" ${shownHints >= nH ? 'disabled' : ''}>Gợi ý ${Math.min(shownHints + 1, nH)}/${nH}</button>` : ''}<button class="btn small ghost" data-theory="${e.lesson}">Xem bài giảng</button>${e.solution ? `<button class="btn small ghost" data-free="sol">${solShown ? 'Ẩn lời giải' : 'Xem lời giải'}</button>` : ''}${e.type !== 'quiz' && e.type !== 'read' && e.type !== 'task' ? '<button class="btn small ghost" data-copy-stuck>Sao chép câu hỏi gửi Claude</button>' : ''}</div>${hintsHTML}${solShown && e.solution ? `<h3 style="margin-top:14px">Lời giải</h3>${codeBlock(e.solution, 'csharp')}` : ''}</div>`);
  }
  return out.join('');
}
const STUCK = [
  `Rider gạch đỏ hoặc báo lỗi khi bấm Run. Đọc **dòng lỗi đầu tiên** trong khung Problems hoặc Build — nó ghi vị trí, ví dụ \`(3,12)\` là dòng 3, cột 12.\n- Đủ cặp nháy kép \`" "\` và cặp ngoặc \`( )\` \`{ }\` chưa?\n- Cuối mỗi lệnh có dấu \`;\` chưa?\n- Chữ hoa/thường: \`Console\`, \`WriteLine\`, \`ReadLine\`.\n- Tên biến viết giống hệt nhau ở mọi chỗ chưa?`,
  `Chương trình chạy được một đoạn rồi hiện chữ đỏ (exception) và dừng.\n- **Ghi lại dữ liệu bạn vừa nhập** — lỗi thường chỉ xảy ra với một số giá trị.\n- \`FormatException\`: nhập chữ khi chương trình cần số, hoặc gõ \`7.5\` trên máy dùng dấu phẩy.\n- \`IndexOutOfRangeException\`: dùng vị trí vượt quá mảng (chỉ số hợp lệ từ 0 đến Length − 1).\n- Tìm dòng có \`Program.cs:line N\` trong thông báo để biết dòng gây lỗi.`,
  `Chương trình chạy xong nhưng kết quả khác mong đợi.\n- Dán output thực tế vào ô **So kết quả** bên cạnh để xem dòng khác đầu tiên.\n- Thêm tạm \`Console.WriteLine(tenBien);\` ở giữa chương trình để xem giá trị có đúng như bạn nghĩ không.\n- Thử lại đúng bộ dữ liệu trong phần "Kết quả cần đạt".`
];
function workPanel(e, st, hw) {
  const out = [];
  if (e.type === 'quiz' || e.type === 'read') {
    const order = W.quizOrder || e.options.map((_, i) => i);
    const answered = W.review ? W.qDone : st.status === 'done';
    out.push(`<div class="panel"><h3>Chọn đáp án</h3><div class="opts">${order.map(i => {
      const cls = answered && i === e.answer ? 'right' : (W.wrong || []).includes(i) ? 'wrong' : '';
      return `<button class="opt ${cls}" data-opt="${i}" ${answered || (W.wrong || []).includes(i) ? 'disabled' : ''}>${esc(e.options[i])}</button>`;
    }).join('')}</div>${answered || W.showWhy ? `<div class="res ${answered ? 'ok' : 'bad'}">${md(e.why)}</div>` : ''}${W.wrongMsg ? `<div class="res bad">${esc(W.wrongMsg)}</div>` : ''}</div>`);
    return out.join('');
  }
  if (e.type === 'task') {
    const done = st.steps || [];
    out.push(`<div class="panel"><h3>Đánh dấu khi đã làm</h3>${e.steps.map((s, i) => `<label class="check"><input type="checkbox" data-step="${i}" ${done[i] ? 'checked' : ''}><span>${inline(s)}</span></label>`).join('')}<button class="btn accent" data-task-done ${e.steps.every((_, i) => done[i]) && st.status !== 'done' ? '' : 'disabled'}>${st.status === 'done' ? 'Đã xong' : 'Hoàn thành'}</button></div>`);
    return out.join('');
  }
  const codeVal = W.review ? st.reviewCode : st.code;
  const ran = W.review ? W.ran : st.ran;
  out.push(`<div class="panel"><h3>${W.review ? 'Viết lại từ trang trống' : e.type === 'fix' ? 'Code cần sửa' : 'Code của bạn'}</h3>
  <p class="muted" style="margin:0 0 8px;font-size:14px">Viết và chạy trong Rider, rồi dán bản vừa chạy vào đây để lưu. Ô này chỉ lưu những gì bạn dán hoặc gõ trên web.</p>
  <textarea class="code" id="code" spellcheck="false" aria-label="Code C#">${esc(codeVal || '')}</textarea>
  <div class="row" style="margin-top:8px"><button class="btn small ghost" data-copy-code>Sao chép code sang Rider</button>${e.starter && !W.review ? '<button class="btn small ghost" data-reset-code>Đặt lại code ban đầu</button>' : ''}<span class="muted" style="font-size:13px" id="saved-at">${st.savedAt ? 'Đã lưu ' + esc(st.savedAt) : ''}</span></div></div>`);
  if (e.pasteCheck) out.push(`<div class="panel"><h3>So kết quả</h3><p class="muted" style="margin:0 0 8px;font-size:14px">Nút So chỉ đọc <b>chữ chương trình in ra</b> (không đọc ô code ở trên). Chạy trong Rider, chọn toàn bộ chữ trong khung Run (Ctrl+A, Ctrl+C) rồi dán vào đây. Sửa code xong thì chạy lại và dán output mới.</p><textarea class="code out" id="out" spellcheck="false" aria-label="Output khi chạy">${esc(st.out || '')}</textarea><div class="row" style="margin-top:8px"><button class="btn small" data-compare>${W.cmp ? 'So lại' : 'So với kết quả cần đạt'}</button>${st.out ? '<button class="btn small ghost" data-clear-out>Xóa ô output</button>' : ''}</div><div id="cmp">${W.cmp ? cmpHTML(W.cmp, W.cmpStale) : W.cmpEmpty ? '<div class="res bad"><b>Ô output đang trống, chưa có gì để so.</b><br>Nút này so <b>chữ chương trình in ra</b>, không đọc code ở ô "Code của bạn". Cách làm: bấm Run trong Rider → bấm vào khung Run bên dưới → Ctrl+A, Ctrl+C → bấm vào ô trên này → Ctrl+V → bấm So.</div>' : ''}</div></div>`);
  const finishable = ran || (W.cmp?.ok && !W.cmpStale);
  out.push(`<div class="panel"><h3>Nộp bài</h3>
  <label class="check"><input type="checkbox" id="ran" ${ran ? 'checked' : ''}><span>Tôi đã chạy chương trình trong Rider và kết quả <b>giống</b> phần "Kết quả cần đạt".</span></label>
  <div class="row"><button class="btn ghost small" data-claude>Gửi Claude chấm</button><label class="check" style="padding:0"><input type="checkbox" id="claude-ok" ${st.claude ? 'checked' : ''}><span style="font-size:14px">Claude đã chấm: ĐẠT</span></label></div>
  <p class="muted" style="font-size:13.5px;margin:6px 0 12px">"Gửi Claude chấm" sao chép sẵn đề và code của bạn; dán vào chat Claude để nhận nhận xét. Claude chỉ đọc code, không chạy thật — bài chỉ tính xong khi bạn đã tự chạy đúng.</p>
  <button class="btn accent" data-finish ${finishable && (st.status !== 'done' || W.review) ? '' : 'disabled'}>${W.review ? 'Hoàn thành lượt ôn' : st.status === 'done' ? 'Đã hoàn thành' : 'Hoàn thành bài'}</button></div>`);
  return out.join('');
}
function cmpHTML(c, stale) {
  const meta = `<div class="muted" style="font-size:13px;margin-top:6px">Lần so thứ ${c.n || 1} · ${esc(c.at || '')}${c.multi ? ' · ô có nhiều lần chạy, chỉ so lần chạy cuối cùng' : ''}</div>`
    + (stale ? '<div class="muted" style="font-size:13px;margin-top:4px"><b>Đã sửa sau lần so này</b> — chạy lại trong Rider, dán output mới rồi bấm <b>So lại</b>.</div>' : '');
  const st = stale ? ' style="opacity:.55"' : '';
  if (c.ok) return `<div class="res ok"${st}><b>Khớp với kết quả cần đạt.</b>${c.loose ? ' (Chỉ khác dấu thập phân/phân cách hàng nghìn do cài đặt vùng của máy.)' : ''}${meta}</div>`;
  return `<div class="res bad"${st}><b>Khác ở dòng ${c.line + 1}.</b><pre>Cần:   ${esc(c.exp)}\nĐang có: ${esc(c.act)}</pre><span class="muted" style="font-size:14px">Kiểm tra lệnh in ra dòng này: khoảng trắng, dấu câu, chữ hoa/thường, hoặc phép tính trước đó.</span>${c.same ? '<div class="muted" style="font-size:13px;margin-top:6px"><b>Output trong ô giống hệt lần so trước.</b> Sửa code xong cần chạy lại trong Rider rồi dán output mới vào ô (ô web không tự chạy code).</div>' : ''}${meta}</div>`;
}
function ghiLuotOn(e, clean) { // ghi mot luot on: dat thi gian lich, chua dat thi mai lam lai
  const st = exS(e.id);
  const r = st.review || { stage: 0 };
  const iv = isDrill(e) ? KeHoach.IV_LUYEN : [1, 3, 7, 14, 30];
  if (clean) { st.cleanAt = today(); r.stage = (r.stage || 0) + 1; if (r.stage >= iv.length) { delete st.review; } else { r.due = addDays(today(), iv[r.stage]); st.review = r; } st.reviewPts = (st.reviewPts || 0) + base(e) * .5; if (st.mode !== 'independent' && st.mode !== 'learned') { st.mode = 'independent'; } }
  else { st.review = { stage: 0, due: addDays(today(), 1) }; }
  logDone('r:' + e.id);
}
function finishEx(e, extra = {}) {
  const st = exS(e.id); const hw = scored(e);
  if (W?.review) {
    const clean = !W.reviewHelp && !W.reviewWrong;
    ghiLuotOn(e, clean); W.review = false; W.reviewDone = clean;
    refreshMet(); save(true); toast(clean ? 'Ôn tập đạt — giãn lịch ôn.' : 'Đã ghi lượt ôn. Bài sẽ quay lại ngày mai.');
    renderEx(); renderMeta(); return;
  }
  if (st.status === 'done') return;
  st.status = 'done'; st.attempts = (st.attempts || 0) + 1;
  if (isDrill(e)) {
    const p = extra.forceZero ? 1 : penalty(e, st) + (extra.quizPenalty || 0);
    st.mode = st.solution || extra.forceZero ? 'solution' : (st.hints || st.lessonOpen || extra.quizPenalty) ? 'helped' : 'independent';
    st.points = Math.max(0, base(e) * (1 - Math.min(1, p)));
    // bai luyen tung kho (sai nhieu, dung tro giup, ton gap doi thoi gian) quay lai sau 1, 3, 7 ngay
    const slow = (st.timeSec || 0) >= 2 * (KeHoach.tbThoiGian(S, D)[e.type] || 600) && st.timeSec >= 300;
    if (st.mode !== 'independent' || (st.wrong || 0) >= 2 || slow || exStuck(e.id)) st.review = { stage: 0, due: addDays(today(), 1) };
    logDone('d:' + e.id);
  }
  else if (!hw) { st.mode = 'learned'; st.points = base(e) * .5; logDone('g:' + e.id); }
  else {
    const p = extra.forceZero ? 1 : penalty(e, st) + (extra.quizPenalty || 0);
    st.mode = st.solution || extra.forceZero ? 'solution' : (st.hints || st.lessonOpen || extra.quizPenalty) ? 'helped' : 'independent';
    st.points = Math.max(0, base(e) * (1 - Math.min(1, p)));
    st.review = { stage: 0, due: addDays(today(), 1) };
    logDone(e.id);
  }
  st.firstDone ||= today(); st.lastDone = today(); st.doneH = new Date().getHours(); st.doneSec ??= st.timeSec || 0; st.doneDays ??= daysOn(st);
  // tu dong hoan thanh bai hoc khi xong het bai co huong dan
  if (!hw && lessonReady(e.lesson) && !lessonDone(e.lesson)) { S.lessons[e.lesson] = today(); logDone('L:' + e.lesson); toast(`Đã học xong "${LS[e.lesson].title}"${exOf(e.lesson, 'homework').length ? ' — bài về nhà đã mở' : ''}`); }
  refreshMet(); save(true); renderEx(); renderMeta();
}
function finishLesson(lid) { if (lessonDone(lid)) return; S.lessons[lid] = today(); logDone('L:' + lid); refreshMet(); save(true); renderLesson(lid); renderMeta(); toast('Đã hoàn thành bài học'); }

function solutionHTML(e) {
  if (e.type === 'quiz' || e.type === 'read') return `${e.code ? codeBlock(e.code, 'csharp') : ''}<p><b>Đáp án:</b> <code>${esc(e.options[e.answer])}</code></p><div class="md">${md(e.why)}</div>`;
  return `${codeBlock(e.solution || '', 'csharp')}${e.expect ? `<h3 style="font-size:15px;margin:14px 0 6px" class="muted">Kết quả khi chạy</h3><div class="expect">${expectHTML(e.expect)}</div>` : ''}<p class="muted" style="font-size:14px">Đây là một cách giải. Code của bạn khác nhưng chạy ra đúng kết quả thì vẫn đúng.</p>`;
}
function showSolution(id, force) {
  const e = EX[id]; if (!e) return;
  const st = S.ex[id];
  const costly = scored(e) && st?.status !== 'done' && !st?.solution && !(W?.review && W.id === id ? W.rv.solution : false);
  if (costly && !force) {
    modal(`Bài giải ${e.id}`, `<p>Đây là ${isDrill(e) ? 'bài luyện' : 'bài về nhà'} chưa làm xong. Mở bài giải lúc này thì bài còn <b>0 điểm</b> và được ghi là "xem lời giải"${isDrill(e) ? '' : ' (sẽ quay lại ở lượt ôn)'}.</p><p class="muted" style="font-size:14px">Muốn gợi ý nhẹ hơn, đóng hộp này và dùng mục "Tôi đang kẹt" trong bài.</p><div class="row"><button class="btn" data-sol="${esc(id)}" data-sol-force="1">Vẫn mở bài giải</button><button class="btn ghost" id="modal-close2">Thôi, tự làm tiếp</button></div>`);
    return;
  }
  if (scored(e) && st?.status !== 'done') {
    const s2 = exS(id);
    if (W?.review && W.id === id) { W.rv.solution = true; W.reviewHelp = true; } else s2.solution = true;
    if (s2.status === 'new') s2.status = 'doing';
    save();
  } else if (isHW(e) && W?.review && W.id === id) { W.rv.solution = true; W.reviewHelp = true; }
  const sv = exS(id); sv.solViews = (sv.solViews || 0) + 1; save();
  modal(`Bài giải ${e.id} · ${e.title}`, solutionHTML(e));
  if (W && W.id === id) renderEx();
}

/* ---------- KIEM TRA THANG ---------- */
function eligibleLevels() { return D.levels.filter(L => !L.upcoming && L.n > 0 && levelComplete(L.n)).map(L => L.n); }
function testStatus() {
  const m = ym(today()), lv = eligibleLevels(), T = S.tests[m];
  const label = `${Number(m.slice(5))}/${m.slice(0, 4)}`;
  if (lv.length < 2 && !T) return { available: false, label, msg: `Mở khi bạn đã hoàn thành ít nhất 2 level (hiện ${lv.length}).` };
  const att = T?.attempts || [];
  const last = att[att.length - 1];
  if (last && !last.submitted) return { available: true, label, msg: 'Bạn đang làm dở bài kiểm tra.', attempt: last, running: true };
  if (last?.passed) return { available: true, label, msg: `Đã đạt ${last.score} điểm.`, attempt: last, done: true };
  if (last && att.length >= 2) return { available: true, label, msg: `Đã làm 2 lần, điểm cao nhất ${Math.max(...att.map(a => a.score))}. Hẹn tháng sau.`, attempt: last, done: true };
  if (last) { const wait = 3 - daysBetween(last.date, today()); return { available: true, label, msg: wait > 0 ? `Chưa đạt (${last.score} điểm). Thi lại được sau ${wait} ngày.` : `Chưa đạt (${last.score} điểm). Đã có thể thi lại với bộ câu khác.`, attempt: last, canRetake: wait <= 0 }; }
  return { available: true, label, msg: `Mở cả tháng: 60 phút, 10 câu trắc nghiệm + 3 bài code, không có trợ giúp.` };
}
function buildTest(attemptNo) {
  const lv = eligibleLevels(), r = rng('test' + ym(today()) + attemptNo);
  const recent = lv.slice(-2), older = lv.slice(0, -2);
  const qPool = l => shuffle(D.exercises.filter(e => l.includes(e.level) && (e.type === 'quiz' || e.type === 'read')), r);
  let quiz = qPool(recent).slice(0, older.length ? 7 : 10);
  if (older.length) quiz = quiz.concat(qPool(older).slice(0, 10 - quiz.length));
  if (quiz.length < 10) quiz = quiz.concat(qPool(lv).filter(e => !quiz.includes(e)).slice(0, 10 - quiz.length));
  const cAll = D.exercises.filter(e => lv.includes(e.level) && ['code', 'fix', 'project'].includes(e.type) && e.expect);
  const cPool = shuffle(cAll.filter(isHW), r).concat(shuffle(cAll.filter(e => !isHW(e)), r));
  const code = [];
  for (const d of [1, 2, 3]) { const c = cPool.find(e => e.difficulty === d && !code.includes(e)) || cPool.find(e => !code.includes(e)); if (c) code.push(c); }
  return { quiz: quiz.map(e => e.id), code: code.map(e => e.id) };
}
function startTest() {
  const m = ym(today()); const T = (S.tests[m] ||= { attempts: [] });
  const set = buildTest(T.attempts.length);
  T.attempts.push({ date: today(), started: Date.now(), ...set, ans: {}, codeScore: {}, codeText: {}, submitted: false });
  save(true); renderTest();
}
function submitTest(a) {
  const qn = a.quiz.length || 1;
  const right = a.quiz.filter(id => a.ans[id] === EX[id].answer).length;
  const qScore = Math.round(40 * right / qn);
  const cScore = a.code.length ? Math.round(a.code.reduce((s, id) => s + (Number(a.codeScore[id]) || 0), 0) / (20 * a.code.length) * 60) : 0;
  a.score = qScore + cScore; a.qScore = qScore; a.cScore = cScore;
  a.fullCode = a.code.some(id => Number(a.codeScore[id]) === 20);
  a.passed = a.score >= 70 && a.fullCode; a.submitted = true; a.submittedAt = Date.now();
  // cau sai -> dua bai ve nha cung bai hoc vao on tap
  const weak = new Set(a.quiz.filter(id => a.ans[id] !== EX[id].answer).map(id => EX[id].lesson).concat(a.code.filter(id => Number(a.codeScore[id]) < 20).map(id => EX[id].lesson)));
  for (const e of D.exercises) if (weak.has(e.lesson) && exDone(e.id) && isHW(e)) S.ex[e.id].review = { stage: 0, due: addDays(today(), 1) };
  a.weak = [...weak];
  logDone('T:' + ym(today()) + ':' + a.started);
  refreshMet(); save(true);
}
let testTimer = 0;
function renderTest() {
  const v = $('#v-test'), t = testStatus();
  clearInterval(testTimer);
  if (!t.available) { v.innerHTML = `<a class="crumb" href="#today">← Hôm nay</a><h1 style="font-size:32px">Kiểm tra tháng ${esc(t.label)}</h1><div class="notice">${esc(t.msg)}</div>`; return; }
  const a = t.attempt;
  if (!a || (!a.submitted ? false : t.canRetake && !t.done && false)) {
    v.innerHTML = `<a class="crumb" href="#today">← Hôm nay</a><h1 style="font-size:32px">Kiểm tra tháng ${esc(t.label)}</h1><div class="card" style="margin-top:14px;max-width:680px"><ul><li>10 câu trắc nghiệm (40 điểm) + 3 bài code (60 điểm), lấy từ các level bạn đã hoàn thành.</li><li>60 phút, hết giờ tự nộp. Không có gợi ý, bài giảng hay lời giải.</li><li>Được dùng Rider để chạy code. Bài code tự chấm hoặc gửi Claude chấm rồi nhập điểm.</li><li><b>Đạt:</b> từ 70 điểm <b>và</b> ít nhất 1 bài code đúng hoàn toàn.</li><li>Không đạt: thi lại 1 lần sau 3 ngày với bộ câu khác.</li></ul><button class="btn accent" data-test-start>Bắt đầu làm bài</button></div>`; return;
  }
  if (a.submitted) { v.innerHTML = testReport(a, t); return; }
  const left = () => Math.max(0, a.started + 60 * 60e3 - Date.now());
  if (left() <= 0) { submitTest(a); renderTest(); return; }
  const q = a.quiz.map((id, i) => { const e = EX[id]; return `<div class="panel"><h3>Câu ${i + 1}</h3><div class="md">${md(e.question)}</div>${e.code ? codeBlock(e.code, 'csharp') : ''}<div class="opts">${e.options.map((o, j) => `<button class="opt" style="${a.ans[id] === j ? 'border-color:var(--ink);box-shadow:inset 0 0 0 1px var(--ink)' : ''}" data-tq="${id}" data-tj="${j}">${esc(o)}</button>`).join('')}</div></div>`; }).join('');
  const c = a.code.map((id, i) => { const e = EX[id]; return `<div class="panel"><h3>Bài code ${i + 1} · ${stars(e.difficulty)}</h3><div class="md">${md(e.task)}</div>${e.starter ? codeBlock(e.starter, 'csharp') : ''}<div class="expect">${expectHTML(e.expect)}</div><label class="f" for="tc-${i}">Code bạn đã chạy (dán vào để lưu)</label><textarea class="code" style="min-height:160px" id="tc-${i}" data-tcode="${id}">${esc(a.codeText[id] || '')}</textarea><label class="f" for="ts-${i}">Tự chấm (hoặc theo Claude)</label><select class="in" id="ts-${i}" data-tscore="${id}"><option value="">Chưa chấm</option><option value="20" ${a.codeScore[id] == 20 ? 'selected' : ''}>Đúng hoàn toàn (20)</option><option value="10" ${a.codeScore[id] == 10 ? 'selected' : ''}>Đúng một phần (10)</option><option value="0" ${a.codeScore[id] === '0' ? 'selected' : ''}>Sai / chưa làm (0)</option></select><button class="btn small ghost" style="margin-top:8px" data-tclaude="${id}">Gửi Claude chấm</button></div>`; }).join('');
  v.innerHTML = `<div class="ws-top" style="position:sticky;top:0;background:var(--canvas);z-index:5;padding:8px 0"><h1>Kiểm tra tháng ${esc(t.label)}</h1><span class="timer" id="test-left" style="font-size:18px;color:var(--ink)"></span><button class="btn accent" data-test-submit>Nộp bài</button></div><div id="test-confirm"></div><h2 style="font-size:20px;margin:10px 0">Trắc nghiệm</h2>${q}<h2 style="font-size:20px;margin:22px 0 10px">Bài code</h2>${c}`;
  const tick = () => { const l = left(); const el = $('#test-left'); if (!el) { clearInterval(testTimer); return; } el.textContent = `Còn ${Math.floor(l / 6e4)}:${pad(Math.floor(l % 6e4 / 1e3))}`; if (l <= 0) { clearInterval(testTimer); submitTest(a); renderTest(); toast('Hết giờ — đã tự nộp bài'); } };
  tick(); testTimer = setInterval(tick, 1000);
}
function testReport(a, t) {
  const rows = a.quiz.map((id, i) => { const e = EX[id], ok = a.ans[id] === e.answer; return `<tr><td>Câu ${i + 1}</td><td>${esc(e.title)} <span class="muted">(Level ${e.level})</span></td><td>${ok ? '<span class="chip ok">Đúng</span>' : `<span class="chip bad">Sai</span> <span class="muted">Đáp án: ${esc(e.options[e.answer])}</span>`}</td></tr>`; }).join('')
    + a.code.map((id, i) => `<tr><td>Code ${i + 1}</td><td>${esc(EX[id].title)}</td><td>${a.codeScore[id] ?? 0}/20</td></tr>`).join('');
  const weak = (a.weak || []).map(l => LS[l]?.title).filter(Boolean);
  return `<a class="crumb" href="#today">← Hôm nay</a><h1 style="font-size:32px">Kết quả kiểm tra tháng ${esc(t.label)}</h1>
  <div class="${a.passed ? 'donebox' : 'notice'}" style="margin-top:12px"><b style="font-size:22px">${a.score}/100 · ${a.passed ? 'ĐẠT' : 'CHƯA ĐẠT'}</b><br>Trắc nghiệm ${a.qScore}/40 · Code ${a.cScore}/60${!a.fullCode ? ' · cần ít nhất 1 bài code đúng hoàn toàn' : ''}. ${esc(t.msg)}</div>
  ${weak.length ? `<p><b>Nên luyện lại:</b> ${weak.map(esc).join(', ')}. Bài về nhà của các mục này đã được đưa vào ôn tập ngày mai.</p>` : ''}
  ${t.canRetake ? '<button class="btn" data-test-start>Thi lại với bộ câu khác</button>' : ''}
  <div class="scroll" style="margin-top:14px"><table><thead><tr><th>Câu</th><th>Nội dung</th><th>Kết quả</th></tr></thead><tbody>${rows}</tbody></table></div>`;
}

/* ---------- THONG KE ---------- */
function renderStats() {
  const done = Object.entries(S.ex).filter(([, s]) => s.status === 'done');
  const hwDone = done.filter(([id]) => EX[id] && isHW(EX[id]));
  const indep = hwDone.filter(([, s]) => s.mode === 'independent').length;
  const secs = Object.values(S.ex).reduce((s, x) => s + (x.timeSec || 0), 0) + Object.values(S.lt || {}).reduce((s, x) => s + (x.sec || 0), 0);
  const si = streakInfo();
  $('#kpis').innerHTML = [[done.length + Object.keys(S.lessons).length, 'bài học và bài tập đã xong'], [hwDone.length ? Math.round(indep / hwDone.length * 100) + '%' : '—', 'bài về nhà tự làm, không trợ giúp'], [si.best, 'chuỗi ngày dài nhất'], [`${Math.floor(secs / 3600)}g ${pad(Math.floor(secs % 3600 / 60))}p`, 'thời gian học thật']].map(([b, s]) => `<div class="kpi"><b>${b}</b><span>${s}</span></div>`).join('');
  renderStuckNow(); renderWrong(); renderWeek(); renderErrBook(); renderBestHour();
  // heatmap 12 tuan, bat dau thu Hai
  const t = today(), dow = (new Date().getDay() + 6) % 7, start = addDays(t, -dow - 77);
  const cells = []; for (let i = 0; i < 84; i++) { const d = addDays(start, i); const n = (S.log[d] || []).filter(x => !x.startsWith('g:')).length + (S.log[d] || []).filter(x => x.startsWith('g:')).length * .5; const l = d > t ? -1 : n === 0 ? 0 : n < 3 ? 1 : n < 6 ? 2 : 3; cells.push(`<i ${l >= 0 ? `data-l="${l}"` : 'style="opacity:.25"'} class="${d === t ? 't' : ''}" title="${d}: ${Math.round(n)} việc"></i>`); }
  $('#heat').innerHTML = cells.join('');
  // cach hoan thanh bai (bai ve nha + bai luyen; bai co huong dan khong tinh)
  const cm = { independent: 0, helped: 0, solution: 0 };
  for (const x of Object.values(S.ex)) if (x.status === 'done' && x.mode in cm) cm[x.mode]++;
  const ctot = cm.independent + cm.helped + cm.solution, CM = [['independent', 'Tự làm, không trợ giúp', 'var(--c-teal)'], ['helped', 'Có dùng gợi ý hoặc bài giảng', 'var(--accent)'], ['solution', 'Phải xem lời giải', 'var(--c-red)']];
  if (!ctot) $('#howdone').innerHTML = '<p class="muted" style="margin:0">Chưa có bài về nhà nào xong. Làm xong bài đầu tiên, biểu đồ sẽ hiện ở đây.</p>';
  else {
    const C = 2 * Math.PI * 50; let off = 0;
    const segs = CM.map(([k, , c]) => { const len = cm[k] / ctot * C, seg = cm[k] ? `<circle cx="60" cy="60" r="50" fill="none" stroke="${c}" stroke-width="16" stroke-dasharray="${len.toFixed(2)} ${C.toFixed(2)}" stroke-dashoffset="${(-off).toFixed(2)}"/>` : ''; off += len; return seg; }).join('');
    const pct = k => Math.round(cm[k] / ctot * 100);
    $('#howdone').innerHTML = `<div class="howdone"><div class="ring" role="img" aria-label="${CM.map(([k, t]) => `${t}: ${cm[k]} bài`).join(', ')}"><svg viewBox="0 0 120 120"><circle cx="60" cy="60" r="50" fill="none" stroke="var(--plane2)" stroke-width="16"/>${segs}</svg><div class="num">${pct('independent')}%<small>tự làm</small></div></div>
      <div class="hd-legend">${CM.map(([k, t, c]) => `<div><i style="background:${c}"></i><span>${t}</span><b>${cm[k]}</b><small>${pct(k)}%</small></div>`).join('')}<p class="muted" style="margin:4px 0 0;font-size:13px">Tổng ${ctot} bài đã xong, không tính bài có hướng dẫn trong bài học.</p></div></div>`;
  }
  $('#mastery').innerHTML = `<div class="scroll"><table><thead><tr><th>Level</th><th class="num">Bài học</th><th class="num">Về nhà: tự làm</th><th class="num">Có trợ giúp</th><th>Nhiệm vụ bắt buộc</th></tr></thead><tbody>${D.levels.filter(L => !L.upcoming).map(L => {
    const hw = levelEx(L.n).filter(isHW), k = keyOf(L.n);
    const ind = hw.filter(e => S.ex[e.id]?.status === 'done' && S.ex[e.id].mode === 'independent').length;
    const hel = hw.filter(e => S.ex[e.id]?.status === 'done' && S.ex[e.id].mode !== 'independent').length;
    const ks = !k ? '—' : exDone(k.id) ? (S.ex[k.id].mode === 'independent' ? '<span class="chip ok">Đạt</span>' : '<span class="chip warn">Có trợ giúp</span>') : '<span class="chip">Chưa</span>';
    return `<tr><td>${L.n} · ${esc(L.name)}</td><td class="num">${L.lessons.filter(lessonDone).length}/${L.lessons.length}</td><td class="num">${ind}/${hw.length}</td><td class="num">${hel}</td><td>${ks}</td></tr>`;
  }).join('')}</tbody></table></div>`;
  const hard = done.filter(([id, s]) => EX[id] && isHW(EX[id]) && s.mode !== 'independent').concat(Object.entries(S.ex).filter(([id, s]) => s.status !== 'done' && (s.quizWrong || s.hints))).filter(([id]) => EX[id]).slice(0, 10);
  $('#stuck').innerHTML = hard.length ? `<div class="list">${hard.map(([id]) => exRow(EX[id])).join('')}</div>` : '<p class="muted">Chưa có bài nào phải dùng trợ giúp.</p>';
  const notes = Object.entries(S.ex).filter(([id, s]) => EX[id] && s.note && (s.note.seen || s.note.cause || s.note.check));
  $('#notes').innerHTML = notes.length ? notes.map(([id, s]) => `<div class="card" style="margin-bottom:8px"><a href="#${hashFor(id)}"><b>${esc(id)} · ${esc(EX[id]?.title || '')}</b></a><p style="margin:6px 0 0;font-size:15px"><b>Thấy:</b> ${esc(s.note.seen || '—')}<br><b>Nguyên nhân:</b> ${esc(s.note.cause || '—')}<br><b>Kiểm tra lại:</b> ${esc(s.note.check || '—')}</p></div>`).join('') : '<p class="muted">Chưa có ghi chú. Mỗi bài có ô "Sổ tay lỗi" ở cột trái.</p>';
  const tests = Object.entries(S.tests).flatMap(([m, T]) => (T.attempts || []).filter(a => a.submitted).map(a => ({ m, a }))).sort((x, y) => y.a.started - x.a.started);
  $('#tests').innerHTML = tests.length ? `<div class="scroll"><table><thead><tr><th>Bài kiểm tra</th><th>Ngày làm</th><th>Điểm</th><th>Kết quả</th></tr></thead><tbody>${tests.map(({ m, a }) => `<tr><td>${m[0] === 'L' ? `<a href="#test-${m.slice(1)}">Level ${m.slice(1)}</a>` : `Tháng ${Number(m.slice(5))}/${m.slice(0, 4)}`}</td><td>${parseD(a.date).toLocaleDateString('vi-VN')}</td><td class="num">${a.score}/100</td><td>${a.passed ? '<span class="chip ok">Đạt</span>' : '<span class="chip bad">Chưa đạt</span>'}</td></tr>`).join('')}</tbody></table></div>` : `<p class="muted">${esc(testStatus().msg)}</p>`;
}

function timeRows() { // moi bai/bai hoc da tung bam gio
  const lastDay = o => Object.keys(o?.dsec || {}).sort().pop() || '';
  const rows = [];
  for (const [id, st] of Object.entries(S.ex)) if (EX[id] && st.timeSec >= 60) {
    const e = EX[id], done = st.status === 'done';
    rows.push({ href: '#' + hashFor(id), name: `${id} · ${e.title}`, kind: isDrill(e) ? 'Luyện' : isHW(e) ? 'Về nhà' : 'Có hướng dẫn', sec: done ? (st.doneSec ?? st.timeSec) : st.timeSec,
      days: done ? (st.doneDays ?? daysOn(st)) : daysOn(st), hints: st.hints || 0, sol: st.solViews || (st.solution ? 1 : 0), lesson: !!st.lessonOpen, last: lastDay(st), done, stuck: exStuck(id), why: stuckWhy(st, st.timeSec || 0, STUCK_EX) });
  }
  for (const [lid, o] of Object.entries(S.lt || {})) if (LS[lid] && o.sec >= 60)
    rows.push({ href: '#lesson-' + lid, name: LS[lid].title, kind: 'Bài học', sec: o.sec, days: daysOn(o), hints: null, sol: null, last: lastDay(o), done: lessonDone(lid), stuck: lessonStuck(lid), why: stuckWhy(o, o.sec, STUCK_LESSON) });
  return rows.sort((a, b) => b.sec - a.sec);
}
function timeTable(rows, showWhy) {
  const dd = s => s ? parseD(s).toLocaleDateString('vi-VN', { day: '2-digit', month: '2-digit' }) : '—';
  return `<div class="scroll"><table><thead><tr><th>Bài</th><th>Loại</th><th class="num">Thời gian học</th><th class="num">Số ngày</th><th class="num">Gợi ý</th><th class="num">Bài giải</th><th>Lần cuối</th>${showWhy ? '<th>Vì sao</th>' : ''}</tr></thead><tbody>${rows.map(r => `<tr><td><a href="${r.href}">${esc(r.name)}</a></td><td>${r.kind}</td><td class="num">${fmtLong(r.sec)}</td><td class="num">${r.days}</td><td class="num">${r.hints == null ? '—' : r.hints}${r.lesson ? ' +bài giảng' : ''}</td><td class="num">${r.sol == null ? '—' : r.sol}</td><td>${dd(r.last)}</td>${showWhy ? `<td>${esc(r.why)}</td>` : ''}</tr>`).join('')}</tbody></table></div>`;
}
function renderStuckNow() {
  const box = $('#stuck-now'); if (!box) return;
  const rows = timeRows(), stuck = rows.filter(r => r.stuck), top = rows.slice(0, 10);
  const rule = `Bài tập chưa xong mà đã học quá ${STUCK_EX / 60} phút, hoặc bài học chưa xong quá ${STUCK_LESSON / 3600} giờ, hoặc quay lại từ ${STUCK_DAYS} ngày khác nhau trở lên. Đồng hồ chỉ chạy khi bạn đang ở trang bài: chuyển tab là dừng, để yên 5 phút (15 phút nếu đang ở cửa sổ khác như Rider) cũng dừng.`;
  box.innerHTML = (stuck.length ? timeTable(stuck, true) : '<p class="muted" style="margin:0">Hiện không có bài nào đang kẹt.</p>')
    + `<p class="muted" style="font-size:13px;margin:10px 0 0">${rule}</p>`
    + (top.length ? `<details class="xtra"><summary>Tốn thời gian nhất (cả bài đã xong, tính tới lúc xong) · ${top.length} bài</summary>${timeTable(top, false)}</details>` : '');
}

/* ---------- Nhat ky loi sai ----------
   Moi lan so output sai (hoac chon sai trac nghiem) luu 1 muc vao S.ex[id].wl: d (ngay), t (gio), line/exp/act (dong lech),
   q=1 neu la trac nghiem (act = dap an da chon), code + out (code va output luc nop). Moi bai giu 20 muc gan nhat;
   chi 5 muc moi nhat giu code/output de kho dong bo khong phinh. Khong luu loi giai hay goi y. */
const WL_MAX = 20, WL_CODE = 5;
function logWrong(st, w) {
  const cut = (x, n) => String(x ?? '').slice(0, n);
  const o = { d: today(), t: new Date().toLocaleTimeString('vi-VN', { hour12: false }) };
  if (w.q) Object.assign(o, { q: 1, act: cut(w.act, 160) });
  else Object.assign(o, { line: w.line, exp: cut(w.exp, 160), act: cut(w.act, 160) });
  if (w.ls) o.ls = w.ls; // bai tong hop: dong lech thuoc phan cua bai hoc nao
  if (w.code) o.code = cut(w.code, 1500);
  if (w.out) o.out = cut(w.out, 800);
  const wl = (st.wl ||= []); wl.push(o);
  if (wl.length > WL_MAX) wl.splice(0, wl.length - WL_MAX);
  for (let i = 0; i < wl.length - WL_CODE; i++) { delete wl[i].code; delete wl[i].out; }
}
const errKind = w => w.q ? 'trac-nghiem' : KeHoach.loaiLoi(w.exp, w.act);
function errItem(id, w, showEx) {
  const T = KeHoach.LOAI_LOI[errKind(w)], e = EX[id];
  const what = w.q ? `Bạn chọn: <code>${esc(w.act)}</code>` : `Dòng ${esc(w.line)}: cần <code>${esc(w.exp)}</code>, bạn ra <code>${esc(w.act)}</code>`;
  const more = (w.code ? `<details class="xtra"><summary>Code đã nộp lúc đó</summary>${codeBlock(w.code, 'csharp')}</details>` : '') + (w.out ? `<details class="xtra"><summary>Output đã dán lúc đó</summary>${codeBlock(w.out, 'text')}</details>` : '');
  return `<div class="erritem"><div class="row" style="gap:8px;align-items:center"><b>${esc(w.t || '')}</b>${showEx && e ? `<a href="#${hashFor(id)}">${esc(id)} · ${esc(e.title)}</a>` : ''}<span class="chip">${esc(T?.ten || '')}</span>${w.ls && LS[w.ls] ? `<a class="chip warn" href="#lesson-${w.ls}" title="Bài tổng hợp: dòng lệch thuộc phần kiến thức của bài học này">Phần: ${esc(LS[w.ls].title)}</a>` : ''}</div><div style="font-size:14px;margin-top:4px">${what}</div>${more}</div>`;
}
function errsOf(ids) { // [{id, w}] moi nhat truoc
  const out = [];
  for (const id of ids) for (const w of S.ex[id]?.wl || []) out.push({ id, w });
  return out.sort((a, b) => (b.w.d + b.w.t).localeCompare(a.w.d + a.w.t));
}
function exErrPanel(e) {
  const L = errsOf([e.id]); if (!L.length) return '';
  const dd = s => parseD(s).toLocaleDateString('vi-VN', { weekday: 'short', day: '2-digit', month: '2-digit' });
  let last = '', html = '';
  for (const { id, w } of L) { if (w.d !== last) { last = w.d; html += `<h4 class="errday">${dd(w.d)}</h4>`; } html += errItem(id, w, false); }
  return `<div class="panel"><h3>Lỗi đã mắc ở bài này (${L.length})</h3><p class="muted" style="margin:0 0 8px;font-size:13.5px">Các lần so sai / chọn sai, mới nhất ở trên. Xem toàn bộ ở <a href="#errlog">Nhật ký lỗi</a>.</p>${html}</div>`;
}
function lessonErrBox(lid) {
  // bai tap cua bai hoc + bai luyen cua bai hoc; bai tong hop chi lay nhung lan sai o phan thuoc bai hoc nay
  const ids = Object.keys(S.ex).filter(id => EX[id] && !EX[id].mix && EX[id].lesson === lid);
  const L = errsOf(ids).concat(errsOf(Object.keys(S.ex).filter(id => EX[id]?.mix)).filter(x => x.w.ls === lid)).sort((a, b) => (b.w.d + b.w.t).localeCompare(a.w.d + a.w.t));
  if (!L.length) return '';
  const dd = s => parseD(s).toLocaleDateString('vi-VN', { day: '2-digit', month: '2-digit' });
  return `<details class="xtra" style="margin-top:20px"><summary>Lỗi đã mắc với kiến thức của bài học này (${L.length})</summary><p class="muted" style="font-size:13px;margin:0 0 8px">Gồm bài có hướng dẫn, bài về nhà, bài luyện của bài này, và phần thuộc bài này trong các bài tổng hợp.</p>${L.map(({ id, w }) => errItem(id, { ...w, t: `${dd(w.d)} ${w.t || ''}` }, true)).join('')}<div style="height:10px"></div></details>`;
}
let EL = { d: null, id: '', k: '', ls: '' };
const errLesson = x => x.w.ls || EX[x.id]?.lesson;
function renderErrLog() {
  const v = $('#v-errlog'); if (!v) return;
  if (!EL.d) EL.d = today();
  const all = errsOf(Object.keys(S.ex).filter(id => EX[id]));
  const byDay = {}; for (const x of all) (byDay[x.w.d] ||= []).push(x);
  const days = Object.keys(byDay).sort().reverse();
  const dd = s => parseD(s).toLocaleDateString('vi-VN', { weekday: 'long', day: '2-digit', month: '2-digit', year: 'numeric' });
  const sd = s => parseD(s).toLocaleDateString('vi-VN', { weekday: 'short', day: '2-digit', month: '2-digit' });
  const exIds = [...new Set(all.map(x => x.id))].sort((a, b) => a.localeCompare(b, undefined, { numeric: true }));
  const kinds = [...new Set(all.map(x => errKind(x.w)))];
  const lids = [...new Set(all.map(errLesson))].filter(l => LS[l]).sort((a, b) => D.lessons.findIndex(l => l.id === a) - D.lessons.findIndex(l => l.id === b));
  let L = EL.d === 'all' ? all : byDay[EL.d] || [];
  if (EL.id) L = L.filter(x => x.id === EL.id);
  if (EL.k) L = L.filter(x => errKind(x.w) === EL.k);
  if (EL.ls) L = L.filter(x => errLesson(x) === EL.ls);
  let last = '', list = '';
  for (const { id, w } of L) { if (EL.d === 'all' && w.d !== last) { last = w.d; list += `<h4 class="errday">${sd(w.d)}</h4>`; } list += errItem(id, w, true); }
  const nEx = new Set(L.map(x => x.id)).size;
  const title = EL.d === 'all' ? 'Tất cả các ngày' : EL.d === today() ? `Hôm nay · ${dd(EL.d)}` : dd(EL.d);
  v.innerHTML = `<div class="pagehead"><div><h1>Nhật ký lỗi</h1><p class="muted">Mỗi lần so output sai hoặc chọn sai trắc nghiệm được ghi lại ở đây, kèm code bạn nộp lúc đó.</p></div></div>
  <div class="sec"><div class="row" style="gap:8px;align-items:center;flex-wrap:wrap">
    <button class="btn small ghost" data-eld="-1" aria-label="Ngày trước">←</button>
    <input type="date" class="in" id="el-date" value="${EL.d === 'all' ? '' : EL.d}" max="${today()}" style="width:auto">
    <button class="btn small ghost" data-eld="1" aria-label="Ngày sau" ${EL.d === today() ? 'disabled' : ''}>→</button>
    <button class="btn small ${EL.d === today() ? '' : 'ghost'}" data-eld-set="${today()}">Hôm nay</button>
    <button class="btn small ${EL.d === 'all' ? '' : 'ghost'}" data-eld-set="all">Tất cả ngày</button>
    <select class="in" id="el-ex" style="width:auto"><option value="">Mọi bài</option>${exIds.map(id => `<option value="${esc(id)}" ${EL.id === id ? 'selected' : ''}>${esc(id)} · ${esc(EX[id].title)}</option>`).join('')}</select>
    <select class="in" id="el-ls" style="width:auto"><option value="">Mọi bài học</option>${lids.map(l => `<option value="${l}" ${EL.ls === l ? 'selected' : ''}>${esc(LS[l].title)}</option>`).join('')}</select>
    <select class="in" id="el-k" style="width:auto"><option value="">Mọi loại lỗi</option>${kinds.map(k => `<option value="${k}" ${EL.k === k ? 'selected' : ''}>${esc(KeHoach.LOAI_LOI[k].ten)}</option>`).join('')}</select>
  </div>
  ${days.length ? `<div class="row" style="gap:6px;margin-top:10px;flex-wrap:wrap">${days.slice(0, 14).map(d => `<button class="chip errdaychip${EL.d === d ? ' on' : ''}" data-eld-set="${d}">${sd(d)} · ${byDay[d].length}</button>`).join('')}</div>` : ''}</div>
  <div class="sec"><h2>${esc(title)}</h2>${L.length ? `<p style="margin:0 0 8px"><b>${L.length} lần sai</b> ở ${nEx} bài.</p>${list}` : `<p class="muted" style="margin:0">${all.length ? 'Không có lỗi nào khớp với ngày / bộ lọc này.' : 'Chưa có lỗi nào được ghi.'}</p>`}</div>
  <p class="muted" style="font-size:13px">Mỗi bài giữ 20 lần sai gần nhất; 5 lần mới nhất giữ cả code và output. Lần sai từ trước bản cập nhật này chưa có code. Không tính ô output trống hay so lại y nguyên output cũ. Sai không bị trừ điểm.</p>`;
}
/* ---------- Lop Unity (data/lich-unity.json) ----------
   Moi gio cua lop tinh theo gio Viet Nam (Asia/Ho_Chi_Minh), khong theo gio may. */
const VN_TZ = 'Asia/Ho_Chi_Minh';
function vnNow(t = new Date()) { // { d: 'YYYY-MM-DD', m: so phut tu 0h } theo gio Viet Nam
  const p = Object.fromEntries(new Intl.DateTimeFormat('en-CA', { timeZone: VN_TZ, year: 'numeric', month: '2-digit', day: '2-digit', hour: '2-digit', minute: '2-digit', hourCycle: 'h23' }).formatToParts(t).map(x => [x.type, x.value]));
  return { d: `${p.year}-${p.month}-${p.day}`, m: Number(p.hour) * 60 + Number(p.minute) };
}
const hm2m = s => { const [h, m] = String(s || '0:0').split(':').map(Number); return h * 60 + (m || 0); };
const MOC_UNITY = { 'kiem-tra-giua-khoa': 'Kiểm tra giữa khóa', 'bao-ve-du-an': 'Bảo vệ dự án' };
const MOC_CHUAN_BI = { 'kiem-tra-giua-khoa': 'ôn lại kiến thức Phần 1 đến Phần 4 trước buổi kiểm tra giữa khóa', 'bao-ve-du-an': 'hoàn thiện game Match-3 RPG và chuẩn bị phần trình bày bảo vệ dự án' };
function uState() {
  const L = D.lichUnity; if (!L) return null;
  const v = vnNow(), vao = hm2m(L.gio_vao_lop || '19:15'), bd = hm2m(L.gio_bat_dau), kt = hm2m(L.gio_ket_thuc);
  const over = b => b.ngay < v.d || (b.ngay === v.d && v.m >= kt); // buoi da qua = da het gio hoc
  const hom = L.buoi.find(b => b.ngay === v.d) || null;
  const phase = !hom ? null : v.m < vao ? 'truoc' : v.m < bd ? 'gap' : v.m < kt ? 'dang' : 'xong';
  const nghi = (L.nghi || []).find(n => v.d >= n.tu && v.d <= n.den) || null;
  const mai = addDays(v.d, 1), truocMoc = L.buoi.find(b => b.moc && b.ngay === mai) || null;
  return { L, v, vao, bd, kt, hom, phase, nghi, truocMoc, hot: phase === 'gap' || phase === 'dang',
    passed: L.buoi.filter(over).length, next: L.buoi.find(b => !over(b)) || null, tot: L.buoi.length };
}
const uDate = (s, long) => parseD(s).toLocaleDateString('vi-VN', long ? { weekday: 'long', day: '2-digit', month: '2-digit', year: 'numeric' } : { weekday: 'short', day: '2-digit', month: '2-digit' });
const uMoc = (L, b) => b.moc ? `<span class="chip moc${b.moc === 'bao-ve-du-an' ? ' bv' : ''}">${esc(MOC_UNITY[b.moc] || L.moc?.[b.moc] || b.moc)}</span>` : '';
const uJoin = u => u.L.meet_url ? `<a class="btn small ${u.hot ? '' : 'ghost mo'}" href="${esc(u.L.meet_url)}" target="_blank" rel="noopener" title="${u.hot ? 'Vào Google Meet của lớp' : 'Nút sáng lên từ ' + esc(u.L.gio_vao_lop || '19:15') + ' đến ' + esc(u.L.gio_ket_thuc) + ' ngày có lớp'}">Vào lớp</a>` : '';
const uTen = b => b.ten || b.ten_bai; // ten co dau de hien; ten_bai khong dau dung cho lich va tin nhan
const uSoan = b => !!D.unity?.[uId(b.buoi)]?.soan;
const uNotiOn = () => localStorage.getItem('unityNotify') === '1' && 'Notification' in window && Notification.permission === 'granted';
const uNotiBtn = () => !('Notification' in window) ? '' : uNotiOn() ? `<button class="btn small ghost" data-unoti-off>Tắt nhắc lớp</button>`
  : `<button class="btn small ghost" data-unoti title="Thông báo trên máy lúc 19:15 ngày có lớp, khi tab dashboard đang mở">Bật nhắc lớp</button>`;
function unityBanner() {
  const el = $('#unity-banner'); if (!el) return;
  const u = uState(); if (!u) { el.innerHTML = ''; return; }
  if (localStorage.getItem('unityBannerOff') === u.v.d) { el.innerHTML = ''; return; }
  const h = u.hom, lines = []; // gio vao lop da nam o the lon dau trang, o day chi con tuan nghi va hai buoi dac biet
  if (!h && u.nghi) lines.push(`<b>Lớp Unity nghỉ, học lại ${esc(uDate(u.nghi.hoc_lai).replace(/^Th\S* (\d)/, 'thứ $1').replace(/,/, ''))}</b>`);
  if (h?.moc && u.phase !== 'xong') lines.push(`Hôm nay là buổi ${esc(MOC_UNITY[h.moc])}.`);
  if (u.truocMoc) lines.push(`Ngày mai (buổi ${u.truocMoc.buoi}) là ${esc(MOC_UNITY[u.truocMoc.moc])}: nhớ ${esc(MOC_CHUAN_BI[u.truocMoc.moc])}.`);
  if (!lines.length) { el.innerHTML = ''; return; }
  el.innerHTML = `<div class="ubanner" role="status"><div class="ub-txt">${lines.map(x => `<div>${x}</div>`).join('')}</div><div class="ub-act"><button class="ub-x" data-ub-close aria-label="Đóng thông báo tới hết hôm nay" title="Ẩn tới hết hôm nay">×</button></div></div>`;
}
function unityTick() { // goi moi 30 giay: cap nhat trang Hom nay cua Unity va gui thong bao 19:15
  const u = uState(); if (!u) return;
  const h = curHash();
  if (h === 'u-homnay') uHomNay();
  if (h === 'unity') renderUnity();
  if (u.hom && u.phase === 'gap' && uNotiOn() && localStorage.getItem('unityNotified') !== u.v.d) {
    localStorage.setItem('unityNotified', u.v.d);
    try {
      const n = new Notification(`Lớp Unity bắt đầu lúc ${u.L.gio_bat_dau} - Buổi ${u.hom.buoi}: ${u.hom.ten_bai}`, { body: 'Bấm để mở Google Meet của lớp.', tag: 'unity-' + u.v.d });
      n.onclick = () => { window.open(u.L.meet_url, '_blank', 'noopener'); n.close(); };
    } catch (e) { /* trinh duyet khong cho tao Notification truc tiep */ }
  }
}
async function unityNotiToggle(on) {
  if (!on) { localStorage.removeItem('unityNotify'); toast('Đã tắt nhắc lớp trên máy này'); }
  else {
    const p = await Notification.requestPermission();
    if (p === 'granted') { localStorage.setItem('unityNotify', '1'); toast('Đã bật nhắc lớp: thông báo lúc 19:15 ngày có lớp, khi tab dashboard đang mở'); }
    else toast('Trình duyệt chưa cho phép thông báo. Bật lại trong cài đặt trang của trình duyệt.');
  }
  if ((location.hash || '').slice(1) === 'unity') renderUnity();
}
function renderUnity() {
  const v = $('#v-unity'); if (!v) return;
  const u = uState();
  if (!u) { v.innerHTML = '<div class="pagehead"><div><h1>Lịch Unity</h1></div></div><div class="notice warn">Không tải được lịch lớp (data/lich-unity.json).</div>'; return; }
  const { L, passed, next, tot } = u;
  const brk = (L.nghi || [])[0];
  const parts = [...new Set(L.buoi.map(b => b.phan))];
  const over = b => b.ngay < u.v.d || (b.ngay === u.v.d && u.v.m >= u.kt);
  const row = b => {
    const isNow = b.ngay === u.v.d;
    const cls = isNow ? 'now' : over(b) ? 'past' : next && b.buoi === next.buoi ? 'ketiep' : '';
    return `<tr class="${cls}"><td class="n">${pad(b.buoi)}</td><td class="d">${esc(uDate(b.ngay))}</td><td><a href="#unity-${b.buoi}">${esc(uTen(b))}</a> ${uSoan(b) ? '<span class="chip ok">Có bài học</span> ' : ''}${uMoc(L, b)}${isNow ? ' <span class="chip ok">Hôm nay</span>' : ''}</td></tr>`;
  };
  const brkRow = brk ? `<tr class="brk"><td colspan="3">Nghỉ từ ${esc(uDate(brk.tu))} đến ${esc(uDate(brk.den))}, học lại ${esc(uDate(brk.hoc_lai))}</td></tr>` : '';
  const tbl = p => { const bs = L.buoi.filter(b => b.phan === p); let h = '';
    for (const b of bs) { if (brk && b.ngay > brk.den && bs.some(x => x.ngay < brk.tu) && !h.includes('class="brk"')) h += brkRow; h += row(b); }
    const dn = bs.filter(over).length;
    return `<div class="uphan"><h2>Phần ${p} <span>Buổi ${bs[0].buoi}–${bs[bs.length - 1].buoi} · ${dn}/${bs.length} buổi đã qua</span></h2><div class="scroll"><table class="utbl"><thead><tr><th>Buổi</th><th>Ngày</th><th>Nội dung</th></tr></thead><tbody>${h}</tbody></table></div></div>`; };
  const info = [['Lớp', L.lop], ['Giờ học', `${(L.thu_hoc || []).map(d => 'Thứ ' + (d + 1)).join(', ')} · ${L.gio_bat_dau}–${L.gio_ket_thuc}`], ['Hình thức', L.hinh_thuc], ['Giảng viên', L.giang_vien], ['Dự án cuối khóa', L.du_an_cuoi_khoa], ['Đã qua', `${passed}/${tot} buổi`]];
  v.innerHTML = `<div class="pagehead"><div><h1>Lịch lớp</h1><p class="muted">${esc(L.to_chuc)} · ${esc(L.khoa)} · ${esc(uDate(L.tu_ngay))} – ${esc(uDate(L.den_ngay))}</p></div><div class="row" style="gap:8px">${uNotiBtn()}${uJoin(u)}</div></div>
  <div class="uinfo">${info.map(([a, b]) => `<div><span>${a}</span><b>${esc(b)}</b></div>`).join('')}</div>
  ${next ? `<div class="notice" style="margin-top:12px">Buổi kế tiếp: <b>buổi ${next.buoi} · ${esc(uTen(next))}</b>, ${esc(uDate(next.ngay, true))} lúc ${esc(L.gio_bat_dau)}. <a href="#unity-${next.buoi}">Mở bài học →</a></div>` : ''}
  <p class="muted" style="font-size:14px;margin:8px 0 0">${brk ? `Tuần nghỉ: ${esc(uDate(brk.tu))} – ${esc(uDate(brk.den))}, học lại ${esc(uDate(brk.hoc_lai))}. ` : ''}Ngày có lớp, kế hoạch C# chỉ xếp tối đa ${KeHoach.TOI_DA_NGAY_LOP} việc ôn tập, không học bài mới. Nút "Vào lớp" sáng lên từ ${esc(L.gio_vao_lop || '19:15')} đến ${esc(L.gio_ket_thuc)} ngày có lớp (giờ Việt Nam).</p>
  ${parts.map(tbl).join('')}`;
}
/* ---------- Trang bai hoc Unity (#unity-N, data/unity-lessons.json tu tools/build_unity.py) ----------
   Tien do nam trong S.lt.uNN: done {ma buoc/bai: ngay}, note (ghi chu), ask (cho chua hieu). Khong bam gio hoc. */
const UL = { n: 0, tab: 'bai', q: {} };
const uId = n => 'u' + pad(n);
const UTABS = [['bai', 'Bài học'], ['on', 'Ôn C#'], ['note', 'Ghi chú'], ['video', 'Video buổi học'], ['nha', 'Bài về nhà']];
const uCheck = (uid, id, nhan = 'Xong') => `<label class="uchk"><input type="checkbox" data-udone="${uid}:${esc(id)}"${S.lt[uid]?.done?.[id] ? ' checked' : ''}> ${nhan}</label>`;
const uStep = (uid, x, i) => `<div class="ustep${S.lt[uid]?.done?.[x.id] ? ' done' : ''}"><div class="ustep-h"><span class="n" aria-hidden="true">${i + 1}</span><h3>${inline(x.ten)}</h3>${uCheck(uid, x.id)}</div><div class="md">${md(x.md)}</div></div>`;
const uTask = (uid, x, i) => `<div class="ustep${S.lt[uid]?.done?.[x.id] ? ' done' : ''}"><div class="ustep-h"><span class="n" aria-hidden="true">${i + 1}</span><h3>${inline(x.ten)} <small title="Độ khó">${stars(x.sao)}</small>${x.game ? ` <a class="chip gchip" href="#u-game-${x.game}">Việc trong game</a>` : ''}</h3>${uCheck(uid, x.id)}</div><div class="md">${md(x.md)}${x.goi_y.map((g, j) => `<details><summary>Gợi ý ${x.goi_y.length > 1 ? j + 1 : ''}</summary><div>${md(g)}</div></details>`).join('')}${x.giai ? `<details><summary>Bài giải</summary><div>${md(x.giai)}</div></details>` : ''}</div></div>`;
/* Tab On C#: on nhanh dung phan C# sap dung trong buoi (l.onc tu tools/bai_giang_unity/on_uNN.md). Cau tra loi trac nghiem chi nho tam trong UL.q. */
function uOnC(uid, c) {
  const q = UL.q[uid] ||= {}, dung = c.hoi.filter((h, i) => q[i]?.includes(h.dung)).length;
  return `<div class="notice"><b>Khoảng ${c.phut} phút.</b> ${inline(c.toinay)} <span class="muted">Soạn theo tên buổi trong lịch, chưa dựa trên tài liệu của thầy.</span></div>
    ${c.y.map((y, i) => `<section class="usec"><h2 id="u-on${i}">${i + 1}. ${inline(y.ten)}</h2><div class="md">${md(y.md)}</div></section>`).join('')}
    <section class="usec"><h2 id="u-onhoi">Kiểm tra nhanh</h2><p class="muted" aria-live="polite">${dung ? `Đúng ${dung}/${c.hoi.length} câu.` : 'Bấm vào đáp án bạn chọn. Sai thì chọn lại, không tính điểm.'}</p>${c.hoi.map((h, i) => { const ch = q[i] || [], ok = ch.includes(h.dung);
      return `<div class="ustep${ok ? ' done' : ''}"><div class="md"><b>Câu ${i + 1}.</b> ${md(h.md)}</div><div class="opts">${h.chon.map((t, j) => `<button type="button" class="opt ${ch.includes(j) ? (j === h.dung ? 'right' : 'wrong') : ''}" data-uhoi="${i}:${j}" ${ok || ch.includes(j) ? 'disabled' : ''}>${inline(t)}</button>`).join('')}</div>${ok ? `<div class="md">${md(h.vi_sao)}</div>` : ch.length ? '<p class="muted" style="margin:10px 0 0">Chưa đúng, thử đáp án khác.</p>' : ''}</div>`; }).join('')}</section>
    <section class="usec"><h2 id="u-onlam">Làm nhanh trong Rider</h2><div class="ustep"><h3>${inline(c.lam.ten)}</h3><div class="md">${md(c.lam.md)}${c.lam.goi_y.map((g, j) => `<details><summary>Gợi ý ${c.lam.goi_y.length > 1 ? j + 1 : ''}</summary><div>${md(g)}</div></details>`).join('')}<details><summary>Bài giải</summary><div>${md(c.lam.giai)}</div></details></div></div></section>
    <div class="ustep udoc${S.lt[uid]?.done?.on ? ' done' : ''}"><b>Ôn xong phần này?</b>${uCheck(uid, 'on', 'Đã ôn xong')}</div>`;
}
function uProgress() {
  const l = D.unity[uId(UL.n)] || {}, done = S.lt[uId(UL.n)]?.done || {}, el = $('#u-prog'); if (!el) return;
  const all = uItems(l), k = all.filter(x => done[x.id]).length;
  el.innerHTML = `<div class="lmini" style="margin-top:0"><span>Bước và bài đã xong</span><b>${k}/${all.length}</b></div><div class="bar"><i style="width:${all.length ? Math.round(k / all.length * 100) : 0}%"></i></div>`;
}
function renderULesson(n, go) {
  const v = $('#v-ulesson'), L = D.lichUnity, b = L?.buoi.find(x => x.buoi === n);
  if (!b) { v.innerHTML = '<p>Không tìm thấy buổi học này.</p><p><a href="#u-buoi">← Buổi học</a></p>'; return; }
  const l = D.unity[uId(n)] || {};
  if (UL.n !== n) { UL.n = n; UL.tab = l.onc && !l.soan ? 'on' : 'bai'; }
  if (go) { UL.tab = UTABS.some(([k]) => k === go) ? go : l.ve_nha?.some(x => x.id === go) ? 'nha' : 'bai'; history.replaceState(null, '', '#unity-' + n); }
  const o = S.lt[uId(n)] || {}, u = uState(), qua = b.ngay < u.v.d || (b.ngay === u.v.d && u.v.m >= u.kt);
  const prev = L.buoi.find(x => x.buoi === n - 1), next = L.buoi.find(x => x.buoi === n + 1);
  const sec = (id, t, body, cls = '') => body ? `<section class="usec ${cls}"><h2 id="${id}">${t}</h2>${body}</section>` : '';
  const cho = (t, s) => `<div class="novid"><b>${t}</b><span>${s}</span></div>`;
  const m3 = DuAnLop.cuaBuoi(n), gv = gViec().filter(x => x.buoi === n && !gBai().some(g => g.game === x.id)), game = sec('u-apdung', 'Áp dụng vào game của bạn', gv.length && `<p class="muted">Việc trong <a href="#u-game">${esc(D.game.ten)}</a> dùng tới kiến thức buổi này.</p>${gv.map(x => gThe(x, true)).join('')}`) + sec('u-m3', 'Dự án Match-3 của lớp', m3.length && `<p class="muted">Việc nên làm cho <a href="#u-match3">dự án cuối khóa</a> sau buổi này.</p>${m3.map(x => DuAnLop.the(x, true)).join('')}`);
  let main;
  if (UL.tab === 'note') main = `<label class="f" for="u-note" style="margin-top:0">Ghi chú của bạn cho buổi ${n}</label><textarea class="in" id="u-note" data-unote="note" style="min-height:320px" placeholder="Ghi lại điều thầy nhấn mạnh, tên cửa sổ, phím tắt, chỗ cần xem lại...">${esc(o.note || '')}</textarea><p class="muted" style="font-size:13.5px">Tự lưu khi gõ và tự đồng bộ sang máy khác.</p>`;
  else if (UL.tab === 'video') main = l.video ? videoHTML(l.video) : cho('Chưa có video buổi này', 'Khi có video buổi học, video và các mốc thời gian sẽ hiện ở đây.');
  else if (UL.tab === 'on') main = l.onc ? uOnC(uId(n), l.onc) : cho('Chưa có phần ôn C# cho buổi này', 'Phần ôn được soạn từ buổi 3 trở đi.');
  else if (UL.tab === 'nha') main = l.ve_nha?.length ? `<p class="muted" style="margin-top:0">Làm thẳng trong project game <b>ZombieTown</b> của bạn, không phải bài thầy giao. Tự làm trước, rồi mới mở gợi ý và bài giải để đối chiếu.</p>${l.ve_nha.map((x, i) => uTask(uId(n), x, i)).join('')}` : cho('Chưa có bài về nhà', 'Bài về nhà sẽ được soạn cùng nội dung bài học.');
  else if (!l.soan) main = cho('Nội dung buổi này sẽ được soạn sau', `Bài học được soạn dần theo lịch lớp. Trong lúc chờ, bạn vẫn ghi chú được${l.on?.length ? ' và ôn trước các bài C# liên quan' : ''}.`) + (l.onc ? `<p style="text-align:center"><button type="button" class="btn small" data-utab="on">Ôn C# ${l.onc.phut} phút cho buổi này</button></p>` : '') + game;
  else main = `${l.nguon ? `<div class="notice">${inline(l.nguon)}</div>` : ''}
    ${sec('u-hieu', 'Hiểu ý chính', `<div class="md">${md(l.hieu)}</div><div class="ustep udoc${o.done?.doc ? ' done' : ''}"><b>Đọc xong phần này?</b>${uCheck(uId(n), 'doc', 'Đã đọc xong')}</div>`, 'u-hieu')}
    ${sec('u-lam', 'Làm theo trong Unity', l.buoc?.length && `<p class="muted">Làm lần lượt từng bước, xong bước nào đánh dấu bước đó.</p>${l.buoc.map((x, i) => uStep(uId(n), x, i)).join('')}`)}
    ${sec('u-code', 'Code mẫu', l.code && `<div class="md">${md(l.code)}</div>`)}
    ${sec('u-tulam', 'Tự làm', l.tu_lam?.length && `<p class="muted">Làm thẳng trong project game <b>ZombieTown</b> của bạn. Tự làm trước, đối chiếu với bài giải rồi đánh dấu.</p>${l.tu_lam.map((x, i) => uTask(uId(n), x, i)).join('')}`)}
    ${game}
    ${sec('u-loi', 'Lỗi hay gặp', l.loi && `<div class="md">${md(l.loi)}</div>`)}
    ${sec('u-kt', 'Tự kiểm tra', l.kiem_tra && `<div class="md">${md(l.kiem_tra)}</div>`)}`;
  const loi = [...(l.loi || '').matchAll(/^### (.*)$/gm)].map(m => m[1]);
  const side = `${uItems(l).length ? '<div class="lcard" id="u-prog"></div>' : ''}
    ${l.on?.length ? `<div class="lcard"><h3>C# cần ôn</h3><ul class="lvl">${l.on.map(id => `<li><a href="#lesson-${id}"><span class="dot${lessonDone(id) ? ' ok' : ''}" aria-hidden="true">${lessonDone(id) ? '✓' : ''}</span>${esc(LS[id]?.title || id)}</a></li>`).join('')}</ul></div>` : ''}
    ${loi.length ? `<div class="lcard"><h3>Lỗi hay gặp</h3><div class="toc" id="u-loilist">${loi.map((t, i) => `<button type="button" data-uloi="${i}">${esc(t.replace(/`/g, ''))}</button>`).join('')}</div></div>` : ''}
    <div class="lcard"><h3><label for="u-ask">Chỗ chưa hiểu</label></h3><textarea class="in" id="u-ask" data-unote="ask" placeholder="Ghi câu hỏi để hỏi thầy hoặc tra lại sau">${esc(o.ask || '')}</textarea></div>
    ${(l.soan && UL.tab === 'bai') || (l.onc && UL.tab === 'on') ? '<div class="lcard utoc" id="ls-tocbox"><h3>Trong bài này</h3><nav class="toc" id="ls-toc"></nav></div>' : ''}`;
  v.innerHTML = `<a class="crumb" href="#u-buoi">← Buổi học</a>
  <div class="uhead"><div class="row" style="gap:8px"><span class="chip key">Phần ${b.phan}</span><span class="chip">Buổi ${n}/${L.so_buoi}</span><span class="chip">${esc(uDate(b.ngay, true))} · ${esc(L.gio_bat_dau)}–${esc(L.gio_ket_thuc)}</span>${uMoc(L, b)}<span class="chip${qua ? ' ok' : ''}">${b.ngay === u.v.d && !qua ? 'Hôm nay' : qua ? 'Đã học trên lớp' : 'Chưa học'}</span><span class="timer ls-timer" title="Thời gian học thật trên trang buổi này">${fmtT(uSec(uId(n)))}</span></div>
  <h1>${esc(uTen(b))}</h1>${l.tomtat ? `<p class="muted">${inline(l.tomtat)}</p>` : ''}</div>
  <div class="utabs" role="tablist" aria-label="Nội dung buổi học">${UTABS.map(([k, t]) => `<button type="button" role="tab" aria-selected="${UL.tab === k}" data-utab="${k}">${t}</button>`).join('')}</div>
  <div class="ugrid"><div class="umain" role="tabpanel">${main}
    <div class="lnav" style="margin-top:32px">${prev ? `<a class="btn small ghost" href="#unity-${n - 1}">← Buổi ${n - 1}</a>` : '<span></span>'}${next ? `<a class="btn small ghost" href="#unity-${n + 1}">Buổi ${n + 1} →</a>` : ''}</div></div>
  <aside class="uside" aria-label="Thông tin thêm của buổi học">${side}</aside></div>`;
  uProgress();
  buildToc(v, '.umain .usec > h2, .umain .u-hieu .md > h3');
  $$('[data-uloi]', v).forEach(x => x.onclick = () => { if (UL.tab !== 'bai') { UL.tab = 'bai'; renderULesson(n); } $$('#u-loi + .md > h3', v)[+x.dataset.uloi]?.scrollIntoView({ behavior: 'smooth', block: 'start' }); });
  if (go) requestAnimationFrame(() => $(`[data-udone="${uId(n)}:${go}"]`, v)?.closest('.ustep').scrollIntoView({ block: 'start' }));
}
/* ---------- Cac trang rieng cua khoa Unity (#u-..., cung bo cuc voi cac trang C#) ---------- */
const uItems = l => [...(l?.onc ? [{ id: 'on', ten: `Ôn C# trước buổi học (${l.onc.phut} phút)`, loai: 'Ôn C#' }] : []), ...(l?.soan ? [{ id: 'doc', ten: 'Đọc phần Hiểu ý chính', loai: 'Đọc' }, ...['buoc', 'tu_lam', 've_nha'].flatMap((k, i) => (l[k] || []).map(x => ({ id: x.id, ten: x.ten, loai: ['Làm theo', 'Tự làm', 'Về nhà'][i] })))] : [])];
const uSec = uid => Object.values(S.lt[uid]?.tg || {}).reduce((a, b) => a + b, 0);
const uXong = (b, l = D.unity[uId(b.buoi)]) => { const m = S.lt[uId(b.buoi)]?.done || {}, all = uItems(l); return { all: all.length, k: all.filter(x => m[x.id]).length, con: all.filter(x => !m[x.id]) }; };
const uQua = (u, b) => b.ngay < u.v.d || (b.ngay === u.v.d && u.v.m >= u.kt);
const uNgay = d => { let sec = 0, viec = 0; for (const k of [...D.lichUnity.buoi.map(b => uId(b.buoi)), 'ugame', 'um3', 'uedit']) { const o = S.lt[k]; if (!o) continue; sec += o.tg?.[d] || 0; viec += Object.values(o.done || {}).filter(x => x === d).length; } return { sec, viec }; };
const uHead = (t, s, r = '') => `<div class="pagehead"><div><h1>${t}</h1><p class="muted">${s}</p></div>${r}</div>`;
const uKpis = a => `<div class="kpis">${a.map(([b, t]) => `<div class="kpi"><b>${b}</b><span>${t}</span></div>`).join('')}</div>`;
const uPhut = s => s >= 3600 ? fmtLong(s) : `${Math.floor(s / 60)} phút`;
const DNGAY = ['T2', 'T3', 'T4', 'T5', 'T6', 'T7', 'CN'];
const uTuan = () => { const dow = (new Date().getDay() + 6) % 7; return DNGAY.map((_, i) => addDays(today(), i - dow)); };
function uBieuDo(days) {
  const n = days.map(uNgay), m = n.map(x => Math.floor(x.sec / 60)), mx = Math.max(30, ...m);
  return `<div class="wkchart"><div class="bars" role="img" aria-label="Số phút học Unity mỗi ngày: ${m.map((x, i) => DNGAY[i] + ' ' + x).join(', ')}">${m.map((x, i) => `<div class="${days[i] === today() ? 'now' : ''}" title="${uDate(days[i])}: ${x} phút"><span class="tr"><i style="height:${Math.round(x / mx * 100)}%"></i></span><span>${DNGAY[i]}</span></div>`).join('')}</div>
    <div class="wkst"><div><span>Học trong tuần</span><b>${uPhut(n.reduce((a, x) => a + x.sec, 0))}</b></div><div><span>Việc đã xong</span><b>${n.reduce((a, x) => a + x.viec, 0)}</b></div><div><span>Ngày có học</span><b>${n.filter(x => x.sec >= 60 || x.viec).length}/7</b></div></div></div>`;
}
/* Viec nen lam: hom nay hoac ngay mai co lop thi truoc het la on C# va doc bai cua buoi do, roi viec con do cua cac buoi da hoc (moi nhat truoc).
   Lop con xa thi lam not viec cua buoi da hoc truoc, de phan on C# gan buoi hoc. Cuoi cung la lam truoc buoi sau. */
function uViec(u) {
  const out = [], them = (b, x, con) => out.push({ b, x, con });
  const nx = u.next, kn = nx && uXong(nx);
  const dau = kn ? kn.con.filter(x => x.id === 'on' || x.id === 'doc') : [];
  const gan = nx && nx.ngay <= addDays(u.v.d, 1);
  if (gan) for (const x of dau) them(nx, x, 1);
  for (const b of u.L.buoi.filter(b => uQua(u, b)).reverse()) { const { con } = uXong(b), co = new Set(); for (const x of con) if (x.id !== 'on' && !co.has(x.loai)) { co.add(x.loai); them(b, x, con.filter(y => y.loai === x.loai).length); } }
  if (!gan) for (const x of dau) them(nx, x, 1);
  if (kn?.con.length && !dau.length) them(nx, kn.con[0], kn.con.length);
  return out.slice(0, 4);
}
function uItem({ b, x, con }, dn) {
  return `<a class="item${dn ? ' done' : ''}" href="#unity-${b.buoi}-${x.id}"><span class="tag">B${pad(b.buoi)}</span><span><span class="t">${inline(x.ten)}</span><br><span class="s">${esc(x.loai)} · ${esc(uTen(b))}</span></span><span class="chip${dn ? ' ok' : ''}">${dn ? 'Xong' : con > 1 ? `Còn ${con} việc` : 'Chưa làm'}</span></a>`;
}
function uTruoc(u, vn, k) { // the "Lam viec nay truoc": tu gio vao lop toi het gio hoc thi la nut vao lop
  const L = u.L, h = u.hom, meet = L.meet_url;
  if (h && u.hot) return { lbl: u.phase === 'gap' ? `Lớp bắt đầu sau ${u.bd - u.v.m} phút` : 'Lớp đang học', phai: `${esc(L.gio_bat_dau)}–${esc(L.gio_ket_thuc)}`, ten: `Buổi ${h.buoi}: ${esc(uTen(h))}`,
    sub: 'Mở trang bài học bên cạnh cửa sổ lớp để theo dõi và ghi chú.', href: meet || `#unity-${h.buoi}`, nut: meet ? 'Vào lớp' : 'Mở bài học', phu: meet ? `<a class="btn ghost" href="#unity-${h.buoi}">Mở bài học</a>` : '' };
  if (!vn) return { xong: 1, lbl: 'Hôm nay', ten: 'Đã làm hết phần đã soạn', sub: 'Nội dung buổi sau sẽ được thêm dần theo lịch lớp.' };
  const { b, x, con } = vn, muc = x.id === 'on' ? '' : ` · ${esc(x.loai)}`;
  return { lbl: k ? 'Làm việc này trước' : 'Bắt đầu từ đây', phai: h && u.phase === 'truoc' ? `Tối nay ${esc(L.gio_bat_dau)} có lớp` : '', ten: inline(x.ten),
    sub: `Buổi ${b.buoi}${muc} · ${esc(uTen(b))}${con > 1 ? ` · còn ${con} việc cùng loại` : ''}`, href: `#unity-${b.buoi}-${x.id}`, nut: 'Bắt đầu' };
}
function uCanh(b) { // canh game cuoi buoi, lay tu khung :::canh dau tien cua bai hoc (hinh sau khi lam xong)
  const m = (D.unity[uId(b.buoi)]?.hieu || '').match(/^:::canh .*\n(?:NHAN:.*\n)?([\s\S]*?)^:::/m), svg = m?.[1].split(/^---$/m)[1]?.trim();
  if (!svg?.startsWith('<svg')) return '';
  return `<div class="con canhg" aria-hidden="true"><div class="con-h">Cảnh game<span>Buổi ${b.buoi}</span></div>${svg.replace(/(\bid="|url\(#|href="#)/g, '$1hn-')}</div>`; // doi ma id de khong trung voi hinh trong trang bai hoc
}
function uHomNay() {
  const v = $('#v-upage'), u = uState(); if (!u) { v.innerHTML = uHead('Hôm nay', 'Không tải được lịch lớp.'); return; }
  const { L, next: nx } = u, phut = nx ? daysBetween(u.v.d, nx.ngay) * 1440 + u.bd - u.v.m : 0;
  const con = phut >= 1440 ? `${Math.floor(phut / 1440)} ngày ${Math.floor(phut % 1440 / 60)} giờ` : `${Math.floor(phut / 60)} giờ ${pad(phut % 60)} phút`;
  const on = D.unity[uId(nx?.buoi)]?.on || [], khi = !nx ? '' : nx.ngay === u.v.d ? (u.phase === 'dang' ? 'Đang học' : 'Tối nay') : nx.ngay === addDays(u.v.d, 1) ? 'Ngày mai' : '';
  const viec = uViec(u), days = uTuan(), nay = uNgay(today()), hoi = L.buoi.filter(b => S.lt[uId(b.buoi)]?.ask?.trim());
  const xongNay = L.buoi.flatMap(b => uItems(D.unity[uId(b.buoi)]).filter(x => S.lt[uId(b.buoi)]?.done?.[x.id] === today()).map(x => ({ b, x })));
  const tong = L.buoi.map(b => uXong(b)), k = tong.reduce((a, x) => a + x.k, 0), all = tong.reduce((a, x) => a + x.all, 0);
  const vn = viec[0], sau = u.hot ? viec : viec.slice(1), gb = vn?.b || nx || L.buoi[L.buoi.length - 1], gx = uXong(gb), pc = gx.all ? Math.round(gx.k / gx.all * 100) : 0, d = new Date();
  const gt = D.game && gTiep(u);
  v.innerHTML = uHead(`Chào ${esc(S.settings.name?.trim() || 'bạn')}`, esc(d.toLocaleDateString('vi-VN', { weekday: 'long', day: 'numeric', month: 'numeric', year: 'numeric' }).replace(/^./, c => c.toUpperCase()))) + `<div id="unity-banner"></div><div class="dash hn">
    <div class="dash-main">
      ${theTruoc({ ...uTruoc(u, vn, k), man: uCanh(gb) })}
      ${sau.length ? `<div><h2 class="h">Việc nên làm tiếp</h2><div class="list">${sau.map(x => uItem(x)).join('')}</div></div>` : ''}
      ${xongNay.length ? `<div><h2 class="h">Đã xong hôm nay</h2><div class="list">${xongNay.map(x => uItem(x, true)).join('')}</div></div>` : ''}
    </div>
    <div class="dash-side">
      <div class="card ucard"><span class="lbl">Buổi kế tiếp</span>${nx ? `<b class="t">Buổi ${nx.buoi}: ${esc(uTen(nx))}</b><span class="s">${khi ? khi + ' · ' : ''}${esc(uDate(nx.ngay))} · ${esc(L.gio_bat_dau)}–${esc(L.gio_ket_thuc)}</span>${nx.moc ? `<div style="margin-top:6px">${uMoc(L, nx)}</div>` : ''}${on.length ? `<div class="row2" style="margin-top:10px"><span>Bài C# cần ôn: <b style="color:var(--ink)">${on.filter(lessonDone).length}/${on.length}</b></span></div>` : ''}<div class="row uc-act"><a class="btn small ghost" href="#unity-${nx.buoi}">${uSoan(nx) ? 'Mở bài học' : 'Mở trang buổi'}</a>${L.meet_url && !u.hot ? uJoin(u) : ''}</div>` : `<b class="t">Đã học xong khóa</b><span class="s">${esc(L.khoa)}</span>`}</div>
      <div class="card goal">
        <div class="ring" aria-hidden="true"><svg viewBox="0 0 120 120"><circle cx="60" cy="60" r="50" fill="none" stroke="var(--plane2)" stroke-width="12"/><circle cx="60" cy="60" r="50" fill="none" stroke="var(--accent)" stroke-width="12" stroke-linecap="round" stroke-opacity="${u.passed ? 1 : 0}" stroke-dasharray="314.16" stroke-dashoffset="${(314.16 * (1 - u.passed / u.tot)).toFixed(1)}"/></svg><div class="num">${u.passed}<small>/ ${u.tot} buổi</small></div></div>
        <h3>${nx ? `Còn ${u.tot - u.passed} buổi nữa` : 'Đã học hết khóa'}</h3>
        ${nx ? `<div class="cd">${phut > 0 ? `Còn ${con} tới buổi ${nx.buoi}` : 'Lớp đang học'}</div>` : ''}
        <div class="muted" style="font-size:13.5px">${DuAnLop.dong() || 'Dự án cuối khóa là game Match-3 RPG.'}</div>
      </div>
      ${D.game ? `<div class="card ucard"><span class="lbl">Game của tôi</span>${gt ? `<b class="t">${esc(gt.ten)}</b><span class="s">Milestone ${gt.m.id.slice(1)}: ${esc(gt.m.ten)}</span>` : '<b class="t">Đã làm hết phần đã học tới</b><span class="s">Học thêm buổi mới sẽ có việc tiếp theo.</span>'}<div class="bar"><i style="width:${Math.round(gViec().filter(x => gXong(x.id)).length / gViec().length * 100)}%"></i></div><div class="row2"><span><b style="color:var(--ink)">${gViec().filter(x => gXong(x.id)).length}/${gViec().length}</b> việc đã xong${S.lt.uedit ? ` · ${uPhut(eSec(days))} tuần này` : ''}</span><a href="#u-game-${gt ? gt.id : 'lo-trinh'}">${gt ? 'Mở việc này' : 'Mở lộ trình'} →</a></div></div>` : ''}
      <div class="card calcard"><div class="card-h" style="justify-content:center"><b>Tháng ${d.getMonth() + 1}, ${d.getFullYear()}</b></div><div class="week">${days.map((x, i) => { const lop = L.buoi.find(b => b.ngay === x); return `<span class="${lop ? 'on' : ''} ${x === today() ? 'today' : ''}" title="${uDate(x)}${lop ? ' · có lớp, buổi ' + lop.buoi : ''}">${DNGAY[i]}<b>${+x.slice(8)}</b></span>`; }).join('')}</div><p class="muted" style="font-size:13.5px;margin:12px 0 0">Ô tím là ngày có lớp · <a href="#unity">Xem lịch lớp</a></p></div>
      <div><h2 class="h" style="margin-bottom:12px">Buổi sắp tới</h2><div class="list">${L.buoi.filter(b => !uQua(u, b)).slice(0, 3).map(b => `<a class="lvi${b === nx ? ' cur' : ''}" href="#unity-${b.buoi}"><span class="n">${pad(b.buoi)}</span><span><span class="t">${esc(uTen(b))}</span><span class="s">${esc(uDate(b.ngay))} · ${uSoan(b) ? 'Đã có bài học' : D.unity[uId(b.buoi)]?.onc ? 'Có phần ôn C#' : 'Chưa soạn'}</span></span></a>`).join('')}</div></div>
      ${hoi.length ? `<div><h2 class="h" style="margin-bottom:12px">Câu hỏi để hỏi thầy</h2>${hoi.map(b => `<div class="erritem"><a href="#unity-${b.buoi}">Buổi ${b.buoi}</a><p class="unote">${esc(S.lt[uId(b.buoi)].ask.trim())}</p></div>`).join('')}</div>` : ''}
    </div>
    <div class="dash-cuoi">
      <h2 class="h">Tổng quan</h2>
      ${uKpis([[uPhut(nay.sec), 'Học hôm nay'], [`${k}/${all}`, 'Bước và bài đã xong'], [`${u.passed}/${u.tot}`, 'Buổi đã qua'], [hoi.length, 'Buổi còn câu hỏi']])}
      <div class="dash-row">
        <div class="card"><div class="card-h"><h2>Số phút học trong tuần</h2><span class="chip">Tuần này</span></div>${uBieuDo(days)}</div>
        <div class="card gcard"><h2>Tiến độ buổi ${gb.buoi}</h2><span class="s">${esc(uTen(gb))}</span><div>${oLy(pc, `Buổi ${gb.buoi} hoàn thành ${pc}%`)}</div><b>${gx.all ? `Đã xong ${gx.k}/${gx.all} việc của buổi này` : 'Chưa soạn nội dung buổi này'}</b></div>
      </div>
    </div>
    </div>`;
  unityBanner();
}
function uBuoi() {
  const u = uState(), L = u.L, ps = [...new Set(L.buoi.map(b => b.phan))], cur = (u.next || L.buoi[L.buoi.length - 1]).phan, sel = UL.phan ?? cur;
  const cua = p => L.buoi.filter(b => b.phan === p), qua = p => cua(p).filter(b => uQua(u, b)).length, x = L.buoi.map(b => uXong(b)), bs = cua(sel);
  $('#v-upage').innerHTML = uHead('Buổi học', `${esc(L.khoa)} · bài học soạn dần theo lịch lớp`)
    + uKpis([[`${u.passed}/${u.tot}`, 'Buổi đã qua'], [`Phần ${cur}`, `Đang học, buổi ${cua(cur)[0].buoi}–${cua(cur).at(-1).buoi}`], [`${L.buoi.filter(uSoan).length}/${u.tot}`, 'Buổi đã có bài học'], [`${x.reduce((a, b) => a + b.k, 0)}/${x.reduce((a, b) => a + b.all, 0)}`, 'Bước và bài đã xong']])
    + `<div class="learn" style="margin-top:20px"><div class="ladder">${ps.map(p => { const n = cua(p).length, q = qua(p); return `<button class="rung ${q === n ? 'full' : ''}" aria-pressed="${p === sel}" data-uphan="${p}"><span class="n">${p}</span><span><span class="nm">Phần ${p} · buổi ${cua(p)[0].buoi}–${cua(p).at(-1).buoi}</span><br><span class="pc">${q}/${n} buổi đã qua</span><span class="bar" style="display:block"><i style="width:${Math.round(q / n * 100)}%"></i></span></span></button>`; }).join('')}</div>
    <div><div class="lvhead"><div><span class="muted">${esc(uDate(bs[0].ngay))} – ${esc(uDate(bs.at(-1).ngay))}</span><h2>Phần ${sel}</h2></div></div><div class="list">${bs.map(b => { const y = uXong(b), st = !uSoan(b) && !y.k ? [D.unity[uId(b.buoi)]?.onc ? 'Có phần ôn' : 'Chưa soạn', ''] : y.k === y.all ? ['Đã xong', 'ok'] : y.k ? ['Đang học', 'warn'] : ['Chưa học', ''];
      return `<a class="item" href="#unity-${b.buoi}"><span class="tag">Buổi ${b.buoi}</span><span><span class="t">${esc(uTen(b))}</span> ${uMoc(L, b)}<br><span class="s">${esc(uDate(b.ngay))}${b === u.next ? ' · buổi kế tiếp' : uQua(u, b) ? ' · đã học trên lớp' : ''}${y.all ? ` · đã xong ${y.k}/${y.all} việc` : ''}</span></span><span class="chip ${st[1]}">${st[0]}</span></a>`; }).join('')}</div></div></div>`;
}
function uBaiTap() {
  const loc = UL.loc || 'tat', xong = (b, x) => !!S.lt[uId(b.buoi)]?.done?.[x.id];
  const nhom = D.lichUnity.buoi.map(b => ({ b, ds: (D.unity[uId(b.buoi)]?.ve_nha || []).filter(x => loc === 'tat' || xong(b, x) === (loc === 'xong')) })).filter(g => g.ds.length);
  $('#v-upage').innerHTML = `<div class="lvhead"><div><h2 style="font-size:clamp(24px,3vw,32px)">Bài về nhà</h2><p class="muted" style="margin:6px 0 0;max-width:62ch">Mỗi bài là một phần của game ZombieTown, không phải bài thầy giao. Tự làm trước, rồi mới mở gợi ý và bài giải để đối chiếu.</p></div>
    <div class="row" role="group" aria-label="Lọc">${[['tat', 'Tất cả'], ['chua', 'Chưa làm'], ['xong', 'Đã xong']].map(([k, t]) => `<button class="btn small ${loc === k ? '' : 'ghost'}" data-uloc="${k}">${t}</button>`).join('')}</div></div>`
    + (nhom.map(({ b, ds }) => `<div class="sec"><h2>Buổi ${b.buoi} · ${esc(uTen(b))}</h2><div class="list">${ds.map((x, i) => `<a class="item${xong(b, x) ? ' done' : ''}" href="#unity-${b.buoi}-${x.id}"><span class="tag">Bài ${D.unity[uId(b.buoi)].ve_nha.indexOf(x) + 1}</span><span><span class="t">${inline(x.ten)}</span><br><span class="s">Độ khó ${stars(x.sao)}${x.goi_y.length ? ` · ${x.goi_y.length} gợi ý` : ''}${x.giai ? ' · có bài giải' : ''}</span></span><span class="chip${xong(b, x) ? ' ok' : ''}">${xong(b, x) ? 'Xong' : 'Chưa làm'}</span></a>`).join('')}</div></div>`).join('')
      || `<div class="notice">${loc === 'xong' ? 'Chưa có bài nào được đánh dấu xong.' : 'Bạn đã làm hết bài về nhà. Bài mới sẽ được thêm cùng nội dung các buổi sau.'}</div>`);
}
function uGhiChu() {
  const co = D.lichUnity.buoi.filter(b => { const o = S.lt[uId(b.buoi)]; return o?.note?.trim() || o?.ask?.trim(); });
  $('#v-upage').innerHTML = uHead('Ghi chú', 'Gom ghi chú và câu hỏi của mọi buổi. Muốn sửa thì mở trang buổi đó.') + (co.map(b => { const o = S.lt[uId(b.buoi)];
    return `<div class="card" style="margin-bottom:14px"><h2 style="margin-bottom:10px"><a href="#unity-${b.buoi}-note">Buổi ${b.buoi}: ${esc(uTen(b))}</a></h2>${o.ask?.trim() ? `<span class="chip warn">Chỗ chưa hiểu</span><p class="unote" style="margin-bottom:14px">${esc(o.ask.trim())}</p>` : ''}${o.note?.trim() ? `<span class="chip">Ghi chú</span><p class="unote">${esc(o.note.trim())}</p>` : ''}</div>`; }).join('')
    || `<div class="novid"><b>Chưa có ghi chú nào</b><span>Mở một buổi học, chọn tab Ghi chú rồi viết vào đó.</span><a class="btn small" href="#u-buoi" style="margin-top:8px;color:var(--accent-ink)">Chọn buổi học</a></div>`);
}
/* ---------- Du lieu tu cong cu trong Unity Editor (unity/LuyenCSharp, gui qua api/unity.js) ----------
   S.lt.uedit chi do may chu ghi: tg (giay lam game theo ngay), loi (loi Console). Trang nay chi doc, neu ghi vao se de mat ban may chu vua luu.
   Phan nguoi hoc viet them nam o S.lt.uloi: sua {ma loi: cach sua}, an {ma loi: lan gap cuoi luc xoa} (gap lai thi hien lai). */
const eSec = (ds = null) => Object.entries(S.lt.uedit?.tg || {}).reduce((a, [d, s]) => a + (!ds || ds.includes(d) ? s : 0), 0);
const eLoi = () => (S.lt.uedit?.loi || []).filter(x => x.t > (S.lt.uloi?.an?.[x.k] || 0));
const E_GOI_Y = { // ma loi: thuong do dau. Chi goi huong tim, khong dua cach sua san
  CS1002: 'thiếu dấu chấm phẩy ở cuối lệnh, thường là dòng ngay trên', CS1513: 'thiếu dấu } đóng khối', CS1514: 'thiếu dấu { mở khối', CS1026: 'thiếu dấu ) đóng ngoặc',
  CS0103: 'tên chưa khai báo ở chỗ này: gõ sai chính tả, sai hoa thường, hoặc biến nằm ở hàm khác', CS0246: 'không tìm thấy kiểu này: sai tên class hoặc thiếu dòng using',
  CS1061: 'kiểu này không có thành viên đó: sai tên, hoặc lấy nhầm component', CS0029: 'gán sai kiểu dữ liệu', CS0266: 'cần ép kiểu, hay gặp khi gán double cho float mà quên chữ f', CS0664: 'số thập phân thiếu chữ f ở cuối',
  CS0120: 'gọi thành viên thường như thể nó là static', CS0122: 'thành viên đó đang là private', CS0101: 'hai class trùng tên trong project', CS0111: 'hai hàm trùng tên và trùng tham số', CS1501: 'sai số lượng tham số', CS7036: 'thiếu tham số bắt buộc', CS1503: 'tham số sai kiểu', CS0161: 'có nhánh của hàm chưa return', CS0165: 'biến dùng trước khi gán giá trị',
  NullReferenceException: 'một biến đang là null: chưa kéo vào Inspector, hoặc GetComponent không tìm thấy', UnassignedReferenceException: 'ô trong Inspector còn trống', MissingReferenceException: 'object đã bị Destroy mà code vẫn dùng', MissingComponentException: 'GameObject thiếu component mà code đòi', IndexOutOfRangeException: 'chỉ số vượt quá độ dài mảng', ArgumentOutOfRangeException: 'chỉ số vượt quá số phần tử của List', DivideByZeroException: 'chia số nguyên cho 0',
};
function eMuc(x) {
  const sua = S.lt.uloi?.sua?.[x.k] || '', g = E_GOI_Y[x.ma];
  return `<div class="erritem"><b>${esc(x.loi)}</b><p class="muted unote" style="font-size:13.5px">${x.ma === 'LogError' ? '' : `<code>${esc(x.ma)}</code> · `}${esc(x.o)}</p>${g ? `<p class="unote">Thường do: ${esc(g)}.</p>` : ''}${sua ? `<p class="unote">Cách sửa: ${esc(sua)}</p>` : ''}
    <details class="xtra"><summary>${sua ? 'Sửa ghi chú' : 'Ghi cách sửa'}</summary><textarea class="in" data-esua-o="${esc(x.k)}" aria-label="Cách sửa">${esc(sua)}</textarea><button class="btn small" data-esua="${esc(x.k)}" style="margin-top:8px">Lưu cách sửa</button></details>
    <div class="row"><span class="muted" style="font-size:13.5px">Gặp ${+x.n} lần · ${x.d0 === x.d ? esc(uDate(x.d)) : `từ ${esc(uDate(x.d0))}, gần nhất ${esc(uDate(x.d))}`}</span><button class="btn small ghost" data-eloi-xoa="${esc(x.k)}">Xóa</button></div></div>`;
}
const E_TAI = 'unity/LuyenCSharp.unitypackage';
const eCaiDat = () => `<div class="md"><h2 style="margin-top:0">Nối project ZombieTown với dashboard</h2>
  <p>Công cụ này nằm trong Unity Editor. Nó cho bạn xem việc game kế tiếp ngay trong Unity, tự tính giờ làm game và tự đưa lỗi Console vào Sổ lỗi.</p>
  <p><a class="btn" href="${E_TAI}" download>Tải công cụ</a></p>
  <ol><li>Mở project ZombieTown trong Unity.</li><li>Nhấp đúp vào file vừa tải, hoặc trong Unity chọn <b>Assets &gt; Import Package &gt; Custom Package</b>.</li><li>Bấm <b>Import</b>. Cửa sổ "Game của tôi" tự mở, bạn kéo nó vào cạnh Inspector.</li></ol>
  <p>Lỡ đóng cửa sổ thì mở lại bằng menu <b>Dashboard &gt; Việc game kế tiếp</b>.</p>
  <h3>Cách tính giờ</h3><p>Đồng hồ chạy khi bạn đang thao tác trong Unity, nghỉ tay 5 phút thì dừng. Thời gian viết code trong Rider được cộng khi bạn lưu file .cs, mỗi lần lưu cộng tối đa 15 phút.</p>
  <h3>Lỗi nào được ghi</h3><p>Lỗi biên dịch và lỗi lúc chạy có dòng code nằm trong thư mục Assets. Lỗi lặp lại được gom thành một mục. Đường dẫn thư mục trên máy và tên người dùng được bỏ đi trước khi gửi.</p>
  <h3>Khi nào lên dashboard</h3><p>Khoảng 20 phút một lần, khi bạn đánh dấu xong một việc, và khi đóng Unity. Muốn thấy ngay thì bấm <b>Gửi ngay</b>. Mất mạng thì dữ liệu nằm trên máy và tự gửi sau.</p>
  <h3>Gỡ ra</h3><p>Xóa thư mục <code>Assets/LuyenCSharp</code>. Game của bạn không bị ảnh hưởng, công cụ cũng không có mặt trong bản build.</p></div>`;
function uLoi() {
  const u = uState(), L = u.L, ds = [...(S.lt.uloi?.list || [])].reverse(), gan = [...L.buoi].reverse().find(b => b.ngay <= u.v.d)?.buoi || 1, el = eLoi().sort((a, b) => b.t - a.t);
  const chung = L.buoi.map(b => ({ b, t: [...(D.unity[uId(b.buoi)]?.loi || '').matchAll(/^### (.*)$/gm)].map(m => m[1]) })).filter(x => x.t.length);
  $('#v-upage').innerHTML = uHead('Sổ lỗi', 'Ghi lại lỗi Unity bạn đã gặp và cách sửa, để lần sau tra lại nhanh') + `<div class="dash"><div class="dash-main">
    <div class="card"><div class="card-h" style="margin-bottom:0"><h2>Thêm lỗi</h2></div><div class="uform"><div><label class="f" for="ul-loi">Unity báo gì, hoặc bị làm sao?</label><textarea class="in" id="ul-loi"></textarea></div><div><label class="f" for="ul-sua">Cách sửa (nếu đã biết)</label><textarea class="in" id="ul-sua"></textarea></div>
      <div><label class="f" for="ul-buoi">Gặp ở buổi</label><select class="in" id="ul-buoi">${L.buoi.map(b => `<option value="${b.buoi}"${b.buoi === gan ? ' selected' : ''}>Buổi ${b.buoi}: ${esc(uTen(b))}</option>`).join('')}</select></div><div></div><button class="btn" data-uloi-them>Lưu lỗi</button></div></div>
    <div><h2 class="h" style="margin-bottom:12px">Lỗi từ Unity (${el.length})</h2>${el.map(eMuc).join('') || `<p class="muted" style="margin:0">${S.lt.uedit ? 'Chưa có lỗi Console nào.' : 'Chưa nối với Unity. <a href="#u-game-cong-cu">Cài công cụ</a> để lỗi Console tự vào đây.'}</p>`}</div>
    <div><h2 class="h" style="margin-bottom:12px">Lỗi bạn tự ghi (${ds.length})</h2>${ds.map(x => `<div class="erritem"><b>${esc(x.loi)}</b>${x.sua ? `<p class="unote">Cách sửa: ${esc(x.sua)}</p>` : '<p class="muted unote">Chưa ghi cách sửa</p>'}<div class="row"><span class="muted" style="font-size:13.5px"><a href="#unity-${x.buoi}">Buổi ${x.buoi}</a> · ${esc(uDate(x.d))}</span><button class="btn small ghost" data-uloi-xoa="${esc(x.id)}">Xóa</button></div></div>`).join('') || '<p class="muted" style="margin:0">Chưa ghi lỗi nào.</p>'}</div></div>
    <div class="dash-side"><div class="card"><div class="card-h" style="margin-bottom:0"><h2>Lỗi hay gặp theo buổi</h2></div>${chung.map(({ b, t }) => `<h3 style="font-size:15px;margin:14px 0 4px"><a href="#unity-${b.buoi}">Buổi ${b.buoi}</a></h3><ul style="margin:0;padding-left:20px">${t.map(x => `<li>${inline(x)}</li>`).join('')}</ul>`).join('')}</div></div></div>`;
}
function uLoiThem() {
  const loi = $('#ul-loi').value.trim(); if (!loi) { toast('Hãy ghi lỗi bạn gặp trước khi lưu'); return $('#ul-loi').focus(); }
  (ltS('uloi').list ||= []).push({ id: Date.now().toString(36), loi, sua: $('#ul-sua').value.trim(), buoi: +$('#ul-buoi').value, d: today() });
  save(true); uLoi(); toast('Đã lưu vào sổ lỗi');
}
/* ---------- Game cua toi (#u-game, #u-game-<ma viec>; data/game-unity.json tu tools/build_game.py) ----------
   Du an ca nhan, tach voi du an Match-3 RPG cua lop. Da xong luu o S.lt.ugame.done {ma viec hoac ma asset: ngay}. */
// bai tap co 'game' chinh la mot viec trong lo trinh game: danh dau ben nao thi ben kia doi theo
const gBai = () => Object.entries(D.unity || {}).flatMap(([uid, l]) => [...(l.tu_lam || []), ...(l.ve_nha || [])].filter(x => x.game).map(x => ({ uid, id: x.id, ten: x.ten, game: x.game })));
const gLien = (uid, id) => { const g = uid === 'ugame' ? gBai().find(x => x.game === id) : gBai().find(x => x.uid === uid && x.id === id); return !g ? null : uid === 'ugame' ? [g.uid, g.id] : ['ugame', g.game]; };
const gViec = () => (D.game?.moc || []).flatMap(m => m.viec.map(v => ({ ...v, m })));
const gXong = id => !!S.lt.ugame?.done?.[id];
// viec khong co buoi rieng: toi luot khi moi viec truoc no da xong
const gHoc = (u, v) => v.buoi == null ? gViec().slice(0, gViec().findIndex(x => x.id === v.id)).every(x => gXong(x.id)) : uQua(u, u.L.buoi.find(b => b.buoi === v.buoi));
const gTiep = u => gViec().find(v => !gXong(v.id) && gHoc(u, v)); // viec dau tien da hoc toi ma chua lam
const gThe = (v, moc) => { const b = v.buoi && D.lichUnity.buoi.find(x => x.buoi === v.buoi);
  const g = gBai().find(x => x.game === v.id);
  return `<div class="ustep${gXong(v.id) ? ' done' : ''}"><div class="ustep-h gv"><h3>${esc(v.ten)}</h3>${uCheck('ugame', v.id)}</div><p class="gx"><b>Xong khi:</b> ${esc(v.xong)}</p><p class="muted gb">${moc ? `<a href="#u-game-${v.id}">Milestone ${v.m.id.slice(1)}: ${esc(v.m.ten)}</a>` : b ? `Học ở <a href="#unity-${b.buoi}">buổi ${b.buoi}: ${esc(uTen(b))}</a> · ${esc(uDate(b.ngay))}${g ? ` · <a href="#unity-${b.buoi}-${g.id}">Làm trong bài tập "${esc(g.ten)}"</a>` : ''}` : 'Lớp không có buổi riêng cho phần này, cần tự tìm hiểu thêm'}</p></div>`; };
// Bo hinh tam: tools/build_hinh_tam.py dong goi, tools/hinh_tam/xem_truoc.py ghep hai anh
const G_HINH_TAM = `<div class="md" style="margin-bottom:28px"><h2 style="margin-top:0">Bộ hình tạm cho Town 1</h2>
  <p>Player, survivor, zombie, súng, wall, trap, 7 địa điểm, nội thất, icon, giao diện và hiệu ứng, cùng một phong cách. Dùng để làm game trước khi có bộ MtPixls.</p>
  <div class="ht">${[['ngay', 'Cảnh ban ngày: player cầm rìu đi trên phố, có nhà thờ, siêu thị, base và cây xăng'], ['dem', 'Cảnh ban đêm: player và survivor đứng sau wall gỗ bắn về phía zombie']].map(([k, t]) => `<img src="unity/hinh-tam-${k}.png" width="2272" height="1280" loading="lazy" alt="${t}">`).join('')}</div>
  <p><a class="btn" href="unity/ZombieTown-HinhTam.unitypackage" download>Tải bộ hình</a></p>
  <ol><li>Mở project ZombieTown, nhấp đúp vào file vừa tải rồi bấm <b>Import</b>. Hình nằm ở <code>Assets/_Game/Art/HinhTam</code>.</li>
  <li><b>Thay hình vuông:</b> chọn <code>Player</code>, bấm mũi tên cạnh <code>player_idle</code> trong cửa sổ Project để thấy từng khung, kéo <code>player_idle_0</code> vào ô <b>Sprite</b> của Sprite Renderer. Đặt lại Scale <code>1, 1, 1</code> và màu trắng.</li>
  <li><b>Có animation sẵn:</b> kéo file trong thư mục <code>Animations</code>, ví dụ <code>player_walk</code>, thả lên vật trong Hierarchy. Unity tự thêm Animator, bấm Play là chạy.</li></ol>
  <ul><li>Mọi nhân vật quay mặt sang phải. Zombie đi sang trái thì tick <b>Flip X</b> trong Sprite Renderer.</li>
  <li>Điểm neo nằm ở bàn chân. Vị trí Y của vật chính là mặt đất, không phải giữa người như hình vuông.</li>
  <li>Hình <code>player_pistol_...</code> đã có súng trên tay. Muốn giữ vật con <code>Sung</code> thì dùng <code>player_idle</code> và <code>weapon_pistol</code>.</li>
  <li>Hình tĩnh có nhiều trạng thái: <code>wall_wood_0</code> nguyên, <code>_1</code> nứt, <code>_2</code> sắp sập, <code>_3</code> đã sập. Các <code>container_...</code> có <code>_0</code> chưa lục và <code>_1</code> đã lục.</li>
  <li>Muốn đổi phong cách, nhắn Claude. Nhập gói mới là hình trong scene tự đổi theo, không phải kéo lại.</li></ul></div>`;
function uGame(go) {
  const v = $('#v-upage'), u = uState(), G = D.game;
  if (!u || !G) { v.innerHTML = uHead('Game của tôi', 'Không tải được dữ liệu game.'); return; }
  const all = gViec(), tiep = gTiep(u);
  const moTab = { 'cong-cu': 'cc', 'nhat-ky': 'nk', 'kich-ban': 'kb', 'hinh-tam': 'as', 'am-thanh-tam': 'as' }[go];
  if (moTab) { UL.gtab = moTab; if (go === 'am-thanh-tam') requestAnimationFrame(() => $('#am-thanh-tam')?.scrollIntoView()); go = ''; history.replaceState(null, '', '#u-game'); }
  if (go) { const x = all.find(y => y.id === go); UL.gtab = 'viec'; if (x) UL.gmoc = x.m.id; history.replaceState(null, '', '#u-game'); }
  const dem = m => m.viec.filter(x => gXong(x.id)).length, tab = UL.gtab || 'viec';
  const sel = G.moc.find(m => m.id === UL.gmoc) || tiep?.m || G.moc.find(m => dem(m) < m.viec.length) || G.moc[0];
  UL.gmoc = sel.id; // danh dau xong viec cuoi thi khong nhay sang milestone khac
  const as = G.asset || [], tl = G.tai_lieu || [], ph = tl.find(x => x.id === UL.gphan) || tl[0], kb = G.kich_ban || [], kp = kb.find(x => x.id === UL.gkb) || kb[0], sua = (G.sua || []).filter(x => x.phan === ph?.id);
  const tabs = [['viec', 'Lộ trình'], ['nk', 'Nhật ký'], kb.length && ['kb', 'Kịch bản'], tl.length && ['tl', 'Thiết kế và số liệu'], as.length && ['as', 'Asset'], ['cc', 'Công cụ Unity']].filter(Boolean);
  const doc = (ds, x, khoa, tren = '') => `<div class="learn"><div class="ladder gl">${ds.map(y => `<button class="rung" aria-pressed="${y === x}" data-${khoa}="${y.id}"><span class="nm">${esc(y.ten)}</span></button>`).join('')}</div><div class="md${khoa === 'gkb' ? ' kb' : ''}"><h2 style="margin-top:0">${esc(x.ten)}</h2>${tren}${md(x.md)}</div></div>`;
  let main;
  if (tab === 'tl' && ph) main = doc(tl, ph, 'gphan', sua.length ? `<div class="call key"><b class="call-t">Đã đổi so với GDD</b>${md(sua.map(x => `- ${x.md}`).join('\n'))}${kb.length ? '<p><button class="btn small ghost" data-gtab="kb">Mở kịch bản</button></p>' : ''}</div>` : '');
  else if (tab === 'kb' && kp) main = doc(kb, kp, 'gkb');
  else if (tab === 'cc') main = eCaiDat();
  else if (tab === 'nk') main = NhatKy.html();
  else if (tab === 'as') main = `${G_HINH_TAM}${AmThanh.html()}<p class="muted">Đánh dấu asset đã có. Quy chuẩn hình ảnh nằm ở tab Thiết kế và số liệu, mục Danh sách asset.</p>${as.map(x => `<div class="ustep${gXong(x.id) ? ' done' : ''}"><div class="ustep-h gv"><div>${inline(x.md)}</div>${uCheck('ugame', x.id, 'Đã có')}</div></div>`).join('')}`;
  else main = `<div class="learn"><div class="ladder">${G.moc.map(m => { const k = dem(m), n = m.viec.length; return `<button class="rung ${k === n ? 'full' : ''}" aria-pressed="${m === sel}" data-gmoc="${m.id}"><span class="n">${m.id.slice(1)}</span><span><span class="nm">${esc(m.ten)}</span><br><span class="pc">${k}/${n} việc đã xong</span><span class="bar" style="display:block"><i style="width:${Math.round(k / n * 100)}%"></i></span></span></button>`; }).join('')}</div>
    <div><div class="lvhead"><div><span class="muted">Milestone ${sel.id.slice(1)}</span><h2>${esc(sel.ten)}</h2><p class="muted" style="margin:4px 0 0">${esc(sel.y)}</p></div></div>${sel.viec.map(x => gThe({ ...x, m: sel })).join('')}</div></div>`;
  v.innerHTML = uHead('Game của tôi', `${esc(G.ten)}${G.cap_nhat ? ` · theo GDD cập nhật ${esc(G.cap_nhat)}` : ''} · dự án cá nhân, tách với dự án ${esc(u.L.du_an_cuoi_khoa)} của lớp`)
    + uKpis([[`${all.filter(x => gXong(x.id)).length}/${all.length}`, 'Việc đã xong'], [`${G.moc.filter(m => dem(m) === m.viec.length).length}/${G.moc.length}`, 'Milestone hoàn thành'], [all.filter(x => !gXong(x.id) && x.buoi && gHoc(u, x)).length, 'Việc đã học tới, chưa làm'], S.lt.uedit ? [uPhut(eSec()), 'Giờ làm game trong Unity'] : as.length ? [`${as.filter(x => gXong(x.id)).length}/${as.length}`, 'Asset đã có'] : [u.tot - u.passed, 'Buổi học còn lại']])
    + `<div class="card ucard" style="margin:20px 0;display:flex;flex-wrap:wrap;align-items:center;gap:12px 24px"><div style="flex:1 1 320px"><span class="lbl">Bản chơi thử</span><b class="t">Chơi thử Town 1 ngay trên trình duyệt</b><span class="s">Hình khối đơn giản, dùng số liệu trong GDD. Thử súng, zombie và wave, chỉnh số rồi mới làm trong Unity. Cần chuột và bàn phím.</span></div><div style="display:flex;flex-wrap:wrap;gap:8px"><a class="btn" href="choi-thu/index.html">Mở bản chơi thử</a><a class="btn ghost" href="choi-thu/de-xuat.html">Spitter, Boss, survivor</a></div></div>`
    + `<div class="utabs" role="tablist" aria-label="Nội dung game">${tabs.map(([k, t]) => `<button type="button" role="tab" aria-selected="${tab === k}" data-gtab="${k}">${t}</button>`).join('')}</div>${main}`;
  for (const t of v.querySelectorAll('.kb table')) { // dien thoai: bang tu 3 cot tro len xep thanh tung khoi, moi o mang ten cot
    const h = [...t.tHead.rows[0].cells].map(c => c.textContent); if (h.length < 3) continue;
    t.classList.add('xep'); for (const tr of t.tBodies[0].rows) [...tr.cells].forEach((c, i) => c.dataset.h = h[i]);
  }
  if (go) requestAnimationFrame(() => $(`[data-udone="ugame:${go}"]`, v)?.closest('.ustep').scrollIntoView({ block: 'center' }));
}
NhatKy.batDau({ S: () => S, D: () => D, esc, md, save, toast, today, uDate, slider: sliderHTML, xongMoc: m => m.viec.every(x => gXong(x.id)), mocDangLam: () => gTiep(uState())?.m.id || UL.gmoc,
  dangMo: () => curHash() === 'u-game' && UL.gtab === 'nk', ve: () => { const y = scrollY; uGame(); scrollTo(0, y); } });
AmThanh.batDau({ esc, toast, dangMo: () => curHash() === 'u-game' && UL.gtab === 'as', ve: () => { const y = scrollY; uGame(); scrollTo(0, y); } });
DuAnLop.batDau({ S: () => S, D: () => D, LS, $, esc, inline, md, save, ltS: k => ltS(k), giuTam: () => { syncTrack(); persist(); }, lessonDone, daysBetween, uCheck, uTen, uDate, uState, uQua, uHead, uKpis });
function uThongKe() {
  const u = uState(), L = u.L, days = uTuan(), ts = L.buoi.map(b => ({ b, sec: uSec(uId(b.buoi)), x: uXong(b) }));
  const tong = ts.reduce((a, t) => a + t.sec, 0), k = ts.reduce((a, t) => a + t.x.k, 0), all = ts.reduce((a, t) => a + t.x.all, 0);
  const dow = (new Date().getDay() + 6) % 7, o = Array.from({ length: 84 }, (_, i) => addDays(today(), i - 77 - dow)).map(d => { const n = uNgay(d), p = n.sec / 60, f = d > today(); return { d, n, f, l: f || (!n.viec && p < 1) ? 0 : p >= 60 ? 3 : p >= 20 ? 2 : 1 }; });
  const loai = [['Ôn C#', 'color-mix(in srgb,var(--accent) 45%,var(--bg))'], ['Đọc', 'var(--c-orange)'], ['Làm theo', 'var(--accent)'], ['Tự làm', 'var(--c-teal)'], ['Về nhà', 'var(--c-red)']].map(([t, c]) => { let a = 0, b = 0; for (const { b: bu } of ts) for (const i of uItems(D.unity[uId(bu.buoi)])) if (i.loai === t) { a++; if (S.lt[uId(bu.buoi)]?.done?.[i.id]) b++; } return { t, c, k: b, all: a }; });
  const C = 2 * Math.PI * 50; let off = 0;
  const segs = loai.map(x => { const len = all ? x.k / all * C : 0, r = x.k ? `<circle cx="60" cy="60" r="50" fill="none" stroke="${x.c}" stroke-width="16" stroke-dasharray="${len.toFixed(2)} ${C.toFixed(2)}" stroke-dashoffset="${(-off).toFixed(2)}"/>` : ''; off += len; return r; }).join('');
  const hang = ts.filter(t => uSoan(t.b) || t.x.k || t.sec >= 60);
  $('#v-upage').innerHTML = uHead('Thống kê', 'Chỉ tính phần Unity, tách riêng với thống kê C#')
    + uKpis([[`${k}/${all}`, 'Bước và bài đã xong'], [`${u.passed}/${u.tot}`, 'Buổi đã qua trên lớp'], [o.filter(x => x.l).length, 'Ngày có học trong 12 tuần'], [uPhut(tong), 'Thời gian học thật'], ...(S.lt.uedit ? [[uPhut(eSec()), 'Giờ làm game trong Unity']] : [])])
    + `<div class="sec"><h2>Theo từng buổi</h2><div class="scroll"><table><thead><tr><th>Buổi</th><th>Nội dung</th><th class="num">Thời gian học</th><th class="num">Đã xong</th></tr></thead><tbody>${hang.map(({ b, sec, x }) => `<tr><td>${b.buoi}</td><td><a href="#unity-${b.buoi}">${esc(uTen(b))}</a></td><td class="num">${uPhut(sec)}</td><td class="num">${x.all ? `${x.k}/${x.all}` : 'Chưa soạn'}</td></tr>`).join('')}</tbody></table></div><p class="muted" style="font-size:13px;margin:10px 0 0">Đồng hồ chỉ chạy khi bạn đang mở trang của buổi học. Giờ làm game trong Unity tính riêng, nhưng có cộng vào hai biểu đồ bên dưới.</p></div>
    <div class="dash-row" style="margin-top:20px"><div class="card"><div class="card-h"><h2>Số phút học trong tuần</h2><span class="chip">Tuần này</span></div>${uBieuDo(days)}</div>
      <div class="card"><div class="card-h"><h2>12 tuần gần nhất</h2></div><div class="heat">${o.map(x => `<i ${x.f ? 'style="opacity:.25"' : `data-l="${x.l}"`}${x.d === today() ? ' class="t"' : ''} title="${uDate(x.d)}: ${Math.floor(x.n.sec / 60)} phút, ${x.n.viec} việc"></i>`).join('')}</div><p class="muted" style="font-size:13px;margin:10px 0 0">Mỗi ô là một ngày; đậm nhất là học từ 60 phút. Viền cam là hôm nay.</p></div></div>
    <div class="card" style="margin-top:20px"><div class="card-h"><h2>Hoàn thành theo loại việc</h2><span class="chip">Các buổi đã có bài học</span></div><div class="howdone"><div class="ring" role="img" aria-label="${loai.map(x => `${x.t}: ${x.k}/${x.all}`).join(', ')}"><svg viewBox="0 0 120 120"><circle cx="60" cy="60" r="50" fill="none" stroke="var(--plane2)" stroke-width="16"/>${segs}</svg><div class="num">${all ? Math.round(k / all * 100) : 0}%<small>đã xong</small></div></div>
      <div class="hd-legend">${loai.map(x => `<div><i style="background:${x.c}"></i><span>${x.t}</span><b>${x.k}/${x.all}</b><small>${x.all ? Math.round(x.k / x.all * 100) : 0}%</small></div>`).join('')}</div></div></div>`;
}
const UPAGES = { 'u-homnay': uHomNay, 'u-buoi': uBuoi, 'u-baitap': uBaiTap, 'u-ghichu': uGhiChu, 'u-loi': uLoi, 'u-thongke': uThongKe, 'u-game': uGame, 'u-match3': DuAnLop.ve };
function renderWrong() { // so lan bam So/So lai ma ket qua sai (khong tinh o trong, khong tinh so lai cung output). Khong tru diem.
  const box = $('#wrong-log'); if (!box) return;
  const byDay = {}, rows = [];
  for (const [id, st] of Object.entries(S.ex)) if (EX[id] && st.wd) {
    for (const [d, n] of Object.entries(st.wd)) (byDay[d] ||= []).push([id, n]);
    rows.push([id, st.wrong || 0]);
  }
  const t = today(), dd = s => parseD(s).toLocaleDateString('vi-VN', { weekday: 'short', day: '2-digit', month: '2-digit' });
  const lnk = id => `<a href="#${hashFor(id)}">${esc(id)} · ${esc(EX[id].title)}</a>`;
  const sum = a => a.reduce((x, [, n]) => x + n, 0);
  const errList = (st, d) => (st.wl || []).filter(w => !d || w.d === d).map(w => `<div style="font-size:13px;margin-bottom:4px">${esc(w.t || '')} · ${w.q ? `chọn sai <code>${esc(w.act)}</code>` : `dòng ${w.line}: cần <code>${esc(w.exp)}</code>, bạn ra <code>${esc(w.act)}</code>`}</div>`).join('') || '<span class="muted">—</span>';
  const tl = (byDay[t] || []).sort((a, b) => b[1] - a[1]);
  const days = Object.keys(byDay).sort().reverse().slice(0, 14);
  box.innerHTML = (tl.length ? `<p style="margin:0 0 8px"><b>Hôm nay sai ${sum(tl)} lần</b> ở ${tl.length} bài.</p><div class="scroll"><table><thead><tr><th>Bài</th><th class="num">Số lần sai hôm nay</th><th class="num">Tổng số lần sai</th><th>Trạng thái</th><th>Lỗi đã sai</th></tr></thead><tbody>${tl.map(([id, n]) => `<tr><td>${lnk(id)}</td><td class="num">${n}</td><td class="num">${S.ex[id].wrong || n}</td><td>${S.ex[id].status === 'done' ? '<span class="chip ok">Đã xong</span>' : '<span class="chip">Chưa xong</span>'}</td><td>${errList(S.ex[id], t)}</td></tr>`).join('')}</tbody></table></div>` : '<p class="muted" style="margin:0">Hôm nay chưa so sai lần nào.</p>')
    + (days.length ? `<details class="xtra"><summary>Theo ngày (14 ngày gần nhất có sai)</summary><div class="scroll"><table><thead><tr><th>Ngày</th><th class="num">Số lần sai</th><th>Bài (số lần)</th></tr></thead><tbody>${days.map(d => `<tr><td>${dd(d)}</td><td class="num">${sum(byDay[d])}</td><td>${byDay[d].sort((a, b) => b[1] - a[1]).map(([id, n]) => `${lnk(id)} (${n})`).join(', ')}</td></tr>`).join('')}</tbody></table></div></details>` : '')
    + (rows.length ? `<details class="xtra"><summary>Theo bài (tổng số lần sai)</summary><div class="scroll"><table><thead><tr><th>Bài</th><th class="num">Tổng số lần sai</th><th>Lỗi gần nhất (tối đa 20)</th></tr></thead><tbody>${rows.sort((a, b) => b[1] - a[1]).slice(0, 30).map(([id, n]) => `<tr><td>${lnk(id)}</td><td class="num">${n}</td><td>${errList(S.ex[id])}</td></tr>`).join('')}</tbody></table></div></details>` : '')
    + '<p class="muted" style="font-size:13px;margin:10px 0 0">Mỗi lần bấm So / So lại mà kết quả chưa đúng được tính 1 lần sai (ô output trống hoặc so lại y nguyên output cũ thì không tính). Mỗi bài lưu 20 lỗi gần nhất (dòng khác, dòng cần ra và dòng bạn ra). Sai không bị trừ điểm, chỉ mở lời giải mới bị trừ.</p>';
}

function renderWeek() { // bao cao tuan: tuan nay so voi tuan truoc
  const box = $('#week-report'); if (!box) return;
  const { tuan: a, truoc: b } = KeHoach.baoCaoTuan(S, D, today());
  const dd = s => parseD(s).toLocaleDateString('vi-VN', { day: '2-digit', month: '2-digit' });
  const delta = (x, y, f = v => v, lowGood) => { if (!y && !x) return ''; const d = x - y; if (!d) return '<small class="muted"> = tuần trước</small>'; const good = lowGood ? d < 0 : d > 0; return `<small style="color:var(${good ? '--c-teal' : '--c-red'})"> ${d > 0 ? '▲' : '▼'} ${f(Math.abs(d))}</small>`; };
  const hm = s => `${Math.floor(s / 3600)}g ${pad(Math.floor(s % 3600 / 60))}p`;
  const rows = [['Việc đã xong', a.xong, b.xong], ['Thời gian học thật', a.sec, b.sec, hm], ['Bài tự làm, không trợ giúp', a.tu, b.tu], ['Ngày đạt mục tiêu', a.met, b.met], ['Số lần so sai', a.sai, b.sai, undefined, true]];
  const plan = (K.plans?.[addDays(today(), 1)] || K.plans?.[today()])?.baoCao;
  box.innerHTML = `<p class="muted" style="margin:0 0 8px;font-size:14px">Tuần ${dd(a.from)}–${dd(a.to)} so với tuần trước (${dd(b.from)}–${dd(b.to)}). Chủ nhật Claude đọc báo cáo này khi soạn bài cho tuần mới.</p>
  <div class="kpis">${rows.map(([t, x, y, f, lg]) => `<div class="kpi"><b>${(f || (v => v))(x)}${delta(x, y, f, lg)}</b><span>${t}</span></div>`).join('')}</div>
  <p style="margin:10px 0 0"><b>Lỗi lặp lại nhiều nhất tuần này:</b> ${a.loi.length ? a.loi.map(l => `${esc(l.ten)} (${l.n})`).join(', ') : 'chưa có'}${b.loi.length ? `<br><span class="muted" style="font-size:14px">Tuần trước: ${b.loi.map(l => `${esc(l.ten)} (${l.n})`).join(', ')}</span>` : ''}</p>
  ${plan ? `<div class="notice" style="margin-top:10px"><b>Nhận xét của Claude:</b> ${inline(plan)}</div>` : ''}`;
}
function renderErrBook() { // so loi ca nhan: gom loi giong nhau theo loai
  const box = $('#err-book'); if (!box) return;
  const all = KeHoach.soLoi(S, D), wk = KeHoach.soLoi(S, D, addDays(today(), -6), today());
  const ks = Object.keys(all).sort((a, b) => all[b].n - all[a].n);
  if (!ks.length) { box.innerHTML = '<p class="muted" style="margin:0">Chưa có lỗi nào. Mỗi lần so output sai hoặc chọn sai trắc nghiệm, lỗi sẽ được gom vào đây theo loại.</p>'; return; }
  const lnk = id => EX[id] ? `<a href="#${hashFor(id)}">${esc(id)}</a>` : esc(id);
  const rieng = l => D.custom.filter(c => c.loai === l).map(c => `<a href="#${hashFor(c.id)}">${esc(c.title)}</a>${exDone(c.id) ? ' ✓' : ''}`).join(', ');
  box.innerHTML = `<div class="scroll"><table><thead><tr><th>Loại lỗi</th><th class="num">7 ngày</th><th class="num">Tổng</th><th>Ví dụ gần nhất</th><th>Cách tránh</th><th>Bài đã gặp / bài luyện riêng</th></tr></thead><tbody>${ks.map(k => { const o = all[k], T = KeHoach.LOAI_LOI[k], v = o.vd;
    return `<tr><td><b>${esc(T.ten)}</b></td><td class="num">${wk[k]?.n || 0}</td><td class="num">${o.n}</td><td style="font-size:13px">${v ? `cần <code>${esc(v.exp)}</code><br>bạn ra <code>${esc(v.act)}</code>` : '—'}</td><td style="font-size:13.5px">${esc(T.meo)}</td><td style="font-size:13.5px">${o.ids.slice(-6).map(lnk).join(', ')}${rieng(k) ? `<br><b>Luyện riêng:</b> ${rieng(k)}` : ''}</td></tr>`; }).join('')}</tbody></table></div>
  <p class="muted" style="font-size:13px;margin:10px 0 0">Lỗi được tự phân loại bằng cách so dòng cần ra với dòng bạn ra. Loại nào lặp lại từ 3 lần, lịch 23:30 sẽ soạn bài luyện riêng cho đúng loại đó và xếp vào việc hôm sau.</p>`;
}
function renderBestHour() {
  const box = $('#best-hour'); if (!box) return;
  const g = KeHoach.gioHoc(S), mx = Math.max(1, ...g.khung.map(b => b.sec));
  if (!g.khung.some(b => b.sec >= 60)) { box.innerHTML = '<p class="muted" style="margin:0">Chưa đủ dữ liệu. Đồng hồ bắt đầu ghi giờ học trong ngày từ bản cập nhật này; học vài buổi ở các giờ khác nhau, mục này sẽ gợi ý khung giờ bạn ít sai và làm nhanh nhất.</p>'; return; }
  box.innerHTML = `${g.tot ? `<p style="margin:0 0 10px"><b>Gợi ý: học buổi ${esc(g.tot.ten.toLowerCase())}.</b> Khung này bạn sai ít nhất (${g.tot.saiMoiGio.toFixed(1)} lần mỗi giờ học)${g.tot.tbBai ? `, trung bình ${fmtLong(g.tot.tbBai)} một bài` : ''}.</p>` : '<p class="muted" style="margin:0 0 10px">Cần ít nhất 2 khung giờ, mỗi khung từ 30 phút học, để so sánh.</p>'}
  <div class="scroll"><table><thead><tr><th>Khung giờ</th><th>Thời gian học</th><th class="num">Số lần sai</th><th class="num">Sai / giờ học</th><th class="num">Bài xong</th><th class="num">TB mỗi bài</th></tr></thead><tbody>${g.khung.map(b => `<tr${g.tot === b ? ' style="font-weight:600"' : ''}><td>${b.ten}</td><td><span class="bar" style="display:inline-block;width:90px;vertical-align:middle"><i style="width:${Math.round(b.sec / mx * 100)}%"></i></span> ${fmtLong(b.sec)}</td><td class="num">${b.sai}</td><td class="num">${b.saiMoiGio == null ? '—' : b.saiMoiGio.toFixed(1)}</td><td class="num">${b.xong}</td><td class="num">${b.tbBai == null ? '—' : fmtLong(b.tbBai)}</td></tr>`).join('')}</tbody></table></div>
  <p class="muted" style="font-size:13px;margin:10px 0 0">Sáng 5–11h, Trưa 11–14h, Chiều 14–18h, Tối 18–22h, Khuya 22–5h. Chỉ tính thời gian học thật (đồng hồ trong bài).</p>`;
}

/* ---------- CAI DAT, NHAC NHO ---------- */
function settingsHTML() {
  const s = S.settings;
  const perm = typeof Notification === 'undefined' ? 'unsupported' : Notification.permission;
  return `<label class="f" for="set-name">Tên hiển thị</label><input class="in" id="set-name" value="${esc(s.name)}" placeholder="Ví dụ: Andrew">
  <label class="f" for="set-time">Giờ nhắc học mỗi ngày</label><input class="in" type="time" id="set-time" value="${esc(s.reminder)}" style="max-width:180px">
  <label class="check"><input type="checkbox" id="set-notify" ${s.notify ? 'checked' : ''} ${perm === 'unsupported' || perm === 'denied' ? 'disabled' : ''}><span>Hiện thông báo của trình duyệt vào giờ nhắc nếu chưa đạt mục tiêu (cần để tab này mở). ${perm === 'denied' ? '<br><span class="muted">Trình duyệt đang chặn thông báo cho trang này.</span>' : perm === 'unsupported' ? '<br><span class="muted">Trình duyệt hoặc chế độ xem này không hỗ trợ thông báo.</span>' : ''}</span></label>
  <p class="muted" style="font-size:14px;margin:4px 0 8px">Để điện thoại nhắc cả khi không mở web: tải file lịch rồi mở bằng Google Calendar hoặc Lịch trên điện thoại.</p>
  <div class="row"><button class="btn small" data-ics>Tải file lịch .ics</button><button class="btn small ghost" data-ics-copy>Sao chép nội dung .ics</button></div>
  <label class="f" for="set-theme" style="margin-top:16px">Giao diện</label><select class="in" id="set-theme" style="max-width:220px"><option value="auto" ${s.theme === 'auto' ? 'selected' : ''}>Theo hệ thống</option><option value="light" ${s.theme === 'light' ? 'selected' : ''}>Sáng</option><option value="dark" ${s.theme === 'dark' ? 'selected' : ''}>Tối</option></select>
  <p class="muted" style="font-size:14px;margin-top:16px">Việc mỗi ngày: Claude đọc thống kê lúc 23:30 và soạn cho ngày hôm sau (tối đa 1 bài mới, khoảng 70% luyện ở level còn vướng, 30% bài tổng hợp; chỉ bốc ngẫu nhiên khi không còn lỗi cần sửa). Nếu chưa có bản của Claude, dashboard tự soạn theo cùng quy tắc. Chấm bài: qua nút "Gửi Claude chấm" (sao chép sang chat Claude).</p>`;
}
function icsText() {
  const [h, m] = (S.settings.reminder || '20:00').split(':');
  const d = today().replace(/-/g, '');
  const url = location.href.split('#')[0];
  return ['BEGIN:VCALENDAR', 'VERSION:2.0', 'PRODID:-//Luyen CSharp//VI', 'BEGIN:VEVENT', `UID:luyen-csharp-${d}@local`, `DTSTAMP:${d}T000000Z`,
    `DTSTART;TZID=Asia/Ho_Chi_Minh:${d}T${h}${m}00`, 'DURATION:PT30M', 'RRULE:FREQ=DAILY', 'SUMMARY:Luyện C# hôm nay', `DESCRIPTION:Mở dashboard và làm bài của hôm nay: ${url}`,
    'BEGIN:VALARM', 'ACTION:DISPLAY', 'DESCRIPTION:Đến giờ luyện C#', 'TRIGGER:-PT0M', 'END:VALARM', 'END:VEVENT', 'END:VCALENDAR'].join('\r\n');
}
function applyTheme() { const r = document.documentElement, t = S.settings.theme; if (t === 'auto') { if (r.dataset.appTheme) { delete r.dataset.theme; delete r.dataset.appTheme; } } else { r.dataset.theme = t; r.dataset.appTheme = '1'; } }
function checkReminder() {
  if (!D) return;
  const [h, m] = (S.settings.reminder || '20:00').split(':').map(Number), now = new Date();
  if (now.getHours() * 60 + now.getMinutes() < h * 60 + m || S.notified === today()) return;
  if (uState()?.hot) return; // dang gio lop Unity thi khong chen vao, het gio hoc moi nhac
  const day = ensureDay(); if (day.met) return;
  S.notified = today(); save();
  const left = effGoal(day) - doneToday();
  if (S.settings.notify && typeof Notification !== 'undefined' && Notification.permission === 'granted') {
    try { new Notification('Đến giờ luyện C#', { body: `Hôm nay còn ${left} bài để đạt mục tiêu.` }); } catch (e) {}
  }
  toast(`Đến giờ luyện C# — còn ${left} bài hôm nay`);
}

/* ---------- Dieu huong ---------- */
const curHash = () => (location.hash || (khoa() === 'unity' ? '#u-homnay' : '#today')).slice(1);
// Hai khoa hoc co giao dien va menu rieng: <html data-khoa="cs|unity">. May nho khoa dang mo gan nhat.
const khoa = () => localStorage.getItem('khoa') === 'unity' ? 'unity' : 'cs';
function setKhoa(k) { try { localStorage.setItem('khoa', k); } catch (e) { /* bo nho bi chan */ } document.documentElement.dataset.khoa = k; document.title = k === 'unity' ? 'Học Unity' : 'Luyện C#'; }
let trangCu = null; // trang vua mo: chi chay hieu ung vao trang khi doi sang trang khac, khong chay lai khi dong bo ve lai
const VIEWS = ['today', 'learn', 'homework', 'zombie', 'stats', 'errlog', 'nhanh', 'unity', 'ulesson', 'upage', 'settings', 'lesson', 'ex', 'test'];
function route() {
  stopTimer();
  const h = curHash(), kt = h.match(/^test-(\d+)$/), zc = h.match(/^zombie-(\d+)$/), um = h.match(/^unity-(\d+)(?:-([a-z0-9-]+))?$/), gm = h.match(/^(u-game|u-match3)-([a-z0-9-]+)$/), up = gm ? gm[1] : h;
  setKhoa(um || h === 'unity' || UPAGES[up] ? 'unity' : h === 'settings' ? khoa() : 'cs');
  let view = 'today';
  if (VIEWS.includes(h)) view = h;
  else if (h.startsWith('lesson-')) view = 'lesson';
  else if (h.startsWith('ex-')) view = 'ex';
  else if (kt) view = 'test';
  else if (zc) view = 'zombie';
  else if (um) view = 'ulesson';
  else if (UPAGES[up]) view = 'upage';
  for (const v of VIEWS) $('#v-' + v).hidden = v !== view;
  if (view !== 'ex') { const vh = $('#ex-vhost'); if (vh) { vh.innerHTML = ''; delete vh.dataset.key; } } // dung video khi roi trang lam bai
  $$('[data-nav]').forEach(a => a.toggleAttribute('aria-current', false));
  $$('[data-nav-mo]').forEach(b => b.setAttribute('aria-expanded', 'false'));
  const navKey = view === 'ulesson' ? 'u-buoi' : view === 'upage' ? up : view === 'lesson' ? 'learn' : view === 'ex' ? (EX[idFromHash(h)]?.part === 'guided' ? 'learn' : isDrill(EX[idFromHash(h)]) ? 'today' : 'homework') : view === 'test' ? (kt ? 'learn' : 'today') : view;
  $$(`[data-nav="${navKey}"]`).forEach(a => a.setAttribute('aria-current', 'page'));
  if (view === 'today') renderToday();
  if (view === 'learn') renderLearn();
  if (view === 'homework') renderHomework();
  if (view === 'zombie') GameChu.ve(zc ? +zc[1] : 0);
  if (view === 'stats') renderStats();
  if (view === 'errlog') renderErrLog();
  if (view === 'nhanh') renderNhanh();
  if (view === 'unity') renderUnity();
  if (view === 'ulesson') { uCur = uId(+um[1]); renderULesson(+um[1], um[2]); }
  if (view === 'upage') UPAGES[up](gm?.[2]);
  if (view === 'settings') { $('#settings-form').innerHTML = settingsHTML(); renderSync(); }
  if (view === 'lesson') { const gt = h.endsWith('-gt'); curLesson = h.slice(7, gt ? -3 : undefined); renderLesson(curLesson); if (gt) { history.replaceState(null, '', '#lesson-' + curLesson); requestAnimationFrame(() => $('#gt-box')?.scrollIntoView({ block: 'start' })); } }
  if (view === 'ex') openEx(idFromHash(h));
  if (view === 'test') { if (kt) { clearInterval(testTimer); KiemTra.ve(+kt[1]); } else renderTest(); }
  renderMeta();
  if (h !== trangCu) { trangCu = h; const v = $('#v-' + view); v.classList.add('vao'); setTimeout(() => v.classList.remove('vao'), 1800); }
  window.scrollTo(0, 0);
}
/* ---------- Bam gio hoc that ----------
   Chi tinh khi tab dang hien va co thao tac gan day: tren trang 5 phut, dang o cua so khac (vd Rider) 15 phut,
   dang bam vao video YouTube trong trang 3 gio. Chuyen tab / thu nho trinh duyet thi dung ngay.
   Moi bai luu tong giay (timeSec, lt[lid].sec) va so giay theo ngay (dsec) de biet da quay lai bao nhieu ngay. */
const IDLE_ON = 5 * 60e3, IDLE_AWAY = 15 * 60e3, IDLE_VIDEO = 3 * 3600e3;
let lastAct = Date.now(), timeTick = 0, curLesson = null, uCur = null, activeSince = 0;
const markAct = () => { lastAct = Date.now(); };
['pointerdown', 'keydown', 'input', 'wheel', 'scroll', 'touchstart', 'focus', 'blur'].forEach(t => window.addEventListener(t, markAct, { passive: true, capture: true }));
let moveT = 0; window.addEventListener('pointermove', () => { const n = Date.now(); if (n - moveT > 5e3) { moveT = n; markAct(); } }, { passive: true });
document.addEventListener('visibilitychange', () => { if (!document.hidden) markAct(); });
function userActive() {
  if (document.hidden) return false;
  const idle = Date.now() - lastAct;
  if (document.activeElement?.tagName === 'IFRAME') return idle < IDLE_VIDEO; // dang xem video
  if ($$('video').some(v => !v.paused)) return true; // video .mp4 dang phat
  return idle < (document.hasFocus() ? IDLE_ON : IDLE_AWAY);
}
const ltS = lid => (S.lt[lid] ||= { sec: 0, dsec: {} });
function addSec(o, field) { o[field] = (o[field] || 0) + 1; const d = today(), m = (o.dsec ||= {}); m[d] = (m[d] || 0) + 1; const h = new Date().getHours(), hs = (o.hsec ||= {}); hs[h] = (hs[h] || 0) + 1; }
function timeTickFn() {
  if (!D || !userActive()) { if (W) $('#ex-timer')?.classList.add('paused'); else if (curLesson || uCur) $$('.ls-timer').forEach(e => e.classList.add('paused')); return; }
  let o = null;
  if (W) { o = exS(W.id); addSec(o, 'timeSec'); const el = $('#ex-timer'); if (el) { el.textContent = fmtT(o.timeSec); el.classList.remove('paused'); } if (o.timeSec % 30 === 0) showSlowWarn(); }
  else if (curLesson && LS[curLesson]) { o = ltS(curLesson); addSec(o, 'sec'); $$('.ls-timer').forEach(el => { el.textContent = fmtT(o.sec); el.classList.remove('paused'); }); }
  else if (uCur) { o = ltS(uCur); const g = (o.tg ||= {}), d = today(); g[d] = (g[d] || 0) + 1; $$('.ls-timer').forEach(el => { el.textContent = fmtT(uSec(uCur)); el.classList.remove('paused'); }); } // gio hoc Unity luu rieng o 'tg', khong cong vao gio hoc C#
  else if (N10) { o = ltS('nhanh'); addSec(o, 'sec'); N10.sec++; const el = $('#n10-gio'); if (el) el.textContent = fmtT(n10Con()); if (N10.sec % 15 === 0) n10Keep(); }
  if (!o) return;
  activeSince++;
  if (activeSince % 15 === 0) { syncTrack(); persist(); }   // luu tren may, khong ghi len kho chung
  if (activeSince % 300 === 0 && !N10) save();                       // 5 phut hoc that xet gui len kho chung 1 lan (xem "Nhip ghi")
}
function startTimer() { if (!timeTick) timeTick = setInterval(timeTickFn, 1000); }
function stopTimer() { if (N10) n10Keep(); if (W || curLesson || uCur || N10) save(); W = null; curLesson = null; uCur = null; N10 = null; document.documentElement.classList.remove('n10-on'); }

/* ---------- Canh bao som: bai dang ton gap doi thoi gian trung binh ---------- */
function slowLimit(e) { return 2 * (KeHoach.tbThoiGian(S, D)[e.type] || 600); }
function showSlowWarn() {
  const box = $('#ex-warn'); if (!box || !W || W.review) return;
  const e = EX[W.id], st = S.ex[W.id]; if (!e || !st || st.status === 'done') { box.innerHTML = ''; return; }
  const lim = slowLimit(e); if ((st.timeSec || 0) < lim || box.dataset.on === W.id) return;
  box.dataset.on = W.id;
  const how = scored(e) ? `Mở "Mẹo chung" miễn phí trong mục <b>Tôi đang kẹt</b>, hoặc bậc "Xem lại bài giảng" (−20% điểm) nếu vẫn bí.` : `<a href="#lesson-${e.lesson}">Mở lại bài giảng "${esc(LS[e.lesson].title)}"</a> (miễn phí ở phần học).`;
  box.innerHTML = `<div class="notice warn" style="margin:0 0 14px"><b>Cảnh báo sớm:</b> bài này đã tốn ${fmtLong(st.timeSec)}, gấp đôi thời gian trung bình của bạn với dạng "${TYPE[e.type]}" (${fmtLong(lim / 2)}). Nên dừng lại xem lại bài giảng trước khi kẹt lâu. ${how}</div>`;
}

/* ---------- Dang ket ---------- */
const STUCK_EX = 30 * 60, STUCK_LESSON = 3 * 3600, STUCK_DAYS = 3;
const daysOn = o => Object.values(o?.dsec || {}).filter(x => x >= 60).length; // ngay co hoc it nhat 1 phut
const lessonSec = lid => S.lt[lid]?.sec || 0;
function exStuck(id) {
  const st = S.ex[id]; if (!st || st.status === 'done' || !EX[id]) return false;
  return (st.timeSec || 0) >= STUCK_EX || daysOn(st) >= STUCK_DAYS;
}
function lessonStuck(lid) {
  if (!LS[lid] || lessonDone(lid) || !levelUnlocked(LS[lid].level)) return false;
  const o = S.lt[lid]; return !!o && (o.sec >= STUCK_LESSON || daysOn(o) >= STUCK_DAYS);
}
const fmtLong = s => { s = Math.floor(s || 0); const h = Math.floor(s / 3600), m = Math.floor(s % 3600 / 60); return h ? `${h} giờ ${pad(m)} phút` : `${m} phút`; };
function stuckWhy(o, sec, lim) { const d = daysOn(o), r = []; if (sec >= lim) r.push(`đã ${fmtLong(sec)}`); if (d >= STUCK_DAYS) r.push(`quay lại ${d} ngày`); return r.join(', '); }

/* ---------- Su kien ---------- */
document.addEventListener('click', async ev => {
  const b = ev.target.closest('button, [data-level]'); if (!b) return;
  const d = b.dataset;
  if (d.nb) return n10Nut(d.nb);
  if (d.nc) return n10TraLoi(+d.nc);
  if (d.nd) return n10TraLoi(+d.nd);
  if (d.chayGo || d.chayK != null) return chayClick(b);
  if ('navMo' in d) return b.setAttribute('aria-expanded', b.getAttribute('aria-expanded') !== 'true');
  if ('ubClose' in d) { localStorage.setItem('unityBannerOff', vnNow().d); return unityBanner(); }
  if (d.khoa) { location.hash = d.khoa === 'unity' ? '#u-homnay' : '#today'; return; }
  if (d.gtab) { UL.gtab = d.gtab; return uGame(); }
  if (d.gmoc) { UL.gmoc = d.gmoc; return uGame(); }
  if (d.gphan) { UL.gphan = d.gphan; return uGame(); }
  if (d.gkb) { UL.gkb = d.gkb; return uGame(); }
  if (d.uphan) { UL.phan = +d.uphan; return uBuoi(); }
  if (d.uloc) { UL.loc = d.uloc; return uBaiTap(); }
  if ('uloiThem' in d) return uLoiThem();
  if (d.esua) { const t = $(`[data-esua-o="${d.esua}"]`).value.trim(), m = (ltS('uloi').sua ||= {}); if (t) m[d.esua] = t; else delete m[d.esua]; save(true); uLoi(); return toast('Đã lưu cách sửa'); }
  if (d.eloiXoa) { if (!b.dataset.sure) { b.dataset.sure = 1; b.textContent = 'Bấm lần nữa để xóa'; return; } const x = eLoi().find(y => y.k === d.eloiXoa); if (x) (ltS('uloi').an ||= {})[x.k] = x.t; save(true); return uLoi(); }
  if (d.uloiXoa) { if (!b.dataset.sure) { b.dataset.sure = 1; b.textContent = 'Bấm lần nữa để xóa'; return; } const o = ltS('uloi'); o.list = o.list.filter(x => x.id !== d.uloiXoa); save(true); return uLoi(); }
  if (d.uhoi) { const [i, j] = d.uhoi.split(':').map(Number), y = scrollY; (UL.q[uId(UL.n)][i] ||= []).push(j); renderULesson(UL.n); scrollTo(0, y); return $(`#v-ulesson [data-uhoi="${i}:${j}"]`)?.closest('.ustep').querySelector('.opt:not(:disabled)')?.focus({ preventScroll: true }); }
  if (d.utab) { UL.tab = d.utab; return renderULesson(UL.n); }
  if ('unoti' in d) return unityNotiToggle(true);
  if ('unotiOff' in d) return unityNotiToggle(false);
  if ('copy' in d) { const code = b.parentElement.querySelector('code'); return copyText(code.textContent, 'Đã sao chép đoạn code'); }
  if (d.level != null) { S.learnLevel = Number(d.level); save(); return renderLearn(); }
  if (d.unlock) { $('#unlock-confirm').innerHTML = `<div class="confirm">Mở sớm Level ${d.unlock}? Nên làm thử nhiệm vụ bắt buộc của level trước để chắc chắn. <div class="row" style="margin-top:8px"><button class="btn small" data-unlock-yes="${d.unlock}">Mở</button><button class="btn small ghost" data-unlock-no>Thôi</button></div></div>`; return; }
  if (d.unlockYes) { S.unlocked.push(Number(d.unlockYes)); save(true); return renderLearn(); }
  if ('unlockNo' in d) return $('#unlock-confirm').innerHTML = '';
  if (d.eld) { const base = EL.d === 'all' || !EL.d ? today() : EL.d, n = addDays(base, Number(d.eld)); EL.d = n > today() ? today() : n; return renderErrLog(); }
  if (d.eldSet) { EL.d = d.eldSet; return renderErrLog(); }
  if (d.hwf) { S.hwFilter = d.hwf; save(); return renderHomework(); }
  if (d.gtGui) return gtGui(d.gtGui);
  if (d.finishLesson) return finishLesson(d.finishLesson);
  if (d.theory) { const l = LS[d.theory]; return modal(l.title, `<div class="md">${md(l.md)}</div>`); }
  if (b.id === 'modal-close' || b.id === 'modal-close2') return closeModal();
  if (d.sol) { const back = location.hash; showSolution(d.sol, !!d.solForce); if (!W && location.hash === back) { const h = back.slice(1); if (h === 'homework') renderHomework(); else if (h === 'today' || h === '') renderToday(); else if (h.startsWith('lesson-')) renderLesson(h.slice(7)); else if (h === 'stats') renderStats(); } return; }
  if (b.id === 'btn-settings') { location.hash = '#settings'; return; }
  if ('ics' in d) { if (!download('luyen-csharp.ics', icsText(), 'text/calendar')) toast('Không tải được ở chế độ xem này — dùng "Sao chép nội dung .ics"'); return; }
  if ('icsCopy' in d) return copyText(icsText(), 'Đã sao chép nội dung file lịch');
  if ('drillMore' in d) return moreDrill();
  // workspace
  if (!W && !('testStart' in d) && !('testSubmit' in d) && d.tq == null && d.tclaude == null) {
    if (b.id === 'btn-export') { const txt = exportText(); if (!download(`luyen-csharp-${today()}.json`, txt)) copyText(txt, 'Không tải file được — đã sao chép dữ liệu'); return; }
    if (b.id === 'btn-copy-export') return copyText(exportText(), 'Đã sao chép dữ liệu tiến độ');
    if (b.id === 'btn-paste-import') { $('#backup-box').innerHTML = `<label class="f" for="imp-txt">Dán dữ liệu đã xuất</label><textarea class="in mono" id="imp-txt" style="min-height:140px"></textarea><button class="btn small" data-import-txt style="margin-top:8px">Nhập</button>`; return; }
    if ('importTxt' in d) return importData($('#imp-txt').value);
    if ('syncNow' in d) return syncNow({ pull: true, force: true, ui: true });
    if ('syncOff' in d) { SY.off = true; syncKeep(); clearTimeout(syncT); toast('Đã tắt đồng bộ trên máy này'); return renderSync(); }
    if ('syncOn' in d) { delete SY.off; SY.etag = null; SY.pushed = null; syncKeep(); renderSync(); return syncNow({ pull: true, force: true, ui: true }); }
    if (b.id === 'btn-reset') { $('#backup-box').innerHTML = `<div class="confirm">Xóa toàn bộ tiến độ trên trình duyệt này${SY.off ? '' : ' và trên mọi máy đang đồng bộ'}?${SY.off ? ' Không thể hoàn tác.' : ' Bản hiện tại được giữ lại trong Quay lại ngày trước.'} Gõ <b>XOA</b> rồi bấm Xác nhận.<div class="row" style="margin-top:8px"><input class="in" id="reset-txt" style="max-width:140px"><button class="btn small" data-reset-yes style="background:var(--bad);border-color:var(--bad)">Xác nhận</button></div></div>`; return; }
    if ('resetYes' in d) { if ($('#reset-txt').value.trim().toUpperCase() !== 'XOA') return toast('Gõ đúng chữ XOA để xác nhận'); await syncNow({ pull: true }); thayTienDo({}); toast('Đã xóa tiến độ'); location.hash = '#today'; route(); return; }
  }
  if ('testStart' in d) return startTest();
  if (d.tq != null) { const a = testStatus().attempt; a.ans[d.tq] = Number(d.tj); save(); $$(`[data-tq="${d.tq}"]`).forEach(x => x.style.cssText = Number(x.dataset.tj) === Number(d.tj) ? 'border-color:var(--ink);box-shadow:inset 0 0 0 1px var(--ink)' : ''); return; }
  if (d.tclaude) { const e = EX[d.tclaude]; const a = testStatus().attempt; const st = { ...exS(e.id) }; const txt = claudePrompt(e, 'test').replace(/```csharp\n[\s\S]*?\n```/, '```csharp\n' + (a.codeText[e.id] || '') + '\n```'); return copyText(txt, 'Đã sao chép — dán vào chat Claude'); }
  if ('testSubmit' in d) {
    const a = testStatus().attempt; const missing = a.quiz.filter(id => a.ans[id] == null).length + a.code.filter(id => a.codeScore[id] == null || a.codeScore[id] === '').length;
    if (missing && !b.dataset.sure) { $('#test-confirm').innerHTML = `<div class="confirm">Còn ${missing} câu/bài chưa trả lời hoặc chưa chấm. Vẫn nộp?<div class="row" style="margin-top:8px"><button class="btn small" data-test-submit data-sure="1">Nộp</button></div></div>`; return; }
    submitTest(a); renderTest(); renderMeta(); return;
  }
  if (!W) return;
  const e = EX[W.id], st = exS(e.id);
  if (d.opt != null) return answerQuiz(e, st, Number(d.opt));
  if (d.stab != null) { W.stuckTab = Number(d.stab); return renderEx(); }
  if (d.free === 'hint') { W.freeHints = (W.freeHints ?? (st.hints || 0)) + 1; st.hints = Math.max(st.hints || 0, W.freeHints); save(); return renderEx(); }
  if (d.free === 'sol') { W.freeSol = !W.freeSol; if (W.freeSol) { st.solViews = (st.solViews || 0) + 1; save(); } return renderEx(); }
  if (d.help) {
    const nH = (e.hints || []).length;
    const hs0 = W.review ? W.rv : st;
    const map = { hint: { label: `Gợi ý ${hs0.hints + 1}`, cost: hs0.hints === 0 ? 'trừ 20% điểm' : 'trừ thêm 10% điểm' }, lesson: { label: 'bài giảng', cost: 'trừ 20% điểm' }, sol: { label: 'lời giải', cost: 'đưa điểm về 0' } };
    W.confirm = { k: d.help, ...map[d.help] }; void nH; return renderEx();
  }
  if ('helpNo' in d) { W.confirm = null; return renderEx(); }
  if ('helpYes' in d) {
    const k = W.confirm.k; W.confirm = null;
    const hs = W.review ? W.rv : st;
    if (k === 'hint') hs.hints = (hs.hints || 0) + 1;
    if (k === 'lesson') { hs.lessonOpen = true; const l = LS[e.lesson]; setTimeout(() => modal(l.title, `<div class="md">${md(l.md)}</div>`), 0); }
    if (k === 'sol') { hs.solution = true; st.solViews = (st.solViews || 0) + 1; }
    if (W.review) W.reviewHelp = true;
    if (st.status !== 'done') st.status = 'doing';
    save(); return renderEx();
  }
  if ('copyStuck' in d) return copyText(stuckPrompt(e), 'Đã sao chép — dán vào chat Claude');
  if ('claude' in d) return copyText(claudePrompt(e), 'Đã sao chép — dán vào chat Claude để được chấm');
  if ('copyCode' in d) return copyText($('#code').value, 'Đã sao chép code');
  if ('resetCode' in d) { st.code = e.starter || ''; save(); return renderEx(); }
  if ('compare' in d && !$('#out').value.trim()) { W.cmp = null; W.cmpEmpty = true; renderEx(); $('#out')?.focus(); return; }
  if ('compare' in d) { W.cmpEmpty = false; st.out = $('#out').value; const prevOut = W.cmp ? W.cmpOut : null; W.cmp = compareOut(st.out, e.expect); W.cmp.same = prevOut != null && prevOut === st.out; W.cmpOut = st.out; W.cmp.n = (W.cmpN = (W.cmpN || 0) + 1); W.cmp.at = new Date().toLocaleTimeString('vi-VN'); W.cmp.code = W.review ? st.reviewCode : st.code; W.cmpStale = false; if (st.status !== 'done') st.status = 'doing'; st.attempts = (st.attempts || 0) + (W.cmp.ok ? 0 : 1); if (!W.cmp.ok && !W.cmp.same) { st.wrong = (st.wrong || 0) + 1; const wd = (st.wd ||= {}); wd[today()] = (wd[today()] || 0) + 1; logWrong(st, { line: W.cmp.line + 1, exp: W.cmp.exp, act: W.cmp.act, code: W.cmp.code, out: st.out, ls: e.parts?.[Math.min(W.cmp.line, e.parts.length - 1)] }); } save(); return renderEx(); }
  if ('clearOut' in d) { st.out = ''; save(); renderEx(); $('#out')?.focus(); return; }
  if ('finish' in d) { if (W.review && W.cmp && !W.cmp.ok) W.reviewWrong = true; return finishEx(e); }
  if ('taskDone' in d) return finishEx(e);
});
function answerQuiz(e, st, i) {
  const hw = scored(e);
  if (i === e.answer) {
    if (W.review) { W.qDone = true; W.reviewWrong = (W.wrong || []).length > 0; finishEx(e); return; }
    const qp = hw ? (st.quizWrong === 1 ? .5 : 0) : 0;
    W.wrongMsg = ''; finishEx(e, { quizPenalty: qp }); return;
  }
  W.wrong = [...(W.wrong || []), i];
  if (W.review) { W.reviewWrong = true; W.wrongMsg = 'Chưa đúng, thử lại.'; return renderEx(); }
  st.quizWrong = (st.quizWrong || 0) + 1; st.attempts = (st.attempts || 0) + 1; st.status = 'doing';
  logWrong(st, { q: 1, act: e.options[i] });
  if (hw && st.quizWrong >= 2) { W.wrongMsg = 'Sai lần thứ hai — đáp án đúng được đánh dấu bên trên. Bài tính 0 điểm và sẽ quay lại ở lượt ôn.'; save(); finishEx(e, { forceZero: true }); return; }
  W.wrongMsg = hw ? 'Chưa đúng. Còn 1 lần thử (nếu đúng ở lần này, bài được một nửa số điểm).' : 'Chưa đúng, đọc lại đoạn code và thử đáp án khác.';
  save(); renderEx();
}
document.addEventListener('input', ev => {
  const t = ev.target;
  if (W && t.id === 'code') { const st = exS(W.id); if (W.review) st.reviewCode = t.value; else st.code = t.value; if (st.status === 'new') st.status = 'doing'; st.savedAt = new Date().toLocaleTimeString('vi-VN', { hour: '2-digit', minute: '2-digit' }); const s = $('#saved-at'); if (s) s.textContent = 'Đã lưu ' + st.savedAt; save(); }
  if (W && t.id === 'out') { exS(W.id).out = t.value; save(); }
  if (W && W.cmp && !W.cmpStale && (t.id === 'out' || t.id === 'code')) { W.cmpStale = true; const c = $('#cmp'); if (c) c.innerHTML = cmpHTML(W.cmp, true); const f = $('[data-finish]'); const st = exS(W.id); if (f && !(W.review ? W.ran : st.ran)) f.disabled = true; }
  if (W && t.dataset.note) { const st = exS(W.id); (st.note ||= {})[t.dataset.note] = t.value; save(); }
  if (t.dataset.tcode) { const a = testStatus().attempt; a.codeText[t.dataset.tcode] = t.value; save(); }
  if (t.dataset.unote) { ltS(uId(UL.n))[t.dataset.unote] = t.value; syncTrack(); persist(); } // luu ngay tren may; len kho chung khi roi o (su kien change)
  if (t.dataset.gt) { ltS('gt' + t.dataset.gt).nhap = t.value; $('[data-gt-gui]').disabled = !gtGuiDuoc(t.dataset.gt); syncTrack(); persist(); } // ban nhap chi luu tren may, len kho chung cung lan luu ke tiep
  if (t.id === 'set-name') { S.settings.name = t.value; save(); }
  if (t.classList.contains('doi-r')) { const f = t.closest('.doi'), v = +t.value, e = v <= 3 ? 'l' : v >= 97 ? 'r' : '';
    f.style.setProperty('--p', v + '%'); f.dataset.edge = e; f.querySelector('.doi-knob').textContent = e === 'l' ? '\u203a' : e === 'r' ? '\u2039' : '\u2039\u203a'; }
});
// O output: dan vao luon THAY toan bo noi dung cu (tranh dan noi tiep sau output lan truoc roi so mai van sai).
document.addEventListener('paste', ev => {
  const t = ev.target; if (!W || t.id !== 'out' || !t.value.trim()) return;
  if (t.selectionStart === 0 && t.selectionEnd === t.value.length) return;
  const txt = ev.clipboardData?.getData('text'); if (txt == null || txt === '') return;
  ev.preventDefault(); t.value = txt; t.selectionStart = t.selectionEnd = txt.length;
  t.dispatchEvent(new Event('input', { bubbles: true }));
});
document.addEventListener('change', async ev => {
  const t = ev.target;
  if (t.dataset.unote) return save();
  if (t.dataset.udone) { const [uid, id] = t.dataset.udone.split(':'), dat = (u, i) => { const m = (ltS(u).done ||= {}); if (t.checked) m[i] = today(); else delete m[i]; }, lien = gLien(uid, id); dat(uid, id); if (lien) dat(...lien); save(true); t.closest('.ustep').classList.toggle('done', t.checked); if (uid === 'ugame' && UPAGES[curHash()]) { uGame(); $(`[data-udone="${uid}:${id}"]`)?.focus({ preventScroll: true }); } if (uid === 'um3' && curHash() === 'u-match3') { const y = scrollY; DuAnLop.ve(); scrollTo(0, y); $(`[data-udone="um3:${id}"]`)?.focus({ preventScroll: true }); } return uProgress(); }
  if (t.id === 'el-date') { EL.d = t.value || today(); return renderErrLog(); }
  if (t.id === 'el-ex') { EL.id = t.value; return renderErrLog(); }
  if (t.id === 'el-k') { EL.k = t.value; return renderErrLog(); }
  if (t.id === 'el-ls') { EL.ls = t.value; return renderErrLog(); }
  if (W && t.id === 'ran') { const st = exS(W.id); if (W.review) W.ran = t.checked; else st.ran = t.checked; save(); const f = $('[data-finish]'); if (f) f.disabled = !((t.checked || (W.cmp?.ok && !W.cmpStale)) && (st.status !== 'done' || W.review)); return; }
  if (W && t.id === 'claude-ok') { exS(W.id).claude = t.checked; save(); return; }
  if (W && t.dataset.step != null) { const st = exS(W.id); (st.steps ||= [])[Number(t.dataset.step)] = t.checked; if (st.status === 'new') st.status = 'doing'; save(); const f = $('[data-task-done]'); if (f) f.disabled = !(EX[W.id].steps.every((_, i) => st.steps[i]) && st.status !== 'done'); return; }
  if (t.dataset.tscore) { const a = testStatus().attempt; a.codeScore[t.dataset.tscore] = t.value; save(); return; }
  if (t.id === 'set-time') { S.settings.reminder = t.value || '20:00'; S.notified = ''; save(); }
  if (t.id === 'set-theme') { S.settings.theme = t.value; applyTheme(); save(); }
  if (t.id === 'set-notify') {
    if (t.checked && typeof Notification !== 'undefined' && Notification.permission !== 'granted') {
      try { const p = await Notification.requestPermission(); if (p !== 'granted') { t.checked = false; toast('Trình duyệt không cho phép thông báo'); } } catch (e) { t.checked = false; }
    }
    S.settings.notify = t.checked; save();
  }
  if (t.id === 'import-file' && t.files[0]) { importData(await t.files[0].text()); t.value = ''; }
});
document.addEventListener('keydown', ev => {
  if (ev.key === 'Escape' && !$('#modal').hidden) closeModal();
  if ((ev.key === 'ArrowRight' || ev.key === 'ArrowLeft') && !ev.altKey && !ev.ctrlKey && !ev.metaKey && ev.target.closest?.('.chay')) { // mui ten phai/trai khi dang o trong khung chay tung dong
    const x = ev.target.closest('.chay').querySelector(`[data-chay-go=${ev.key === 'ArrowRight' ? 'tiep' : 'lui'}]`); if (!x.disabled) { ev.preventDefault(); x.click(); } }
  if (ev.key === 'Tab' && ev.target.classList?.contains('code') && !ev.shiftKey) {
    ev.preventDefault(); const t = ev.target, s = t.selectionStart;
    t.value = t.value.slice(0, s) + '    ' + t.value.slice(t.selectionEnd); t.selectionStart = t.selectionEnd = s + 4;
    t.dispatchEvent(new Event('input', { bubbles: true }));
  }
  if (ev.key === 'Enter' && (ev.ctrlKey || ev.metaKey) && W) { const f = $('[data-finish]:not(:disabled)'); if (f) f.click(); }
});
$('#modal').addEventListener('click', ev => { if (ev.target.id === 'modal') closeModal(); });
function exportText() { return JSON.stringify({ app: 'luyen-csharp', exportedAt: new Date().toISOString(), state: S }, null, 1); }
function thayTienDo(st) { // Xoa toan bo, Nhap file, khoi phuc ban sao luu: ban nay thay the moi thu cu tren moi may
  const cu = S; S = Object.assign(blank(), st); syncMarkFresh(cu); save(true); applyTheme();
}
SaoLuu.batDau({ esc, modal, closeModal, toast, uDate, fmtLong, tenBai: id => EX[id]?.title || '', tenHoc: id => LS[id]?.title || id, S: () => S, tat: () => !!SY.off,
  async khoiPhuc(st) { // tra ve '' neu xong, khong thi la ly do
    await syncNow({ pull: true }); // lay va gui not moi thay doi truoc, de may chu giu lai duoc ban day du
    if (SY.err) return 'Chưa nối được với kho tiến độ nên chưa khôi phục. Hãy thử lại sau.';
    thayTienDo(st); await syncNow(); route();
    return SY.err ? 'Máy này đã quay lại bản cũ nhưng chưa ghi được lên mạng. Trang sẽ tự gửi lại khi có mạng.' : '';
  } });
async function importData(txt) {
  try {
    const j = JSON.parse(txt); if (j.app !== 'luyen-csharp' || !j.state) throw new Error('sai');
    await syncNow({ pull: true }); // gui not thay doi truoc, de may chu giu lai duoc ban day du
    thayTienDo(j.state); toast('Đã nhập tiến độ'); $('#backup-box').innerHTML = ''; route();
  } catch (e) { toast('Dữ liệu không hợp lệ — hãy dùng file xuất từ Luyện C#'); }
}

/* ---------- Dong bo giua cac may (api/sync.js + Vercel Blob) ----------
   Moi muc nho (ex.<id>, lessons.<id>, days.<ngay>, log.<ngay>, tests.<thang>, settings...) co thoi diem sua trong S._mt.
   Khi gop 2 ban: muc nao sua sau thi thang; log va unlocked thi hop lai; bai da tung xong khong bao gio bi ban "chua lam" de len.
   "Xoa toan bo" / "Nhap file" / khoi phuc ban sao luu dat S._resetAt: muc nao sua truoc moc do o may khac se bi bo. */
const SYNC_KEY = 'luyen-csharp:sync';
const SY = (() => { try { return JSON.parse(localStorage.getItem(SYNC_KEY)) || {}; } catch (e) { return {}; } })();
const syncKeep = () => { try { localStorage.setItem(SYNC_KEY, JSON.stringify(SY)); } catch (e) { /* bo qua */ } };
const SY_MAPS = ['ex', 'lessons', 'lt', 'days', 'tests', 'log'];
const SY_SCAL = ['settings', 'unlocked', 'learnLevel', 'hwFilter', 'notified'];
function syncParts(st) {
  const o = {};
  for (const m of SY_MAPS) for (const k in (st[m] || {})) o[m + '.' + k] = JSON.stringify(st[m][k]);
  for (const k of SY_SCAL) o[k] = JSON.stringify(st[k] ?? null);
  return o;
}
let syncSnap = syncParts(S);
function syncTrack() {
  const now = syncParts(S), t = Math.max(Date.now(), S._resetAt || 0), mt = (S._mt ||= {});
  for (const k in now) if (now[k] !== syncSnap[k]) mt[k] = t;
  syncSnap = now;
}
function syncMarkFresh(cu) { // cu: ban vua bi thay. Moc moi phai lon hon moi moc trong do, ke ca khi dong ho may khac chay nhanh
  const t = Math.max(Date.now(), ...[cu._resetAt, ...Object.values(cu._mt || {})].map(x => (+x || 0) + 1)); S._resetAt = t; S._mt = {};
  for (const k in syncParts(S)) S._mt[k] = t;
  syncSnap = syncParts(S);
}
const mtOf = (st, k) => (st._mt && st._mt[k]) || 0;
function syncPick(m, a, b, ta, tb) {
  if (m === 'ex') {
    const fa = !!(a.firstDone || a.status === 'done'), fb = !!(b.firstDone || b.status === 'done');
    if (fa !== fb) return fa ? a : b; // khong de mat bai da xong
  }
  if (m === 'days' && !!a.met !== !!b.met) return a.met ? a : b; // ngay da dat muc tieu van giu
  if (m === 'lessons') return (b || '') < (a || '') ? b : a; // giu ngay hoc dau tien
  if (m === 'tests') { // hai may cung lam bai kiem tra: giu moi lan lam, cung mot lan thi ban da nop thang
    const [cu, moi] = tb > ta ? [a, b] : [b, a], by = new Map();
    for (const x of [...(cu.attempts || []), ...(moi.attempts || [])]) if (!by.get(x.started)?.submitted || x.submitted) by.set(x.started, x);
    return { ...moi, attempts: [...by.values()].sort((x, y) => x.started - y.started) };
  }
  if (ta || tb) return m === 'lt' || m === 'ex' ? gopGio(tb > ta ? b : a, tb > ta ? a : b) : tb > ta ? b : a;
  if (m === 'ex') return ((b.lastDone || '') > (a.lastDone || '') || (b.attempts || 0) > (a.attempts || 0) || (b.timeSec || 0) > (a.timeSec || 0) || (b.wrong || 0) > (a.wrong || 0)) ? b : a;
  if (m === 'lt') return (b.sec || 0) > (a.sec || 0) ? b : a;
  if (m === 'lessons') return (b || '') < (a || '') ? b : a;
  return a;
}
// So giay chi tang, nen khi gop thi lay so lon hon: ban sua sau thang o moi thu khac ma van khong mat gio hoc chua kip luu cua ban kia
function gopGio(moi, cu) {
  let r = moi;
  for (const k of ['sec', 'timeSec']) if ((cu[k] || 0) > (r[k] || 0)) r = { ...r, [k]: cu[k] };
  for (const k of ['dsec', 'hsec', 'tg']) for (const d in cu[k] || {}) if (cu[k][d] > (r[k]?.[d] || 0)) r = { ...r, [k]: { ...r[k], [d]: cu[k][d] } };
  return r;
}
function mergeStates(L, R) {
  const rs = Math.max(L._resetAt || 0, R._resetAt || 0);
  const alive = (st, k) => !rs || mtOf(st, k) >= rs;
  const out = Object.assign(blank(), L, { _mt: {}, _resetAt: rs || undefined });
  for (const m of SY_MAPS) {
    const res = {}, a0 = L[m] || {}, b0 = R[m] || {};
    for (const id of new Set([...Object.keys(a0), ...Object.keys(b0)])) {
      const k = m + '.' + id, a = a0[id], b = b0[id], ta = mtOf(L, k), tb = mtOf(R, k);
      const okA = a !== undefined && alive(L, k), okB = b !== undefined && alive(R, k);
      if (!okA && !okB) continue;
      let v;
      if (!okB) v = a; else if (!okA) v = b;
      else if (m === 'log') v = [...new Set([...a, ...b])];
      else v = syncPick(m, a, b, ta, tb);
      res[id] = v;
      const t = Math.max(okA ? ta : 0, okB ? tb : 0); if (t) out._mt[k] = t;
    }
    out[m] = res;
  }
  for (const k of SY_SCAL) {
    const ta = mtOf(L, k), tb = mtOf(R, k), okA = alive(L, k), okB = k in R && alive(R, k);
    if (k === 'unlocked') out.unlocked = [...new Set([...(okA ? L.unlocked || [] : []), ...(okB ? R.unlocked || [] : [])])].sort((x, y) => x - y);
    else out[k] = okB && (!okA || tb > ta || (!ta && !tb)) ? R[k] : L[k]; // chua ben nao sua: ban tren kho thang, de trinh duyet moi khong ghi de ten va ngay bat dau
    if (k === 'settings' && okA && okB && R[k]?.startDate < out[k].startDate) out[k] = { ...out[k], startDate: R[k].startDate };
    const t = Math.max(okA ? ta : 0, okB ? tb : 0); if (t) out._mt[k] = t;
  }
  if (!out._resetAt) delete out._resetAt;
  return out;
}
function canon(v) { // chuoi JSON co thu tu khoa co dinh, de so sanh 2 ban
  if (Array.isArray(v)) return '[' + v.map(canon).join(',') + ']';
  if (v && typeof v === 'object') return '{' + Object.keys(v).sort().filter(k => v[k] !== undefined).map(k => JSON.stringify(k) + ':' + canon(v[k])).join(',') + '}';
  return JSON.stringify(v ?? null);
}
const stHash = st => String(hashStr(canon(st)));
/* ---- Nhip ghi len kho chung ----
   Blob mien phi 2.000 luot ghi moi thang, qua thi kho bi khoa 30 ngay. Hoc voi Rider/Unity phai doi cua so lien tuc, nen khong ghi moi lan doi:
     xong  vua xong mot viec (save(true)): ghi sau khoang 20 giay
     nhap  dang go code, ghi chu, tick: 3 phut mot lan; roi tab thi 1 phut la ghi
     gio   chi co dong ho hoc chay: 10 phut mot lan
   Ngay nao ghi nhieu, hoac thang sap het luot, thi gian ra. Moi thay doi van nam ngay tren may, khong cho kho chung. */
const CHI_GIO = new Set(['sec', 'timeSec', 'dsec', 'hsec', 'tg', '_mt', 'learnLevel', 'hwFilter']);
const viecHash = st => stHash(JSON.parse(JSON.stringify(st, (k, v) => CHI_GIO.has(k) ? undefined : v)));
const NHIP = [[0, { xong: 20, nhap: 180, gio: 600 }], [25, { xong: 120, nhap: 360, gio: 1200 }], [40, { xong: 900, nhap: 1800, gio: 3600 }]]; // tu luot thu may trong ngay cua may nay -> giay
const CHAT_THANG = 1500; // thang da ghi chung nay luot thi chuyen han sang nhip thua nhat
const thangLuot = () => SY.luot?.t === ym(today()) ? SY.luot.n : 0;
const coViecMoi = () => !!SY.gap || viecHash(S) !== SY.viec;
function choGhi() { // con bao nhieu ms nua moi nen ghi; 0 = ghi duoc
  const n = thangLuot() >= CHAT_THANG ? Infinity : SY.ngay === today() ? SY.n || 0 : 0, muc = NHIP.findLast(([tu]) => n >= tu)[1];
  let s = SY.gap ? muc.xong : coViecMoi() ? muc.nhap : muc.gio;
  if (document.visibilityState === 'hidden' && s === NHIP[0][1].nhap) s = 60;
  const qua = Date.now() - (SY.put || 0); // am = dong ho may vua bi chinh lui
  return qua < 0 ? 0 : Math.max(0, s * 1000 - qua);
}
function syncApply(m) { // dua ban da gop vao S, giu nguyen doi tuong bai tap dang mo
  for (const sec of ['ex', 'tests', 'days']) for (const id in m[sec]) {
    const cur = S[sec]?.[id], nv = m[sec][id];
    if (cur && nv && cur !== nv && typeof cur === 'object') { const copy = JSON.parse(JSON.stringify(nv)); for (const k of Object.keys(cur)) delete cur[k]; Object.assign(cur, copy); m[sec][id] = cur; }
  }
  for (const k of Object.keys(S)) if (!(k in m)) delete S[k];
  Object.assign(S, m);
  syncSnap = syncParts(S);
  persist();
}
let syncT = 0, syncBusy = null, syncLastPull = 0;
const SYNC_DELAY = 15e3; // gom cac thay doi trong 15 giay thanh 1 lan luu len may chu
function syncSchedule(ms = SYNC_DELAY) { if (SY.off) return; clearTimeout(syncT); syncT = setTimeout(() => syncNow(), ms); }
async function syncApi(method, body, keepalive, code) {
  const r = await fetch('/api/sync', { method, cache: 'no-store', keepalive: !!keepalive,
    headers: Object.assign({ 'content-type': 'application/json' }, code ? { 'x-sync-key': code } : {}), body: body ? JSON.stringify(body) : undefined });
  let j = {}; try { j = await r.json(); } catch (e) { /* khong phai JSON */ }
  return { status: r.status, j };
}
async function syncNow(o = {}) {
  if (SY.off) return false;
  while (syncBusy) await syncBusy.catch(() => {});
  clearTimeout(syncT); clearTimeout(saveT); syncTrack(); persist();
  const run = (async () => {
    let changed = false, lien = false; // lien: co noi voi may chu trong lan nay
    if (o.pull || !SY.etag) {
      syncLastPull = Date.now();
      const { status, j } = await syncApi('GET');
      if (status !== 200) throw new Error(j.error || 'Máy chủ trả lỗi ' + status);
      lien = true;
      if (!j.state) { SY.etag = null; SY.pushed = null; }
      else if (j.etag !== SY.etag) {
        const before = stHash(S); syncApply(mergeStates(S, j.state));
        changed = stHash(S) !== before; SY.etag = j.etag; SY.pushed = stHash(j.state); SY.viec = viecHash(j.state);
      }
      SY.luot = j.luot || SY.luot;
    }
    for (let i = 0; i < 4; i++) {
      const h = stHash(S);
      if (h === SY.pushed) { SY.gap = 0; break; }
      const cho = o.ui || o.ep || i ? 0 : choGhi();
      if (cho) { syncSchedule(cho); break; }
      const viec = viecHash(S), gap = SY.gap; SY.gap = 0; // dang gui ma co viec moi xong thi save(true) dat lai
      const { status, j } = await syncApi('PUT', { state: S, base: SY.etag || null }, o.keepalive).catch(e => { SY.gap ||= gap; throw e; });
      if (status === 200) {
        lien = true; Object.assign(SY, { etag: j.etag, pushed: h, viec, put: Date.now(), n: SY.ngay === today() ? (SY.n || 0) + 1 : 1, ngay: today(), luot: j.luot || SY.luot }); break;
      }
      SY.gap ||= gap;
      if (status === 409 && j.state) { // may khac vua luu: gop roi thu lai
        const before = stHash(S); syncApply(mergeStates(S, j.state));
        changed = changed || stHash(S) !== before; SY.etag = j.etag; SY.pushed = stHash(j.state); SY.viec = viecHash(j.state); continue;
      }
      throw new Error(j.error || 'Máy chủ trả lỗi ' + status);
    }
    if (lien) { SY.at = new Date().toISOString(); SY.err = ''; }
    return changed;
  })();
  syncBusy = run;
  try {
    const changed = await run;
    syncKeep();
    if (changed) { if (!W && !N10 && !KiemTra.dangLam() && !document.activeElement?.closest('#v-lesson textarea, #v-ulesson textarea, #v-upage textarea, #v-upage input, #v-zombie textarea')) route(); else toast('Đã nhận tiến độ mới từ máy khác'); }
    else if (o.ui) toast('Đã đồng bộ');
    return changed;
  } catch (e) {
    SY.err = navigator.onLine === false ? 'Đang mất mạng — tiến độ vẫn lưu trên máy này và sẽ tự đồng bộ khi có mạng.' : String(e.message || e);
    syncKeep(); if (o.ui) toast('Chưa đồng bộ được');
    return false;
  } finally {
    if (syncBusy === run) syncBusy = null;
    syncFlash();
    if (location.hash === '#settings') renderSync();
  }
}
async function syncMigrateCode() { // ban truoc dung "ma dong bo": gop tien do cua ma cu vao kho chung roi bo ma
  try {
    const { status, j } = await syncApi('GET', null, false, SY.code);
    if (status !== 200) return;
    if (j.state) { syncApply(mergeStates(S, j.state)); if (!W && !N10 && !KiemTra.dangLam()) route(); }
    delete SY.code; SY.etag = null; SY.pushed = null; syncKeep();
  } catch (e) { /* mat mang: lan sau thu lai */ }
}
function syncFlash() { // loi luu len kho chung (khong phai mat mang) thi bao ngay o dau trang, de khong am tham lech tien do giua cac may
  const f = $('#sync-flash'); if (!f) return;
  const bad = !SY.off && SY.err && navigator.onLine !== false;
  f.hidden = !bad;
  if (bad) f.innerHTML = `Chưa lưu được tiến độ lên mạng (${esc(SY.err)}). Tiến độ vẫn nằm trên máy này; máy khác sẽ chưa thấy. <button class="btn small" data-sync-now>Thử lại</button>`;
}
function renderSync() {
  const box = $('#sync-box'); if (!box) return;
  if (SY.off) {
    box.innerHTML = `<p class="muted" style="max-width:68ch;margin-top:0">Đồng bộ đang tắt trên máy này: tiến độ chỉ lưu trong trình duyệt này.</p><div class="row"><button class="btn small" data-sync-on>Bật lại đồng bộ</button></div>`;
    return;
  }
  const when = SY.at ? new Date(SY.at).toLocaleString('vi-VN', { hour: '2-digit', minute: '2-digit', day: '2-digit', month: '2-digit' }) : '';
  const st = SY.err ? `<div class="notice warn" style="margin:10px 0 0">${esc(SY.err)}</div>` : `<p class="muted" style="margin:8px 0 0">${syncBusy ? 'Đang đồng bộ…' : when ? 'Đã đồng bộ lúc ' + when + '.' : 'Chưa đồng bộ lần nào.'}${!syncBusy && when && stHash(S) !== SY.pushed ? ' Có thay đổi mới trên máy này, trang sẽ tự lưu trong ít phút.' : ''}</p>`;
  const luot = SY.luot?.t === ym(today()) ? `<p class="muted" style="margin:4px 0 0">Đã dùng khoảng ${SY.luot.n.toLocaleString('vi-VN')} trong 2.000 lượt lưu miễn phí của tháng này${SY.luot.tu.endsWith('-01') ? '' : ` (đếm từ ngày ${+SY.luot.tu.slice(8)}/${+SY.luot.tu.slice(5, 7)})`}. Sắp hết thì trang tự lưu thưa hơn.</p>` : '';
  box.innerHTML = `<p class="muted" style="max-width:68ch;margin-top:0">Tự động: mở trang trên máy nào cũng có đủ tiến độ. Trang tải bản mới nhất khi mở hoặc quay lại tab. Làm xong một bài thì tự lưu lên mạng ngay, còn giờ học và ghi chú đang gõ thì vài phút lưu một lần. Mất mạng vẫn học bình thường, có mạng lại sẽ tự gộp.</p>
    <div class="row"><button class="btn small" data-sync-now>Đồng bộ ngay</button><button class="btn small ghost" data-sync-off>Tắt đồng bộ trên máy này</button></div>${st}${luot}`;
}
function roiTab(dong) {
  if (SY.off) return;
  clearTimeout(saveT); syncTrack(); persist(); syncKeep();
  if (stHash(S) === SY.pushed) return;
  const ep = dong && (coViecMoi() || Date.now() - (SY.put || 0) > 300e3), cho = choGhi();
  if (ep || !cho) syncNow({ ep, keepalive: new Blob([JSON.stringify(S)]).size < 60000 }); else syncSchedule(cho);
}
function syncStart() {
  const pullIfStale = () => { if (!SY.off && document.visibilityState === 'visible' && Date.now() - syncLastPull > 20e3) syncNow({ pull: true }); };
  document.addEventListener('visibilitychange', () => {
    if (document.visibilityState === 'hidden') roiTab();
    else pullIfStale();
  });
  window.addEventListener('pagehide', () => roiTab(true)); // dong tab: viec vua lam phai len kho, gio hoc thi chi gui khi da tich tu 5 phut
  window.addEventListener('focus', pullIfStale);
  window.addEventListener('online', () => { if (!SY.off) syncNow({ pull: true }); });
  if (SY.off) return;
  (SY.code ? syncMigrateCode() : Promise.resolve()).then(() => { if (SY.err || Date.now() - syncLastPull > 5e3) syncNow({ pull: true }); }); // vua tai luc mo trang thi thoi
}

/* ---------- Khoi dong ---------- */
async function boot() {
  applyTheme(); flash();
  try {
    const r = await fetch('data/lessons.json', { cache: 'no-cache' });
    if (!r.ok) throw new Error(r.status);
    D = await r.json();
  } catch (e) {
    $('#v-today').innerHTML = '<div class="notice warn">Không tải được dữ liệu bài học (data/lessons.json). Nếu bạn mở file trực tiếp trên máy, hãy chạy qua một web server hoặc mở bản đã deploy.</div>'; return;
  }
  const [kh, br, lu, ul, gu, nx, nh, m3] = await Promise.all(['data/ke-hoach.json', 'data/bai-rieng.json', 'data/lich-unity.json', 'data/unity-lessons.json', 'data/game-unity.json', 'data/nhan-xet.json', 'data/nhanh.json', 'data/match3.json'].map(u => fetch(u, { cache: 'no-cache' }).then(r => r.ok ? r.json() : null).catch(() => null)));
  if (kh?.plans) K = kh;
  NX = nx?.nx || {};
  D.lichUnity = lu?.buoi ? lu : null;
  D.unity = ul || {};
  D.game = gu?.moc ? gu : null;
  D.match3 = m3?.moc ? m3 : null;
  D.nhanh = nh?.cau ? nh : null;
  D.custom = br?.exercises || [];
  for (const L of D.levels) LV[L.n] = L;
  for (const l of D.lessons) LS[l.id] = l;
  for (const e of D.exercises) EX[e.id] = e;
  expandDrills();
  for (const c of D.custom) EX[c.id] = { pasteCheck: true, hints: [], difficulty: 1, ...c, part: 'drill', tpl: c.id, needs: c.needs || [c.lesson], level: LS[c.lesson]?.level ?? 0, custom: true };
  if (S.learnLevel == null || !LV[S.learnLevel]) S.learnLevel = currentLevel();
  KiemTra.batDau({ hang, S: () => S, D: () => D, EX: () => EX, LV: n => LV[n], LS: l => LS[l], esc, md, inline, codeBlock, expectHTML, toast, today, dstr, addDays, rng, shuffle, exS, ltS, logDone, logWrong, compareOut, hashFor, keyOf, lessonDone, levelUnlocked, levelComplete, route,
    phan: (id, i) => { const p = EX[id]?.parts; return p?.[Math.min(i, p.length - 1)]; }, xongBai: () => { refreshMet(); save(true); renderMeta(); } });
  GameChu.batDau({ hang, S: () => S, LV: n => LV[n], LS: l => LS[l], $, esc, md, inline, hl, codeBlock, expectHTML, compareOut, toast, copyText, today, ltS, lessonDone, save });
  // trinh duyet moi tinh: cho tien do ve truoc (toi da 4 giay), neu khong se lap ke hoach ngay cho nguoi chua hoc gi roi ghi de len kho
  if (!SY.off && !SY.etag && !SY.code) await Promise.race([syncNow({ pull: true }), new Promise(r => setTimeout(r, 4000))]);
  applyTheme(); // giao dien sang/toi vua tai ve tu kho chung
  window.addEventListener('hashchange', route);
  route();
  startTimer();
  syncStart();
  setInterval(() => { tickCountdown(); checkReminder(); unityTick(); }, 30e3);
  unityTick();
  checkReminder();
  // doi ngay luc nua dem khi tab van mo
  let dayNow = today();
  setInterval(() => { if (today() !== dayNow) { dayNow = today(); if (!W && !N10 && !KiemTra.dangLam()) route(); } }, 60e3);
}
boot();
}
