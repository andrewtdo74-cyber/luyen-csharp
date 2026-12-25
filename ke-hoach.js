/* Ke hoach ngay + phan tich thong ke cho Luyen C#.
   Dung chung cho dashboard (trinh duyet, truoc app.js) va tools/ke_hoach.mjs (Node, lich 23:30 cua Claude).
   Ham thuan: chi doc S (tien do) va D (data/lessons.json), khong dung DOM. */
(function (root) {
'use strict';
const pad = n => String(n).padStart(2, '0');
const dstr = d => `${d.getFullYear()}-${pad(d.getMonth() + 1)}-${pad(d.getDate())}`;
const parseD = s => { const [y, m, d] = s.split('-').map(Number); return new Date(y, m - 1, d); };
const addDays = (s, n) => { const d = parseD(s); d.setDate(d.getDate() + n); return dstr(d); };
function hashStr(s) { let h = 2166136261; for (const c of s) { h ^= c.charCodeAt(0); h = Math.imul(h, 16777619); } return h >>> 0; }
function rng(seed) { let a = hashStr(seed); return () => { a |= 0; a = a + 0x6D2B79F5 | 0; let t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }
function shuffle(arr, r) { const a = arr.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(r() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; }

/* ---- Nguong (Andrew co the chinh) ---- */
const NGUONG_SAI_LEVEL = 0.3;   // ti le bai "co van de" toi da cua level truoc de mo level moi
const IT_NHAT_DE_XET = 3;       // can it nhat ngan nay bai da xong o level truoc thi moi xet ti le sai
const NHIEU_VAN_DE = 3;         // tu ngan nay van de tro len (hoac co bai dang ket) thi khong hoc bai moi
const CUA_SO = 3;               // xet van de trong 3 ngay gan nhat
const STUCK_EX = 30 * 60, STUCK_LESSON = 3 * 3600, STUCK_DAYS = 3;
const TB_MAC_DINH = { code: 600, fix: 480, quiz: 180, read: 180, task: 300, project: 2400 }; // giay, khi chua du du lieu
const IV_LUYEN = [1, 3, 7];     // on gian cach cho bai luyen tung kho

/* ---- Chi muc du lieu ---- */
function idx(D) {
  if (D._kh) return D._kh;
  const LV = {}, LS = {}, EX = {};
  for (const L of D.levels) LV[L.n] = L;
  for (const l of D.lessons) LS[l.id] = l;
  for (const e of D.exercises) EX[e.id] = e;
  const tpls = [];
  for (const t of D.drills || []) {
    const ids = t.vals.map((_, k) => `${t.id}.${k + 1}`);
    tpls.push({ id: t.id, lesson: t.lesson, needs: t.needs, mix: !!t.mix, ids });
    ids.forEach(id => { EX[id] = { id, tpl: t.id, part: 'drill', type: t.type, lesson: t.lesson, needs: t.needs, mix: !!t.mix, level: LS[t.lesson]?.level ?? 0, title: t.title }; });
  }
  for (const c of D.custom || []) { // bai luyen rieng Claude soan theo loai loi (data/bai-rieng.json)
    tpls.push({ id: c.id, lesson: c.lesson, needs: c.needs || [c.lesson], mix: !!c.mix, ids: [c.id], custom: true, loai: c.loai, for: c.for });
    EX[c.id] ||= { ...c, part: 'drill', tpl: c.id, needs: c.needs || [c.lesson], level: LS[c.lesson]?.level ?? 0, custom: true };
  }
  return (D._kh = { LV, LS, EX, tpls });
}
const kindOf = e => e.part === 'drill' ? 'drill' : e.part;
const daysOn = o => Object.values(o?.dsec || {}).filter(x => x >= 60).length;

/* ---- Thoi gian trung binh theo dang bai ---- */
function tbThoiGian(S, D) {
  const { EX } = idx(D), g = {};
  for (const [id, st] of Object.entries(S.ex || {})) {
    const e = EX[id]; if (!e || st.status !== 'done') continue;
    const s = st.doneSec ?? st.timeSec; if (!(s >= 30)) continue;
    (g[e.type] ||= []).push(s);
  }
  const out = {};
  for (const t of Object.keys(TB_MAC_DINH)) {
    const a = g[t] || [];
    out[t] = a.length >= 3 ? Math.round(a.reduce((x, y) => x + y, 0) / a.length) : TB_MAC_DINH[t];
  }
  return out;
}

/* ---- Phan loai loi khi so output (so loi ca nhan) ---- */
const LOAI_LOI = {
  'hoa-thuong': { ten: 'Sai chữ hoa / chữ thường', meo: 'So từng chữ cái với dòng cần ra. C# phân biệt hoa/thường cả trong chuỗi in ra lẫn tên lệnh (Console, WriteLine).' },
  'khoang-trang': { ten: 'Thừa / thiếu khoảng trắng', meo: 'Đếm dấu cách trước và sau dấu hai chấm, dấu phẩy. Khi nối chuỗi bằng + nhớ thêm " " ở giữa.' },
  'dau-cau': { ten: 'Sai dấu câu', meo: 'Soát dấu : , . ! ở cuối dòng. Chép đúng dấu từ đề bài, kể cả dấu chấm cuối câu.' },
  'co-dau': { ten: 'Gõ có dấu tiếng Việt', meo: 'Kết quả cần đạt viết không dấu. Tắt Unikey/EVKey khi gõ chuỗi trong code.' },
  'con-so': { ten: 'Sai con số / phép tính', meo: 'Chữ đúng nhưng số sai: in thử giá trị biến ở giữa chương trình, xem lại thứ tự phép tính và chia số nguyên.' },
  'thieu-dong': { ten: 'In thiếu dòng', meo: 'Chương trình in ít dòng hơn: kiểm tra có quên lệnh WriteLine nào, hoặc vòng lặp/điều kiện chạy ít hơn dự kiến.' },
  'thua-dong': { ten: 'In thừa dòng', meo: 'In nhiều dòng hơn: xóa lệnh in thử, xem lại điều kiện dừng của vòng lặp.' },
  'noi-dung': { ten: 'Sai nội dung dòng', meo: 'Dòng in ra khác hẳn: đọc lại đề, xem mình đang in đúng biến/chuỗi chưa, đúng thứ tự dòng chưa.' },
  'trac-nghiem': { ten: 'Chọn sai trắc nghiệm / đọc code', meo: 'Dò code từng dòng, ghi giá trị mỗi biến ra giấy trước khi chọn.' }
};
const HET = '(hết, không còn dòng nào)';
const boDau = s => s.normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/đ/g, 'd').replace(/Đ/g, 'D');
function loaiLoi(exp, act) {
  exp = exp ?? ''; act = act ?? '';
  if (act === HET) return 'thieu-dong';
  if (exp === HET) return 'thua-dong';
  if (exp.toLowerCase() === act.toLowerCase()) return 'hoa-thuong';
  const ns = s => s.replace(/\s+/g, '');
  if (ns(exp) === ns(act)) return 'khoang-trang';
  if (boDau(act) !== act && boDau(act).toLowerCase() === exp.toLowerCase()) return 'co-dau';
  const np = s => ns(s).replace(/[.,:;!?'"()\-]/g, '').toLowerCase();
  if (np(exp) === np(act)) return 'dau-cau';
  const sk = s => s.replace(/-?\d+([.,]\d+)?/g, '#');
  if (/\d/.test(exp + act) && sk(exp) === sk(act)) return 'con-so';
  return 'noi-dung';
}
function soLoi(S, D, from, to) { // gom loi theo loai trong khoang ngay [from, to] (bo trong = tat ca)
  const { EX } = idx(D), out = {};
  const inR = d => (!from || d >= from) && (!to || d <= to);
  for (const [id, st] of Object.entries(S.ex || {})) {
    if (!EX[id]) continue;
    for (const w of st.wl || []) {
      if (!inR(w.d) || w.q) continue; // trac nghiem da dem qua quizWrong ben duoi
      const k = loaiLoi(w.exp, w.act), o = (out[k] ||= { n: 0, ids: [], vd: null });
      o.n++; if (!o.ids.includes(id)) o.ids.push(id); o.vd = { id, ...w };
    }
    if (st.quizWrong && inR(st.lastDone || st.firstDone || '')) {
      const o = (out['trac-nghiem'] ||= { n: 0, ids: [], vd: null }); o.n += st.quizWrong; if (!o.ids.includes(id)) o.ids.push(id);
    }
  }
  return out;
}

/* ---- Kiem tra cuoi level (kiem-tra.js ghi vao S.tests['L<n>'].attempts) ----
   Dat thi coi nhu ti le sai cua level do da on; bai hoc chua chac (a.yeu) la van de trong CUA_SO ngay sau. */
const lanKT = (S, n) => (S.tests?.['L' + n]?.attempts || []).filter(a => a.submitted);
const datKT = (S, n) => lanKT(S, n).some(a => a.passed);

/* ---- Ti le sai cua mot level (dung de mo level moi) ---- */
function coVanDe(st) { return st.mode === 'solution' || st.mode === 'helped' || (st.wrong || 0) >= 2 || (st.quizWrong || 0) >= 1; }
function daKhacPhuc(st) { return !!st.cleanAt && st.cleanAt >= (st.lastDone || ''); }
function tiLeSai(S, D, n) {
  const { EX } = idx(D); let tot = 0, bad = 0;
  for (const [id, st] of Object.entries(S.ex || {})) {
    const e = EX[id]; if (!e || e.level !== n || e.part === 'guided' || st.status !== 'done') continue;
    tot++; if (coVanDe(st) && !daKhacPhuc(st)) bad++;
  }
  return { n: tot, bad, rate: tot ? bad / tot : 0, ok: tot < IT_NHAT_DE_XET || bad / tot <= NGUONG_SAI_LEVEL || datKT(S, n) };
}

/* ---- Trang thai mo bai ---- */
function makeQ(S, D) {
  const { LV, LS, EX } = idx(D);
  const lessonDone = lid => !!(S.lessons || {})[lid];
  const exDone = id => S.ex?.[id]?.status === 'done';
  const keyOf = n => D.exercises.find(e => e.level === n && e.key);
  const levelUnlocked = n => {
    const L = LV[n]; if (!L || L.upcoming) return false;
    if (n === 0 || (S.unlocked || []).includes(n)) return true;
    if (n === 1) return LV[0].lessons.every(lessonDone);
    const k = keyOf(n - 1);
    return !!k && S.ex?.[k.id]?.status === 'done' && S.ex[k.id].mode === 'independent' && tiLeSai(S, D, n - 1).ok;
  };
  const homeworkOpen = e => levelUnlocked(e.level) && lessonDone(e.lesson);
  const nextLessons = () => { const o = []; for (const L of D.levels) { if (L.upcoming || !levelUnlocked(L.n)) continue; for (const lid of L.lessons) if (!lessonDone(lid)) o.push(lid); } return o; };
  const pendingHW = () => { const p = D.exercises.filter(e => e.part === 'homework' && homeworkOpen(e) && !exDone(e.id)); return p.filter(e => !e.extra).concat(p.filter(e => e.extra)); };
  const drillOpen = e => (e.needs || [e.lesson]).every(lessonDone);
  const exStuck = id => { const st = S.ex?.[id]; return !!st && st.status !== 'done' && !!EX[id] && ((st.timeSec || 0) >= STUCK_EX || daysOn(st) >= STUCK_DAYS); };
  const lessonStuck = lid => { if (!LS[lid] || lessonDone(lid)) return false; const o = S.lt?.[lid]; return !!o && (o.sec >= STUCK_LESSON || daysOn(o) >= STUCK_DAYS); };
  return { LV, LS, EX, lessonDone, exDone, levelUnlocked, homeworkOpen, nextLessons, pendingHW, drillOpen, exStuck, lessonStuck };
}

/* ---- Phan tich van de cua nhung ngay gan day ---- */
function phanTich(S, D, date) {
  const Q = makeQ(S, D), { EX, LS } = Q, tb = tbThoiGian(S, D);
  const from = addDays(date, -CUA_SO), to = addDays(date, -1);
  const inW = d => d && d >= from && d <= to;
  const items = [];
  for (const [id, st] of Object.entries(S.ex || {})) {
    const e = EX[id]; if (!e || e.part === 'guided' && st.status === 'done') continue;
    const act = Object.keys(st.dsec || {}).some(inW) || Object.keys(st.wd || {}).some(inW) || inW(st.lastDone) || inW(st.firstDone);
    const stuck = Q.exStuck(id);
    if (!act && !stuck) continue;
    if (daKhacPhuc(st)) continue;
    let score = 0; const why = [];
    const w = Object.entries(st.wd || {}).filter(([d]) => inW(d)).reduce((s, [, n]) => s + n, 0);
    if (w) { score += w; why.push(`so sai ${w} lần`); }
    if (st.solution || st.mode === 'solution') { score += 3; why.push('phải mở lời giải'); }
    else if (st.hints || st.lessonOpen) { score += Math.min(2, st.hints || 0) + (st.lessonOpen ? 1 : 0); why.push(st.hints ? `dùng ${st.hints} gợi ý` : 'mở lại bài giảng'); }
    if (st.quizWrong) { score += st.quizWrong; why.push(`chọn sai ${st.quizWrong} lần`); }
    if (stuck) { score += 3; why.push('đang kẹt'); }
    const sec = st.status === 'done' ? (st.doneSec ?? st.timeSec ?? 0) : (st.timeSec || 0), lim = 2 * (tb[e.type] || 600);
    if (sec >= lim && sec >= 300) { score += st.status === 'done' ? 1 : 2; why.push(`tốn ${Math.round(sec / 60)} phút (gấp đôi trung bình)`); }
    // bai tong hop: lan so sai nao da biet thuoc phan (bai hoc) nao thi tinh cho dung bai hoc do (w.ls)
    const phan = {}; for (const x of st.wl || []) if (x.ls && inW(x.d)) phan[x.ls] = (phan[x.ls] || 0) + 1;
    if (score >= 2) items.push({ id, kind: kindOf(e), lesson: e.lesson, level: e.level, tpl: e.tpl, score, why, stuck, done: st.status === 'done', ...(Object.keys(phan).length ? { phan } : {}) });
  }
  for (const lid of Object.keys(S.lt || {})) if (Q.lessonStuck(lid)) items.push({ id: lid, kind: 'lesson', lesson: lid, level: LS[lid].level, score: 3, why: ['bài học đang kẹt'], stuck: true });
  for (const L of D.levels) { // bai kiem tra cuoi level gan nhat: moi bai hoc chua chac la mot van de
    const a = lanKT(S, L.n).pop(); if (!a || !inW(a.date)) continue;
    for (const lid of a.yeu || []) if (LS[lid]) items.push({ id: lid, kind: 'kiem-tra', lesson: lid, level: L.n, score: 3, why: [`chưa chắc ở bài kiểm tra Level ${L.n}`], stuck: false, done: true });
  }
  items.sort((a, b) => b.score - a.score);
  const ls = {};
  for (const it of items) {
    let rest = it.score;
    for (const [l, n] of Object.entries(it.phan || {})) { const k = Math.min(n, rest); ls[l] = (ls[l] || 0) + k; rest -= k; }
    if (rest > 0) ls[it.lesson] = (ls[it.lesson] || 0) + rest;
  }
  const weakLessons = Object.keys(ls).sort((a, b) => ls[b] - ls[a]);
  const weakLevels = [...new Set(weakLessons.map(l => LS[l]?.level))].filter(x => x != null);
  const heavy = items.length >= NHIEU_VAN_DE || items.some(i => i.stuck);
  return { date, from, to, items, weakLessons, weakLevels, heavy, tb };
}

/* ---- Lop Unity (data/lich-unity.json) ----
   Ngay co lop = ngay co trong danh sach buoi (thu 2, 4, 6 trong khoang hoc, da tru tuan nghi va ngay le). */
const TOI_DA_NGAY_LOP = 2;      // ngay co lop Unity: toi da 2 viec, uu tien on tap, khong xep bai moi
function buoiUnity(L, date) { return (L?.buoi || []).find(b => b.ngay === date) || null; }
function buoiKeTiep(L, date) { return (L?.buoi || []).find(b => b.ngay >= date) || null; }

/* ---- Soan ke hoach cho mot ngay ----
   Cau truc (Andrew 2026-12-14): toi da 1 bai moi (bo neu hom truoc nhieu van de, khong bao gio 2 bai moi/ngay),
   khoang 70% bai o cac level con vuong, 30% bai tong hop long nhieu level. Chi boc ngau nhien khi khong con van de. */
function lapKeHoach(S, D, date) {
  const Q = makeQ(S, D), { EX, LS, tpls } = { ...Q, tpls: idx(D).tpls };
  const A = phanTich(S, D, date);
  const plan = [], used = new Set(), ghichu = [];
  const assigned = new Set(Object.values(S.days || {}).flatMap(d => (d.plan || []).filter(x => x.t === 'drill').map(x => x.id).concat(d.drills || [])).concat(Object.values(S.tests || {}).flatMap(t => (t.attempts || []).flatMap(a => a.code || [])))); // bai da ra trong kiem tra khong giao lai
  const add = (t, id, why) => { if (!id || used.has(id)) return false; used.add(id); plan.push({ t, id, why }); return true; };
  const freshVariant = t => shuffle(t.ids, rng('v' + t.id)).find(id => !assigned.has(id) && !used.has(id) && !S.ex?.[id]);
  const openT = t => (t.needs || [t.lesson]).every(Q.lessonDone);
  const reviewsDue = D.exercises.concat(Object.values(EX).filter(e => e.part === 'drill')).filter(e => { const st = S.ex?.[e.id]; return st?.status === 'done' && st.review && st.review.due <= date; });

  const lop = buoiUnity(D.lichUnity, date);
  if (lop) ghichu.push(`Tối nay có lớp Unity buổi ${lop.buoi} (${D.lichUnity.gio_bat_dau || '19:30'}): chỉ ${TOI_DA_NGAY_LOP} việc ôn tập, không học bài mới.`);
  // 1) bai moi (ngay co lop Unity thi bo qua)
  const nl = lop ? [] : Q.nextLessons(), started = nl.find(l => (S.lt?.[l]?.sec || 0) > 0 || D.exercises.some(e => e.lesson === l && e.part === 'guided' && S.ex?.[e.id]));
  let moi = null;
  if (started) { add('lesson', started, Q.lessonStuck(started) ? 'Học tiếp bài đang kẹt' : 'Học tiếp bài đang dở'); moi = started; }
  else if (nl.length) {
    const l = nl[0], lvNew = LS[l].level, learned = D.lessons.filter(x => x.level > 0 && Q.lessonDone(x.id));
    const prevLv = learned.length ? LS[learned[learned.length - 1].id].level : lvNew;
    const gate = lvNew > prevLv && prevLv > 0 ? tiLeSai(S, D, prevLv) : null;
    if (A.heavy) ghichu.push(`Không học bài mới: ${A.items.length} vấn đề cần luyện lại${A.items.some(i => i.stuck) ? ', có bài đang kẹt' : ''}.`);
    else if (gate && !gate.ok) ghichu.push(`Chưa sang Level ${lvNew}: ${gate.bad}/${gate.n} bài Level ${prevLv} còn vấn đề (cần dưới ${Math.round(NGUONG_SAI_LEVEL * 100)}%). Đạt bài kiểm tra Level ${prevLv} cũng mở được.`);
    else { add('lesson', l, 'Bài mới hôm nay'); moi = l; }
  }
  const nPractice = lop ? TOI_DA_NGAY_LOP : A.heavy ? 4 : 3, nMix = lop ? 0 : A.heavy ? 2 : 1;
  const start = plan.length;
  const full = () => plan.length - start >= nPractice;
  if (lop) { // uu tien on tap: bai den han on (bai tung sai/kem truoc) roi moi den bai luyen
    const probIds0 = new Set(A.items.map(i => i.id));
    for (const e of reviewsDue.slice().sort((a, b) => (probIds0.has(b.id) || A.weakLessons.includes(b.lesson)) - (probIds0.has(a.id) || A.weakLessons.includes(a.lesson)))) { if (full()) break; add('review', e.id, 'Ôn tập (tối có lớp Unity)'); }
  }

  // 2) ~70%: luyen o cac level con vuong
  const probIds = new Set(A.items.map(i => i.id));
  for (const e of reviewsDue.filter(e => probIds.has(e.id) || A.weakLessons.includes(e.lesson))) { if (full()) break; add('review', e.id, 'Ôn lại bài từng sai/kẹt'); }
  const hw = Q.pendingHW();
  for (let round = 0; round < 3 && !full(); round++) {
    for (const lid of A.weakLessons) {
      if (full()) break;
      const pItems = A.items.filter(i => i.lesson === lid);
      const why = `Luyện lại "${LS[lid]?.title}": ${pItems[0]?.why.join(', ')}`;
      // bai cung dang voi bai luyen bi sai (boi canh khac)
      const sameT = pItems.map(i => i.tpl).filter(Boolean).map(id => tpls.find(t => t.id === id)).filter(Boolean);
      const cands = sameT.concat(tpls.filter(t => t.lesson === lid && !t.mix && !sameT.includes(t)));
      // bai luyen rieng theo loai loi uu tien truoc
      const rieng = tpls.filter(t => t.custom && t.lesson === lid && openT(t)).map(freshVariant).find(Boolean);
      if (round === 0 && rieng && add('drill', rieng, 'Bài luyện riêng theo lỗi bạn hay mắc')) continue;
      const h = hw.find(e => e.lesson === lid && !used.has(e.id));
      if (round === 0 && h && add('ex', h.id, why)) continue;
      const usedT = new Set(plan.map(x => EX[x.id]?.tpl).filter(Boolean)); // doi dang bai, tranh 2 bai cung mau
      const v = cands.filter(openT).sort((x, y) => usedT.has(x.id) - usedT.has(y.id)).map(freshVariant).find(Boolean);
      if (v) add('drill', v, why); else if (h) add('ex', h.id, why);
    }
  }
  for (const e of reviewsDue) { if (full()) break; add('review', e.id, 'Đến hạn ôn tập'); }
  for (const e of hw) { if (full()) break; add('ex', e.id, A.items.length ? 'Bài về nhà còn tồn' : 'Bài về nhà tiếp theo'); }
  if (!A.items.length && !full()) { // khong con van de: boc ngau nhien tu phan da hoc
    const r = rng('kh' + date);
    for (const t of shuffle(tpls.filter(t => !t.mix && openT(t)), r)) { if (full()) break; add('drill', freshVariant(t), 'Luyện ngẫu nhiên (không còn lỗi cần sửa)'); }
  }
  for (const t of tpls.filter(t => !t.mix && openT(t) && A.weakLevels.includes(LS[t.lesson]?.level))) { if (full()) break; add('drill', freshVariant(t), 'Luyện thêm ở level còn vướng'); }

  // 3) ~30%: bai tong hop long nhieu level
  const mixT = tpls.filter(t => t.mix && openT(t));
  const pri = t => (t.needs || []).filter(l => A.weakLessons.includes(l)).length * 10 + new Set((t.needs || []).map(l => LS[l]?.level)).size;
  const mixes = shuffle(mixT, rng('mix' + date)).sort((a, b) => pri(b) - pri(a));
  let m = 0;
  for (const t of mixes) { if (m >= nMix) break; if (add('drill', freshVariant(t), 'Bài tổng hợp lồng nhiều kiến thức')) m++; }
  if (m < nMix) { // chua co mau tong hop: lay bai luyen o bai hoc khac voi bai dang yeu de tron kien thuc
    const r = rng('cheo' + date);
    for (const t of shuffle(tpls.filter(t => !t.mix && openT(t) && !A.weakLessons.includes(t.lesson)), r).concat(shuffle(tpls.filter(t => !t.mix && openT(t)), r))) {
      if (m >= nMix) break; if (add('drill', freshVariant(t), 'Ôn chéo kiến thức cũ')) m++;
    }
  }
  if (!plan.length && nl.length && !moi) { add('lesson', nl[0], 'Bài mới (chưa có bài luyện nào mở)'); moi = nl[0]; }
  if (lop) plan.splice(TOI_DA_NGAY_LOP);
  return { date, plan, moi, heavy: A.heavy, ghichu, vanDe: A.items.slice(0, 8).map(i => ({ id: i.id, why: i.why })),
    co_lop_unity: !!lop, buoi_unity: lop ? lop.buoi : null };
}

/* ---- Bao cao tuan (thu Hai -> Chu nhat) ---- */
function baoCaoTuan(S, D, anyDate) {
  const { EX } = idx(D);
  const dow = (parseD(anyDate).getDay() + 6) % 7, mon = addDays(anyDate, -dow), sun = addDays(mon, 6);
  const one = (a, b) => {
    const inR = d => d >= a && d <= b; let sec = 0, sai = 0, xong = 0, tu = 0, met = 0;
    for (const st of Object.values(S.ex || {})) { for (const [d, s] of Object.entries(st.dsec || {})) if (inR(d)) sec += s; for (const [d, n] of Object.entries(st.wd || {})) if (inR(d)) sai += n; }
    for (const o of Object.values(S.lt || {})) for (const [d, s] of Object.entries(o.dsec || {})) if (inR(d)) sec += s;
    for (const [d, l] of Object.entries(S.log || {})) if (inR(d)) xong += l.filter(x => !x.startsWith('g:')).length;
    for (const [id, st] of Object.entries(S.ex || {})) if (EX[id] && EX[id].part !== 'guided' && st.status === 'done' && inR(st.firstDone || '') && st.mode === 'independent') tu++;
    for (const [d, x] of Object.entries(S.days || {})) if (inR(d) && x.met) met++;
    const loi = Object.entries(soLoi(S, D, a, b)).sort((x, y) => y[1].n - x[1].n).slice(0, 3).map(([k, o]) => ({ k, ten: LOAI_LOI[k].ten, n: o.n }));
    return { from: a, to: b, sec, sai, xong, tu, met, loi };
  };
  return { tuan: one(mon, sun), truoc: one(addDays(mon, -7), addDays(mon, -1)) };
}

/* ---- Gio hoc hieu qua ---- */
const KHUNG = [['Sáng', 5, 11], ['Trưa', 11, 14], ['Chiều', 14, 18], ['Tối', 18, 22], ['Khuya', 22, 29]];
const khungOf = h => { const x = h < 5 ? h + 24 : h; return KHUNG.findIndex(([, a, b]) => x >= a && x < b); };
function gioHoc(S) {
  const k = KHUNG.map(([ten]) => ({ ten, sec: 0, sai: 0, xong: 0, xsec: 0 }));
  const all = Object.values(S.ex || {}).concat(Object.values(S.lt || {}));
  for (const o of all) for (const [h, s] of Object.entries(o.hsec || {})) k[khungOf(+h)].sec += s;
  for (const st of Object.values(S.ex || {})) {
    for (const w of st.wl || []) { const h = parseInt(String(w.t || '').split(':')[0], 10); if (h >= 0 && h < 24) k[khungOf(h)].sai++; }
    if (st.status === 'done' && st.doneH != null) { const b = k[khungOf(st.doneH)]; b.xong++; b.xsec += st.doneSec || 0; }
  }
  for (const b of k) { b.saiMoiGio = b.sec ? b.sai / (b.sec / 3600) : null; b.tbBai = b.xong ? b.xsec / b.xong : null; }
  const du = k.filter(b => b.sec >= 1800);
  const tot = du.length >= 2 ? du.slice().sort((a, b) => a.saiMoiGio - b.saiMoiGio || (a.tbBai ?? 1e9) - (b.tbBai ?? 1e9))[0] : null;
  return { khung: k, tot };
}

root.KeHoach = { lapKeHoach, buoiUnity, buoiKeTiep, TOI_DA_NGAY_LOP, phanTich, tiLeSai, tbThoiGian, loaiLoi, soLoi, LOAI_LOI, baoCaoTuan, gioHoc, IV_LUYEN, NGUONG_SAI_LEVEL, IT_NHAT_DE_XET, coVanDe, addDays };
})(typeof globalThis !== 'undefined' ? globalThis : window);
