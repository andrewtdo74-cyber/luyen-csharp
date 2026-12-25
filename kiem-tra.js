/* Kiem tra cuoi level (#test-<level>): trac nghiem tu data/kiem-tra.json + bai code boc tu kho bai luyen, co gio, khong goi y.
   Dang lam thi chi luu tren may nay (localStorage, khong vao kho chung); nop bai moi ghi MOT lan vao S.tests['L<n>'] = { attempts }.
   Dat thi thay dieu kien "ti le bai con van de" khi mo level ke tiep; bai hoc chua chac duoc uu tien 3 ngay sau (ke-hoach.js doc a.yeu). */
(root => {
'use strict';
const KEY = 'luyen-csharp:kiem-tra', CHO_LAM_LAI = 3, DAT = 70, CHAC = 0.75, CODE_NANG = 3; // mot bai code nang bang 3 cau trac nghiem khi xet tung bai hoc
const phut = n => n <= 2 ? 25 : n <= 6 ? 35 : n === 13 ? 60 : n <= 12 ? 45 : 50;
let C, Q = null, lam = null, dong = 0; // C: ham dung chung cua app.js; Q: { ma cau: cau }; lam: bai dang lam

/* ---------- Chon de, cham (khong dung DOM) ---------- */
const lan = (S, n) => S.tests['L' + n]?.attempts || [];
function chonDe(S, D, EX, n, r, shuffle) {
  const cu = lan(S, n), dem = k => cu.reduce((m, a) => { for (const x of a[k]) m[x] = (m[x] || 0) + 1; return m; }, {});
  const daHoi = dem('quiz'), daCode = {}; for (const [id, k] of Object.entries(dem('code'))) { const t = EX[id]?.tpl; daCode[t] = (daCode[t] || 0) + k; }
  const bai = D.levels.find(L => L.n === n).lessons, moiBai = bai.length > 2 ? 2 : 3;
  const quiz = bai.flatMap(l => shuffle(D.kiemTra.filter(q => q.ls === l), r).sort((a, b) => (daHoi[a.id] || 0) - (daHoi[b.id] || 0)).slice(0, moiBai).map(q => q.id));
  // bai code: moi bai hoc mot bai; level co 2 bai hoc thi them mot bai tong hop. Uu tien dang chua thi, boi canh chua gap.
  const giao = new Set(Object.values(S.days).flatMap(d => (d.plan || []).map(x => x.id).concat(d.drills || []))), code = [], mau = new Set();
  const lay = ds => {
    const t = shuffle(ds.filter(t => t.pasteCheck && !mau.has(t.id)), r).map(t => [t, (daCode[t.id] || 0) * 100 + (t.type === 'fix' ? 10 : 0) + (t.difficulty === 1 ? 5 : 0)]).sort((a, b) => a[1] - b[1])[0]?.[0];
    if (!t) return false;
    const ids = shuffle(t.vals.map((_, k) => `${t.id}.${k + 1}`), r);
    mau.add(t.id); code.push(ids.find(id => !giao.has(id) && !S.ex[id]) || ids[0]); return true;
  };
  for (const l of bai) lay(D.drills.filter(t => t.lesson === l && !t.mix));
  if (bai.length < 3 && !lay(D.drills.filter(t => t.mix && bai.includes(t.lesson)))) lay(D.drills.filter(t => !t.mix && t.lesson === bai[bai.length - 1]));
  return { quiz, code };
}
function cham(a, EX, soSanh) { // a = { quiz, code, ans, txt, out } -> them diem va ket qua tung bai hoc
  a.cs = {}; a.lech = {}; a.bai = {};
  for (const id of a.quiz) { const o = (a.bai[id.split('.')[0]] ||= { q: 0, qn: 0, c: null }); o.qn++; if (a.ans[id] === 0) o.q++; }
  for (const id of a.code) {
    const e = EX[id], out = (a.out[id] || '').trim(), k = out ? soSanh(out, e.expect) : null, d = !k ? 0 : k.ok ? 20 : k.near ? 10 : 0;
    a.cs[id] = d; if (k && !k.ok) a.lech[id] = { line: k.line + 1, exp: k.exp, act: k.act };
    if (!e.mix && a.bai[e.lesson]) { const o = a.bai[e.lesson]; o.c = Math.max(o.c ?? 0, d); }
  }
  const dung = a.quiz.filter(id => a.ans[id] === 0).length;
  a.qScore = Math.round(40 * dung / a.quiz.length); a.cScore = Math.round(60 * a.code.reduce((s, id) => s + a.cs[id], 0) / (20 * a.code.length));
  a.score = a.qScore + a.cScore; a.passed = a.score >= DAT && a.code.some(id => a.cs[id] === 20);
  for (const o of Object.values(a.bai)) o.ok = (o.q + CODE_NANG * (o.c ?? 0) / 20) / (o.qn + (o.c == null ? 0 : CODE_NANG)) >= CHAC;
  a.yeu = Object.keys(a.bai).filter(l => !a.bai[l].ok);
  return a;
}
function vi(o) { // vi sao bai hoc nay chac / chua chac
  const doc = o.q / o.qn >= 0.6, viet = o.c === 20;
  if (o.ok) return o.q < o.qn ? 'Tự viết được code. Xem lại câu trắc nghiệm sai bên dưới.' : o.c === 10 ? 'Hiểu đúng. Bài code chỉ sai cách trình bày.' : 'Đọc hiểu đúng và tự viết được code.';
  if (viet) return 'Viết được code nhưng còn đoán sai kết quả. Nên tập đọc code từng dòng.';
  if (doc) return o.c === 10 ? 'Code gần đúng, còn sai chữ hoa, dấu câu hoặc khoảng trắng, và còn nhầm câu trắc nghiệm.' : 'Đọc hiểu được nhưng chưa tự viết ra đúng. Nên viết thêm bài code.';
  return 'Cả đọc code lẫn viết code đều chưa chắc. Nên xem lại bài giảng trước rồi mới luyện.';
}

/* ---------- Trang thai ---------- */
const giu = () => { try { lam ? localStorage.setItem(KEY, JSON.stringify(lam)) : localStorage.removeItem(KEY); } catch (e) { /* bo nho bi chan: van lam duoc, chi mat khi dong trang */ } };
const conMs = () => Math.max(0, lam.started + lam.phut * 60e3 - Date.now());
const conChu = () => { const s = Math.ceil(conMs() / 1e3); return `${Math.floor(s / 60)}:${String(s % 60).padStart(2, '0')}`; };
const cuoi = n => lan(C.S(), n).slice(-1)[0];
function tinhTrang(n) { // { hoc: bai hoc chua xong, a: lan gan nhat, dat, lamDuoc, tu: ngay lam lai duoc }
  const L = C.LV(n), a = cuoi(n), hoc = L.lessons.filter(l => !C.lessonDone(l)), tu = a ? C.addDays(a.date, CHO_LAM_LAI) : null;
  return { hoc, a, dat: lan(C.S(), n).some(x => x.passed), tu, lamDuoc: !hoc.length && (!a || tu <= C.today()) };
}
const ddmm = d => `${d.slice(8)}/${d.slice(5, 7)}`;
const dangMo = () => location.hash.startsWith('#test-');

async function napCau() { // kho cau chi tai khi mo trang kiem tra
  if (Q) return true;
  try { const r = await fetch('data/kiem-tra.json', { cache: 'no-cache' }); C.D().kiemTra = await r.json(); Q = Object.fromEntries(C.D().kiemTra.map(q => [q.id, q])); return true; }
  catch (e) { return false; }
}
function batDauLam(n) {
  if (lam || !tinhTrang(n).lamDuoc) return ve(n);
  const de = chonDe(C.S(), C.D(), C.EX(), n, C.rng(`kt${n}:${Date.now()}`), C.shuffle);
  lam = { n, started: Date.now(), phut: phut(n), ...de, ans: {}, txt: {}, out: {} };
  giu(); dongHo(); ve(n); window.scrollTo(0, 0);
}
const daLam = () => Object.keys(lam.ans).length + lam.code.filter(id => (lam.out[id] || '').trim() || (lam.txt[id] || '').trim()).length;
function nop(hetGio) {
  const a = lam, S = C.S(), n = a.n, xong = Math.min(Date.now(), a.started + a.phut * 60e3), date = C.dstr(new Date(xong)), trong = !daLam();
  lam = null; giu(); clearInterval(dong);
  if (trong) { C.toast(hetGio ? 'Hết giờ. Bài để trống nên không tính là một lần làm.' : 'Bài để trống nên không tính là một lần làm.'); if (dangMo()) ve(n); return; }
  cham(a, C.EX(), C.compareOut);
  const phu = Math.max(1, Math.round((xong - a.started) / 1e3));
  Object.assign(a, { date, sec: phu, submitted: true });
  for (const id of a.code) { // bai sai: vao Nhat ky loi, code da viet duoc giu lai de lam tiep; bai dung thi khong can luu code
    const l = a.lech[id];
    if (l) { const st = C.exS(id); C.logWrong(st, { ...l, code: a.txt[id], out: a.out[id], ls: C.phan(id, l.line - 1) }); st.code ||= (a.txt[id] || '').slice(0, 4000); }
    if (a.cs[id] === 20) { delete a.txt[id]; delete a.out[id]; } else { a.txt[id] = (a.txt[id] || '').slice(0, 1500); a.out[id] = (a.out[id] || '').slice(0, 800); }
  }
  const T = (S.tests['L' + n] ||= { attempts: [] });
  for (const x of T.attempts) { delete x.txt; delete x.out; } // chi lan gan nhat giu code, de kho chung khong phinh
  T.attempts.push(a);
  const tg = C.ltS('kt' + n); tg.sec = (tg.sec || 0) + phu; (tg.dsec ||= {})[date] = (tg.dsec[date] || 0) + phu;
  C.logDone(`T:L${n}:${a.started}`, date); C.xongBai();
  if (hetGio) C.toast(`Hết giờ, đã tự nộp bài kiểm tra Level ${n}`);
  if (dangMo()) { if (location.hash === '#test-' + n) { ve(n); window.scrollTo(0, 0); } else location.hash = '#test-' + n; } else C.route();
}
function dongHo() {
  clearInterval(dong); if (!lam) return;
  dong = setInterval(() => {
    if (!lam) return clearInterval(dong);
    if (!conMs()) return nop(true);
    document.querySelectorAll('[data-kt-gio]').forEach(el => { el.textContent = conChu(); el.classList.toggle('gap', conMs() < 5 * 60e3); });
  }, 1000);
}

/* ---------- Ve ---------- */
const $v = () => document.querySelector('#v-test');
const thuTu = (a, id) => C.shuffle([0, 1, 2, 3], C.rng(a.started + id)); // thu tu dap an co dinh trong mot lan lam
const cauHoi = q => `<div class="md">${C.md(q.hoi)}</div>${q.code ? C.codeBlock(q.code, 'csharp') : ''}`;
const dau = (n, t) => `<a class="crumb" href="#learn" data-level="${n}">← Level ${n}</a><h1 class="kt-h1">${t}</h1>`;
async function ve(n) {
  const L = C.LV(n), v = $v();
  if (!L || !n) { v.innerHTML = '<div class="notice">Không có bài kiểm tra này. <a href="#learn">Về trang Học</a></div>'; return; }
  if (!Q) { v.innerHTML = '<p class="muted">Đang tải câu hỏi…</p>'; if (!await napCau()) { v.innerHTML = '<div class="notice warn">Không tải được câu hỏi. Kiểm tra mạng rồi tải lại trang.</div>'; return; } if (location.hash !== '#test-' + n) return; }
  if (lam && lam.n !== n) { v.innerHTML = `${dau(n, `Kiểm tra Level ${n}`)}<div class="notice">Bạn đang làm dở bài kiểm tra Level ${lam.n}. <a class="btn small" href="#test-${lam.n}">Làm tiếp</a></div>`; return; }
  v.innerHTML = lam ? veLam() : veGioiThieu(n);
  if (lam) demLai();
}
function veGioiThieu(n) {
  const { esc } = C, L = C.LV(n), t = tinhTrang(n), nq = L.lessons.length > 2 ? L.lessons.length * 2 : 6, nc = Math.max(3, L.lessons.length);
  const luat = `<ul class="kt-luat"><li><b>${phut(n)} phút</b>, hết giờ tự nộp. Đồng hồ vẫn chạy khi bạn đóng trang.</li><li><b>${nq} câu trắc nghiệm</b> (40 điểm) và <b>${nc} bài code</b> (60 điểm), chỉ trong kiến thức Level ${n}. Câu trắc nghiệm đều là câu mới.</li>
    <li>Viết và chạy code trong Rider, rồi dán code và kết quả chạy vào đây. Trang tự so kết quả khi nộp.</li><li>Không có gợi ý, bài giảng hay lời giải. Làm trên một máy từ đầu đến cuối.</li>
    <li>Đạt khi được từ ${DAT} điểm và có ít nhất một bài code đúng hoàn toàn. Chưa đạt thì không mất điểm hay level nào.</li></ul>`;
  const nut = `<button class="btn" data-kt="bat-dau" data-n="${n}">${t.a ? 'Làm lại với bộ câu khác' : 'Bắt đầu tính giờ'}</button>`;
  if (t.a) return ketQua(n, t, t.lamDuoc ? `<div class="card kt-gt"><h2>Làm lại</h2>${luat}${nut}</div>` : '');
  return `${dau(n, `Kiểm tra Level ${n}`)}<p class="muted kt-sub">${esc(L.name)}. Làm xong bạn biết bài học nào đã chắc, bài nào cần ôn trước khi lên level.</p>
    <div class="card kt-gt">${luat}${t.lamDuoc ? nut : `<div class="notice" style="margin:0">Học xong các bài này thì bài kiểm tra mở: ${t.hoc.map(l => `<a href="#lesson-${l}">${esc(C.LS(l).title)}</a>`).join(', ')}.</div>`}</div>`;
}
function veLam() {
  const { esc } = C, a = lam;
  const q = a.quiz.map((id, i) => `<fieldset class="panel kt-cau"><legend>Câu ${i + 1}</legend>${cauHoi(Q[id])}<div class="opts" role="radiogroup" aria-label="Câu ${i + 1}">${thuTu(a, id).map(j => `<button type="button" class="opt kt-opt" role="radio" aria-checked="${a.ans[id] === j}" data-kt-q="${id}" data-j="${j}">${esc(Q[id].chon[j])}</button>`).join('')}</div></fieldset>`).join('');
  const c = a.code.map((id, i) => { const e = C.EX()[id];
    return `<div class="panel kt-code"><h3>Bài code ${i + 1} · ${esc(e.title)}</h3><div class="ws"><div><div class="md">${C.md(e.task)}</div>${e.starter ? `<p class="kt-nhan">Code cần sửa</p>${C.codeBlock(e.starter, 'csharp')}` : ''}<p class="kt-nhan">Kết quả cần đạt${/\[\[/.test(e.expect) ? ' (tô vàng là phần bạn gõ khi chạy)' : ''}</p><div class="expect">${C.expectHTML(e.expect)}</div></div>
      <div><label class="f" for="kt-t${i}" style="margin-top:0">Code của bạn</label><textarea class="code kt-ta" id="kt-t${i}" spellcheck="false" data-kt-txt="${id}">${esc(a.txt[id] || '')}</textarea>
      <label class="f" for="kt-o${i}">Kết quả chạy trong Rider (chọn hết khung Run rồi dán vào)</label><textarea class="code out" id="kt-o${i}" spellcheck="false" data-kt-out="${id}">${esc(a.out[id] || '')}</textarea></div></div></div>`; }).join('');
  return `<div class="kt-top"><b>Kiểm tra Level ${a.n}</b><span class="muted" id="kt-dem"></span><span class="kt-gio" title="Thời gian còn lại"><span class="kt-an">Còn </span><span data-kt-gio>${conChu()}</span></span><button class="btn small" data-kt="nop">Nộp bài</button><div id="kt-hoi" role="status"></div></div>
    <h2 class="kt-h2">Trắc nghiệm</h2>${q}<h2 class="kt-h2">Bài code</h2>${c}<button class="btn" data-kt="nop" style="margin-top:18px">Nộp bài</button>`;
}
const thieu = () => ({ q: lam.quiz.filter(id => lam.ans[id] == null).length, c: lam.code.filter(id => !(lam.out[id] || '').trim()).length });
function demLai() { const el = document.querySelector('#kt-dem'), t = thieu(); if (el) el.textContent = `Trắc nghiệm ${lam.quiz.length - t.q}/${lam.quiz.length} · Code ${lam.code.length - t.c}/${lam.code.length}`; }
function hoiNop() {
  const t = thieu(); if (!t.q && !t.c) return nop();
  const chuaDan = lam.code.filter(id => (lam.txt[id] || '').trim() && !(lam.out[id] || '').trim()).length, ds = [t.q && `${t.q} câu trắc nghiệm chưa chọn`, t.c && `${t.c} bài code chưa dán kết quả chạy`].filter(Boolean).join(' và ');
  document.querySelector('#kt-hoi').innerHTML = `<div class="confirm">Còn ${ds}, các phần này tính 0 điểm.${chuaDan ? ' Bài chỉ có code mà thiếu kết quả chạy thì trang không chấm được.' : ''}<div class="row" style="margin-top:8px"><button class="btn small" data-kt="nop-luon">Vẫn nộp</button><button class="btn small ghost" data-kt="thoi">Làm tiếp</button></div></div>`;
  document.querySelector('[data-kt=thoi]').focus();
}
function buocTiep(n, a) {
  const { esc } = C, k = C.keyOf(n), sau = C.LV(n + 1), yeu = a.yeu.map(l => `"${esc(C.LS(l).title)}"`).join(', ');
  const on = a.yeu.length ? `${CHO_LAM_LAI} ngày tới, kế hoạch ở trang Hôm nay sẽ ưu tiên luyện ${yeu}.` : '';
  if (!a.passed) return `${on} ${C.today() < C.addDays(a.date, CHO_LAM_LAI) ? `Từ ngày ${ddmm(C.addDays(a.date, CHO_LAM_LAI))} bạn làm lại được, với bộ câu khác.` : ''}`;
  if (!sau) return `Đây là level cuối. ${on}`;
  if (C.levelUnlocked(n + 1)) return `Level ${n + 1} đã mở. ${on}`;
  return `Để mở Level ${n + 1}, bạn còn cần tự làm nhiệm vụ bắt buộc${k ? ` <a href="#${C.hashFor(k.id)}">${esc(k.id)} · ${esc(k.title)}</a>` : ''}. ${on}`;
}
function ketQua(n, t, lamLai) {
  const { esc, inline } = C, a = t.a, EX = C.EX(), ok = a.score >= DAT, sai = a.quiz.filter(id => a.ans[id] !== 0), dung = a.quiz.filter(id => a.ans[id] === 0);
  const bai = Object.entries(a.bai).map(([l, o]) => `<a class="item kt-bai" href="#lesson-${l}"><span class="chip ${o.ok ? 'ok' : 'bad'}">${o.ok ? 'Đã chắc' : 'Cần ôn'}</span><span><span class="t">${esc(C.LS(l).title)}</span><br><span class="s">${vi(o)}</span></span><span class="kt-so">Trắc nghiệm ${o.q}/${o.qn}${o.c == null ? '' : `<br>Code ${o.c}/20`}</span></a>`).join('');
  const cau = id => { const q = Q[id]; if (!q) return ''; const i = a.quiz.indexOf(id);
    return `<div class="panel"><h3>Câu ${i + 1} <span class="muted" style="font-weight:500">· ${esc(C.LS(q.ls).title)}</span></h3>${cauHoi(q)}<div class="opts">${thuTu(a, id).map(j => `<div class="opt ${j === 0 ? 'right' : j === a.ans[id] ? 'wrong' : 'mo'}">${esc(q.chon[j])}${j === 0 ? '<span class="kt-d">Đáp án đúng</span>' : j === a.ans[id] ? '<span class="kt-d">Bạn chọn</span>' : ''}</div>`).join('')}</div>${a.ans[id] == null ? '<p class="muted" style="margin:8px 0 0">Bạn chưa chọn câu này.</p>' : ''}<div class="res">${inline(q.sao)}</div></div>`; };
  const code = a.code.map((id, i) => { const e = EX[id], d = a.cs[id], x = a.lech[id]; if (!e) return '';
    return `<div class="panel"><h3>Bài code ${i + 1} · ${esc(e.title)} <span class="chip ${d === 20 ? 'ok' : d ? 'warn' : 'bad'}">${d === 20 ? 'Đúng' : d ? 'Gần đúng' : x ? 'Sai' : 'Chưa làm'} · ${d}/20</span></h3>${e.mix ? '<p class="muted" style="margin:0 0 8px">Bài ghép nhiều kiến thức của các level đã học.</p>' : ''}
      ${x ? `<div class="res bad" style="margin-top:0"><b>Khác ở dòng ${x.line}.</b><pre>Cần:     ${esc(x.exp)}\nBạn ra:  ${esc(x.act)}</pre>${d ? '<span class="muted">Chỉ sai chữ hoa, dấu câu, khoảng trắng hoặc dấu tiếng Việt, nên được nửa điểm.</span>' : ''}</div>` : ''}
      ${d < 20 && a.txt?.[id] ? `<details class="xtra"><summary>Code bạn đã nộp</summary>${C.codeBlock(a.txt[id], 'csharp')}</details>` : ''}${d < 20 ? `<div class="row" style="margin-top:10px"><a class="btn small ghost" href="#${C.hashFor(id)}">Làm lại bài này</a></div>` : ''}</div>`; }).join('');
  const truoc = lan(C.S(), n).slice(0, -1).reverse();
  return `${dau(n, `Kết quả kiểm tra Level ${n}`)}
    <div class="card kt-diem ${a.passed ? 'dat' : ''}"><div class="kt-to"><b>${a.score}</b><span>/100</span></div><div><b class="kt-kl">${a.passed ? 'Đạt' : 'Chưa đạt'}</b><p class="muted">Trắc nghiệm ${a.qScore}/40, code ${a.cScore}/60. Làm ngày ${ddmm(a.date)}, hết ${Math.max(1, Math.round(a.sec / 60))} phút.${ok && !a.passed ? ' Đủ điểm nhưng cần ít nhất một bài code đúng hoàn toàn.' : ''}</p><p>${buocTiep(n, a)}</p></div></div>
    <h2 class="kt-h2">Từng bài học</h2><div class="list">${bai}</div>${lamLai ? `<div style="margin-top:18px">${lamLai}</div>` : ''}
    <h2 class="kt-h2">Bài code</h2>${code}
    <h2 class="kt-h2">Trắc nghiệm</h2>${sai.map(cau).join('') || '<p class="muted">Bạn trả lời đúng tất cả.</p>'}${dung.length ? `<details class="xtra"><summary>Xem ${dung.length} câu đã đúng</summary>${dung.map(cau).join('')}</details>` : ''}
    ${truoc.length ? `<h2 class="kt-h2">Các lần trước</h2><p class="muted">${truoc.map(x => `Ngày ${ddmm(x.date)}: ${x.score}/100, ${x.passed ? 'đạt' : 'chưa đạt'}`).join('<br>')}</p>` : ''}`;
}
/* the o trang Hoc, duoi danh sach bai cua level */
function the(n) {
  if (!n) return '';
  const t = tinhTrang(n), chay = lam?.n === n;
  const s = chay ? 'Bạn đang làm dở.' : t.a ? `Lần gần nhất: ${t.a.score}/100, ${t.a.passed ? 'đạt' : 'chưa đạt'}.${t.a.yeu.length ? ` Cần ôn: ${t.a.yeu.map(l => C.esc(C.LS(l).title)).join(', ')}.` : ''}`
    : t.hoc.length ? `Mở khi học xong ${t.hoc.length === C.LV(n).lessons.length ? `${t.hoc.length} bài học của level` : `${t.hoc.length} bài học còn lại`}.` : `${phut(n)} phút, không gợi ý. Xong là biết bài nào đã chắc, bài nào cần ôn.`;
  return `<div class="card kt-the"><div><b>Bài kiểm tra Level ${n}</b>${t.dat ? ' <span class="chip ok">Đạt</span>' : ''}<p class="muted">${s}</p></div>${t.hoc.length && !t.a ? '' : `<a class="btn small ${chay || (t.lamDuoc && !t.dat) ? '' : 'ghost'}" href="#test-${n}">${chay ? 'Làm tiếp' : t.a ? 'Xem kết quả' : 'Vào làm'}</a>`}</div>`;
}
/* bang o trang Hom nay: dang lam do, hoac level vua xong ma chua kiem tra (ngay co lop Unity thi khong nhac) */
function nhac(coLop) {
  if (lam) return `<div class="notice row kt-nhac"><span><b>Đang làm dở bài kiểm tra Level ${lam.n}</b>, còn <span data-kt-gio>${conChu()}</span></span><a class="btn small" href="#test-${lam.n}">Làm tiếp</a></div>`;
  const L = C.D().levels.filter(L => L.n && !L.upcoming && C.levelComplete(L.n)).pop();
  if (!L || coLop) return '';
  const t = tinhTrang(L.n); if (t.dat || !t.lamDuoc) return '';
  return `<div class="notice row kt-nhac"><span><b>${t.a ? `Làm lại được bài kiểm tra Level ${L.n}` : `Bạn đã học xong Level ${L.n}`}</b>. ${t.a ? 'Bộ câu mới.' : 'Làm bài kiểm tra để biết phần nào đã chắc.'} Cần ${phut(L.n)} phút.</span><a class="btn small" href="#test-${L.n}">Vào làm</a></div>`;
}

function batDau(ctx) {
  C = ctx;
  try { lam = JSON.parse(localStorage.getItem(KEY)); } catch (e) { lam = null; }
  if (lam && !(C.LV(lam.n) && lam.code?.every(id => C.EX()[id]))) { lam = null; giu(); }
  if (lam && !conMs()) nop(true); else dongHo();
  document.addEventListener('click', ev => {
    const b = ev.target.closest('[data-kt],[data-kt-q]'); if (!b) return;
    if (b.dataset.kt === 'bat-dau') return batDauLam(+b.dataset.n);
    if (!lam) return;
    if (b.dataset.ktQ) { lam.ans[b.dataset.ktQ] = +b.dataset.j; giu(); b.parentElement.querySelectorAll('.opt').forEach(x => x.setAttribute('aria-checked', x === b)); return demLai(); }
    if (b.dataset.kt === 'nop') return hoiNop();
    if (b.dataset.kt === 'nop-luon') return nop();
    if (b.dataset.kt === 'thoi') document.querySelector('#kt-hoi').innerHTML = '';
  });
  document.addEventListener('input', ev => { const d = ev.target.dataset; if (!lam || !(d.ktTxt || d.ktOut)) return; (d.ktTxt ? lam.txt : lam.out)[d.ktTxt || d.ktOut] = ev.target.value; giu(); demLai(); });
}
root.KiemTra = { batDau, ve, the, nhac, dangLam: () => !!lam && dangMo(), chonDe, cham, vi, phut };
})(globalThis);
