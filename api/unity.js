// Cong noi voi cong cu trong Unity Editor (unity/LuyenCSharp). Chi dung vao 3 cho cua kho chung sync/default.json:
//   lt.uedit      gio lam game va loi Console: CHI file nay ghi, trang web chi doc
//   lt.ugame.done viec trong lo trinh game (va bai tap lien ket o lt.uNN.done) khi tick xong trong Unity
// GET  /api/unity -> viec ke tiep, tien do
// POST /api/unity {may, lo, gio:[{d,s}], loi:[...], xong:[ma viec]} -> nhu GET, sau khi ghi
//   gio: tong so giay CUA NGAY tren may do (khong phai phan tang them), gui lai bao nhieu lan cung khong cong doi.
//   lo:  so thu tu lan gui cua may; lo da nhan roi thi bo qua phan loi, nen mat mang giua chung van gui lai duoc.
import { put } from '@vercel/blob';
import { readFileSync } from 'node:fs';
import { LOI_HET_LUOT, TRAN_THANG, congLuot, json, readCurrent } from './_kho.js';
import { saoLuu } from './_sao_luu.js';

const PATH = 'sync/default.json';
// viet thang tung duong dan (khong ghep chuoi) de Vercel nhan ra va dong goi kem 3 file nay
const GAME = JSON.parse(readFileSync(new URL('../data/game-unity.json', import.meta.url), 'utf8'));
const LICH = JSON.parse(readFileSync(new URL('../data/lich-unity.json', import.meta.url), 'utf8'));
const BAI = JSON.parse(readFileSync(new URL('../data/unity-lessons.json', import.meta.url), 'utf8'));

const VIEC = GAME.moc.flatMap(m => m.viec.map(v => ({ ...v, moc: `Milestone ${m.id.slice(1)}: ${m.ten}` })));
const LIEN = {}; // ma viec -> bai tap trong buoi hoc (nhu gLien trong app.js)
for (const [uid, l] of Object.entries(BAI)) for (const x of [...(l.tu_lam || []), ...(l.ve_nha || [])]) if (x.game) LIEN[x.game] ||= [uid, x.id];

export const GIOI_HAN = { ghiMoiNgay: 60, loi: 80, ngay: 400 };
const NGAY = /^20\d\d-\d\d-\d\d$/;
const chu = (x, n) => String(x ?? '').replace(/[\u0000-\u0008\u000b-\u001f]/g, '').slice(0, n);
const nguyen = (x, max) => Math.min(max, Math.max(0, Math.floor(Number(x) || 0)));

function gioVN(now) { // ngay va phut theo gio Viet Nam (UTC+7, khong doi gio mua)
  const t = new Date(now + 7 * 3600e3);
  return { d: t.toISOString().slice(0, 10), m: t.getUTCHours() * 60 + t.getUTCMinutes() };
}

export function xem(st, now = Date.now()) { // cung quy tac voi gHoc/gTiep trong app.js
  const v = gioVN(now), [h, p] = LICH.gio_ket_thuc.split(':').map(Number), kt = h * 60 + p;
  const done = st?.lt?.ugame?.done || {}, buoi = n => LICH.buoi.find(b => b.buoi === n);
  const qua = b => !!b && (b.ngay < v.d || (b.ngay === v.d && v.m >= kt));
  const daHoc = (x, i) => x.buoi == null ? VIEC.slice(0, i).every(y => done[y.id]) : qua(buoi(x.buoi));
  const ra = (x, i) => ({ id: x.id, ten: x.ten, xong: x.xong, moc: x.moc, buoi: x.buoi || 0, tenBuoi: buoi(x.buoi)?.ten || '', ngayBuoi: buoi(x.buoi)?.ngay || '', daHoc: daHoc(x, i) });
  const con = VIEC.map((x, i) => [x, i]).filter(([x]) => !done[x.id]).map(([x, i]) => ra(x, i));
  con.sort((a, b) => b.daHoc - a.daHoc); // viec da hoc toi len truoc, trong moi nhom giu thu tu lo trinh
  const nx = LICH.buoi.find(b => !qua(b)), tg = st?.lt?.uedit?.tg || {};
  return {
    ok: true, viec: con.slice(0, 4), xong: VIEC.filter(x => done[x.id]).length, tong: VIEC.length,
    buoiToi: nx ? { buoi: nx.buoi, ten: nx.ten || nx.ten_bai, ngay: nx.ngay, gio: LICH.gio_bat_dau } : null,
    gio: Object.entries(tg).sort().slice(-7).map(([d, s]) => ({ d, s })), loi: (st?.lt?.uedit?.loi || []).length,
  };
}

