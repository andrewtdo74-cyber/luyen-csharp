/* Che do 10 phut (#nhanh): chon cau hoi ngan cho mot luot hoc. Ham thuan, khong dung DOM; app.js ve giao dien.
   Nguon cau: (1) loi da mac va bai den han on cua chinh nguoi hoc, (2) data/nhanh.json, chi lay bai hoc da xong.
   Tien do: S.lt.nhanh.q[ma cau] = { n: so lan gap, s: so lan dung lien tiep, d: ngay gap lai, l: lan cuoi, w: tong lan sai }. */
(function (root) {
'use strict';
const KH = root.KeHoach;
const SO_CAU = 12, PHUT = 10;
const GIAN = [1, 3, 7, 21, 45];          // so ngay toi lan gap lai, theo so lan dung lien tiep (sai = 1 ngay)
const TOI_DA = { lai: 4, loi: 3, on: 3 }; // so cau toi da moi nguon trong mot luot, con lai la kien thuc da hoc
const LENH = /^\s*Console\.Write(Line)?\(.*\);\s*$/;

const HONG = [ // cac cach lam hong mot dong Console.Write..., deu khien chuong trinh khong bien dich duoc
  { loi: 'hoa-thuong', f: s => s.replace('Console', 'console'), vi: '`Console` phải viết hoa chữ **C**.' },
  { loi: 'hoa-thuong', f: s => s.replace('WriteLine', 'Writeline').replace('Write(', 'write('), vi: 'Tên lệnh phải đúng chữ hoa: `Write` và `WriteLine`.' },
  { loi: 'dau-cau', f: s => s.replace(/;\s*$/, ''), vi: 'Dòng này thiếu dấu `;` ở cuối.' },
  { loi: 'dau-cau', f: s => s.replace(/\);\s*$/, ';'), vi: 'Dòng này thiếu dấu `)` trước dấu `;`.' }
];

function tuBai(e, r) { // cau hoi lay tu loi giai cua bai DA LAM XONG
  const code = (e.solution || '').trimEnd(), ln = code.split('\n'), exp = (e.expect || '').trimEnd();
  if (!code || ln.length > 8) return [];
  const out = [], cho = ln.map((s, i) => LENH.test(s) ? i : -1).filter(i => i >= 0);
  if (cho.length && ln.length >= 2) {
    const dong = cho[Math.floor(r() * cho.length)], h = HONG[Math.floor(r() * HONG.length)];
    out.push({ id: `b:${e.id}:loi`, k: 'loi', loi: h.loi, hoi: 'Đây là lời giải một bài bạn đã làm, nhưng một dòng bị gõ hỏng. Bạn chạm vào dòng đó.', code: ln.map((s, i) => i === dong ? h.f(s) : s).join('\n'), dong, sua: ln[dong], vi: h.vi });
  }
  const eo = exp.split('\n');
  if (e.pasteCheck && exp && !exp.includes('[[') && eo.length >= 2 && eo.length <= 6) {
    const doi = eo.slice(); [doi[0], doi[1]] = [doi[1], doi[0]];
    const sai = [doi.join('\n'), eo.slice(0, -1).join('\n'), eo[0] + eo.slice(1).join('\n'), eo[0] + '\n\n' + eo.slice(1).join('\n')].filter((x, i, a) => x !== exp && a.indexOf(x) === i);
    if (sai.length >= 3) out.push({ id: `b:${e.id}:doan`, k: 'doan', loi: 'noi-dung', hoi: 'Đây là lời giải một bài bạn đã làm. Chương trình in ra gì?', code, chon: [exp, ...sai.slice(0, 3)], dung: 0, vi: 'Dò từng dòng: `WriteLine` in xong thì xuống dòng, `Write` thì không.' });
  }
  return out;
}
const laTracNghiem = e => (e.type === 'quiz' || e.type === 'read') && e.options;
const tuTracNghiem = e => ({ id: `b:${e.id}:tn`, k: 'hoi', loi: 'noi-dung', hoi: e.question, code: e.code || undefined, chon: e.options, dung: e.answer, vi: e.why || '', goc: e.id });
function tuLoi(id, w, r) { // mot lan so sai: hoi lai hai dong khac nhau o dau
  const k = KH.loaiLoi(w.exp, w.act), T = KH.LOAI_LOI;
  if (w.q || k === 'noi-dung' || !w.exp || !w.act) return null; // 'noi-dung' khong co mot dap an ro rang
  const khac = Object.keys(T).filter(x => x !== k && x !== 'trac-nghiem' && x !== 'noi-dung').sort(() => r() - .5).slice(0, 3);
  return { id: `w:${id}:${w.d}:${w.t || ''}`, k: 'hoi', loi: k, hoi: 'Đây là một lần bạn so sai. Dòng bạn in ra khác dòng cần ra ở điểm nào?', so: [w.exp, w.act], chon: [T[k].ten, ...khac.map(x => T[x].ten)], dung: 0, vi: T[k].meo };
}

/* ---- Chon cau cho mot luot ----
   N = data/nhanh.json, EX = moi bai tap (da bung bai luyen), date = hom nay, r = ham ngau nhien. */
function chonLuot(S, D, N, EX, date, r, so = SO_CAU) {
  const xong = l => !!S.lessons?.[l], tt = S.lt?.nhanh?.q || {}, tron = a => a.map(x => [r(), x]).sort((x, y) => x[0] - y[0]).map(x => x[1]);
  const kho = (N?.cau || []).filter(q => xong(q.bai));
  const baiXong = Object.entries(S.ex || {}).filter(([id, st]) => EX[id] && st.status === 'done' && (EX[id].needs || [EX[id].lesson]).every(xong));
  const denHan = id => { const v = S.ex[id].review; return !!v && v.due <= date; };
  const tung = id => { const st = S.ex[id]; return !!(st.wrong || st.quizWrong || st.wl?.length); };
  const moi = q => !tt[q.id] || tt[q.id].d <= date;
  const cua = (id, nguon) => { const e = EX[id]; return (laTracNghiem(e) ? [tuTracNghiem(e)] : tron(tuBai(e, r))).map(q => ({ ...q, bai: e.lesson, nguon, ten: `${e.id} · ${e.title}` })); };

  const lai = kho.filter(q => tt[q.id]?.w && !tt[q.id].s && tt[q.id].d <= date).map(q => ({ ...q, nguon: 'lai' }));
  const loi = [];
  for (const [id, st] of Object.entries(S.ex || {})) if (EX[id]) for (const w of st.wl || []) { const q = tuLoi(id, w, r); if (q) loi.push({ ...q, bai: w.ls || EX[id].lesson, nguon: 'loi', ten: `${id} · ${EX[id].title}`, khi: w.d + (w.t || '') }); }
  loi.sort((a, b) => b.khi.localeCompare(a.khi));
  for (const [id] of baiXong) if (tung(id)) loi.push(...cua(id, 'loi').slice(0, 1));
  const on = tron(baiXong.filter(([id]) => denHan(id) && !tung(id))).flatMap(([id]) => cua(id, 'on').slice(0, 1));

  // kien thuc da hoc: uu tien bai hoc dang yeu, roi loai loi hay mac, roi bai vua hoc
  const yeu = KH.phanTich(S, D, date).weakLessons, hay = KH.soLoi(S, D, KH.addDays(date, -30), date);
  const gan = [...new Set(kho.map(q => q.bai))].sort((a, b) => S.lessons[b].localeCompare(S.lessons[a]) || D.lessons.findIndex(l => l.id === b) - D.lessons.findIndex(l => l.id === a));
  const diem = q => (tt[q.id] ? 0 : 1) + (yeu.includes(q.bai) ? 3 : 0) + Math.min(2, hay[q.loi]?.n || 0) + (gan.indexOf(q.bai) < 2 ? 1 : 0) + r();
  const hoc = kho.map(q => [diem(q), q]).sort((a, b) => b[0] - a[0]).map(([, q]) => ({ ...q, nguon: 'hoc' }));

  const lay = [], co = new Set();
  const them = (ds, toiDa) => { for (const q of ds) { if (toiDa <= 0 || lay.length >= so) break; if (!co.has(q.id)) { co.add(q.id); lay.push(q); toiDa--; } } };
  them(tron(lai), TOI_DA.lai); them(loi.filter(moi), TOI_DA.loi); them(on.filter(moi), TOI_DA.on);
  them(hoc.filter(moi), so);
  them(hoc.concat(on, loi).sort((a, b) => (tt[a.id]?.l || '').localeCompare(tt[b.id]?.l || '')), so); // het cau moi: gap lai cau lau chua thay
  // tron dang cau, tranh hai cau cung dang dung canh nhau
  const con = tron(lay), ra = [];
  while (con.length) { const i = con.findIndex(q => q.k !== ra[ra.length - 1]?.k); ra.push(con.splice(Math.max(0, i), 1)[0]); }
  return ra.map(q => q.chon ? { ...q, tt: tron(q.chon.map((_, i) => i)) } : q);
}
function ghi(o, id, dung, date) { // o = S.lt.nhanh
  const c = ((o.q ||= {})[id] ||= { n: 0, s: 0, w: 0 });
  c.n++; c.l = date;
  if (dung) c.s++; else { c.s = 0; c.w++; }
  c.d = KH.addDays(date, dung ? GIAN[Math.min(c.s, GIAN.length - 1)] : GIAN[0]);
  return c;
}
root.Nhanh = { chonLuot, ghi, SO_CAU, PHUT };
})(typeof globalThis !== 'undefined' ? globalThis : window);
