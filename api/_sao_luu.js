// Sao luu tien do hoc, dung chung cho api/sync.js, api/unity.js (hai noi ghi kho chung) va api/sao-luu.js (xem lai).
// Ban sao duoc chup NGAY TRUOC khi kho chung bi ghi de, nen khong can lich chay rieng:
//   ngay   lan ghi dau tien cua mot ngay: giu lai ban cuoi cung cua ngay hoc truoc do
//   truoc  lan ghi lam mat du lieu (Xoa toan bo, Nhap file, khoi phuc, hoac ai do ghi ban thieu bai): giu ban ngay truoc do
// Ten file mang san thong tin de liet ke khong phai mo tung file: sao-luu/2026-12-24T224105-ngay-b35-h12.json
//   (gio Viet Nam luc ban do duoc luu, loai, so bai tap da xong, so bai hoc da xong)
import { del, list, put } from '@vercel/blob';

const DAU = 'sao-luu/';
export const GIU_NGAY = 60;       // qua so ngay nay thi moi thang chi giu ban cuoi cung
export const TRUOC_MOI_NGAY = 20; // tran so ban 'truoc' moi ngay, de khong ai lam het han muc ghi; giu cac ban som nhat
const MA = /^(\d{4}-\d\d-\d\d)T(\d\d)(\d\d)(\d\d)-(ngay|truoc)-b(\d+)-h(\d+)$/;
const NHOM = ['ex', 'lessons', 'lt', 'days', 'tests', 'log'];

const vn = ms => new Date(ms + 7 * 3600e3).toISOString(); // gio Viet Nam (UTC+7, khong doi gio mua)
const ngayVN = ms => vn(ms).slice(0, 10);
const obj = x => x && typeof x === 'object' ? x : {};
export const dem = st => ({
  bai: Object.values(obj(st?.ex)).filter(x => x?.firstDone || x?.status === 'done').length,
  hoc: Object.keys(obj(st?.lessons)).length,
});

export function matDuLieu(cu, moi) { // ghi `moi` de len `cu` co lam mat gi khong
  if ((+moi._resetAt || 0) > (+cu._resetAt || 0)) return true;
  if (NHOM.some(m => Object.keys(obj(cu[m])).some(k => !(k in obj(moi[m]))))) return true;
  return dem(moi).bai < dem(cu).bai;
}

export const duong = id => MA.test(id) ? `${DAU}${id}.json` : null;
export function docTen(pathname) {
  const id = pathname.slice(DAU.length).replace(/\.json$/, ''), m = MA.exec(id);
  return m && { id, ngay: m[1], gio: `${m[2]}:${m[3]}`, loai: m[5], bai: +m[6], hoc: +m[7] };
}

export async function lietKe() { // moi nhat truoc. Moi lan goi ton 1 luot trong 2.000 luot ghi/liet ke mien phi moi thang
  const { blobs } = await list({ prefix: DAU, limit: 1000 });
  return blobs.map(b => ({ ...docTen(b.pathname), path: b.pathname, luc: +new Date(b.uploadedAt) })).filter(b => b.id)
    .sort((a, b) => b.id.localeCompare(a.id));
}

export function canXoa(ds, now) { // ds moi nhat truoc
  const han = ngayVN(now - GIU_NGAY * 864e5), thang = new Set();
  return ds.filter(b => {
    if (b.ngay >= han) return false;
    const t = b.ngay.slice(0, 7);
    if (b.loai === 'truoc' || thang.has(t)) return true;
    thang.add(t); return false;
  });
}

async function chup(cur, loai, luc) {
  const n = dem(cur.state), ten = `${DAU}${vn(luc).slice(0, 19).replace(/:/g, '')}-${loai}-b${n.bai}-h${n.hoc}.json`;
  // ten tinh tu noi dung ban goc, nen chup lai cung mot ban chi ghi de chinh no
  await put(ten, JSON.stringify({ app: 'luyen-csharp', savedAt: new Date(luc).toISOString(), state: cur.state }),
    { access: 'private', contentType: 'application/json', addRandomSuffix: false, allowOverwrite: true });
}

export const chupNgay = cur => chup(cur, 'ngay', Date.parse(cur.savedAt) || Date.now());

// Goi ngay truoc khi ghi `moi` de len `cur` (ket qua readCurrent). Loi khi sap mat du lieu thi nem ra de noi goi dung ghi;
// loi o ban hang ngay thi chi bao nhat ky, khong chan viec luu tien do. Tra ve so luot ghi/liet ke da dung.
export async function saoLuu(cur, moi, now = Date.now()) {
  if (!cur?.state) return 0;
  const luc = Date.parse(cur.savedAt) || now, mat = matDuLieu(cur.state, moi), sangNgay = ngayVN(luc) < ngayVN(now);
  if (!mat && !sangNgay) return 0;
  try {
    if (sangNgay) await chup(cur, 'ngay', luc).catch(() => chup(cur, 'ngay', luc));
    else if ((await lietKe()).filter(b => b.loai === 'truoc' && ngayVN(b.luc) === ngayVN(now)).length < TRUOC_MOI_NGAY) await chup(cur, 'truoc', luc);
  } catch (e) {
    console.error('sao luu', e && e.message);
    if (mat) throw new Error('Chưa sao lưu được bản cũ nên chưa ghi đè');
  }
  if (sangNgay) try { // moi ngay don mot lan
    const bo = canXoa(await lietKe(), now); if (bo.length) await del(bo.map(b => b.path));
  } catch (e) { console.error('don sao luu', e && e.message); }
  return 2;
}