export function docGoi(b) { // kiem tra goi gui len; null = sai dang
  if (!b || typeof b !== 'object' || !/^[a-z0-9]{8,32}$/.test(b.may || '') || !Number.isInteger(b.lo) || b.lo < 1) return null;
  const ds = x => Array.isArray(x) ? x : [];
  return {
    may: b.may, lo: b.lo,
    gio: ds(b.gio).filter(g => NGAY.test(g?.d)).slice(0, 60).map(g => ({ d: g.d, s: nguyen(g.s, 86400) })),
    loi: ds(b.loi).filter(e => /^[a-z0-9]{4,16}$/.test(e?.k || '') && NGAY.test(e.d) && e.loi).slice(0, 30)
      .map(e => ({ k: e.k, loi: chu(e.loi, 400), o: chu(e.o, 120), ma: chu(e.ma, 40), n: Math.max(1, nguyen(e.n, 999)), d: e.d, t: nguyen(e.t, 4e12) })),
    xong: ds(b.xong).filter(id => VIEC.some(v => v.id === id)),
  };
}

export function gop(st, g, now = Date.now()) { // sua st tai cho, tra ve true neu co thay doi
  const lt = (st.lt ||= {}), mt = (st._mt ||= {}), hom = gioVN(now).d;
  const cham = k => { mt['lt.' + k] = Math.max(now, (mt['lt.' + k] || 0) + 1, +st._resetAt || 0); };
  const muc = k => (lt[k] ||= { sec: 0, dsec: {} });
  let doi = false;
  const cu = lt.uedit, loMoi = g.lo > (cu?.may?.[g.may]?.lo || 0);
  const gioMoi = g.gio.filter(x => x.s > (cu?.may?.[g.may]?.tg?.[x.d] || 0)), loiMoi = loMoi ? g.loi : [];
  if (gioMoi.length || loiMoi.length) {
    const o = muc('uedit'), m = ((o.may ||= {})[g.may] ||= { lo: 0, tg: {} });
    for (const x of gioMoi) m.tg[x.d] = x.s;
    o.tg = {};
    for (const y of Object.values(o.may)) for (const [d, s] of Object.entries(y.tg)) o.tg[d] = (o.tg[d] || 0) + s;
    const ds = (o.loi ||= []);
    for (const e of loiMoi) {
      const x = ds.find(y => y.k === e.k);
      if (x) { x.n += e.n; if (e.t >= x.t) Object.assign(x, { d: e.d, t: e.t, loi: e.loi, o: e.o }); } else ds.push({ ...e, d0: e.d });
    }
    ds.sort((a, b) => a.t - b.t); o.loi = ds.slice(-GIOI_HAN.loi);
    m.lo = Math.max(m.lo, g.lo);
    cham('uedit'); doi = true;
  }
  for (const id of g.xong) for (const [k, i] of [['ugame', id], LIEN[id]].filter(Boolean)) {
    const m = (muc(k).done ||= {}); if (!m[i]) { m[i] = hom; cham(k); doi = true; }
  }
  if (doi) { const o = muc('uedit'), n = o.ghi?.d === hom ? o.ghi.n : 0; o.ghi = { d: hom, n: n + 1 }; cham('uedit'); }
  return doi;
}

export async function GET() {
  try { return json(xem((await readCurrent(PATH))?.state)); }
  catch (e) { return json({ error: 'Không đọc được tiến độ' }, 502); }
}

export async function POST(req) {
  const text = await req.text();
  if (text.length > 100_000) return json({ error: 'Dữ liệu quá lớn' }, 413);
  let g; try { g = docGoi(JSON.parse(text)); } catch (e) { g = null; }
  if (!g) return json({ error: 'Gói dữ liệu không hợp lệ' }, 400);
  try {
    for (let i = 0; i < 4; i++) {
      const cur = await readCurrent(PATH);
      if (!cur?.state) return json({ error: 'Chưa có tiến độ trên mạng. Hãy mở dashboard một lần rồi thử lại.' }, 409);
      const st = structuredClone(cur.state), ghi = st.lt?.uedit?.ghi; // giu cur.state nguyen ven de sao luu
      if (!gop(st, g)) return json(xem(st)); // khong co gi moi thi khong ton luot ghi
      if (ghi?.d === gioVN(Date.now()).d && ghi.n >= GIOI_HAN.ghiMoiNgay) return json({ error: 'Hôm nay đã ghi quá nhiều lần, mai sẽ tự gửi tiếp' }, 429);
      const luot = congLuot(cur.luot, 1);
      if (luot.n > TRAN_THANG) return json({ error: LOI_HET_LUOT }, 429);
      try {
        luot.n += await saoLuu(cur, st);
        await put(PATH, JSON.stringify({ app: 'luyen-csharp', savedAt: new Date().toISOString(), luot, state: st }),
          { access: 'private', contentType: 'application/json', addRandomSuffix: false, cacheControlMaxAge: 60, ifMatch: cur.etag });
        return json(xem(st));
      } catch (e) { // trang web vua luu xen vao: doc lai ban moi roi gop lai
        console.error('unity put', i, e && e.message);
        await new Promise(r => setTimeout(r, 200 * (i + 1)));
      }
    }
  } catch (e) { console.error('unity POST', e && e.message); }
  return json({ error: 'Không lưu được, sẽ thử lại sau' }, 502);
}
