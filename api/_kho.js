// Phan dung chung cua cac file trong api/ (ten bat dau bang _ nen Vercel khong tao duong dan rieng).
import { get } from '@vercel/blob';

export const json = (obj, status = 200) => new Response(JSON.stringify(obj), {
  status, headers: { 'content-type': 'application/json; charset=utf-8', 'cache-control': 'no-store' },
});

// ETag doc qua get() la header HTTP; khi CDN nen gzip/br no thanh ETag "yeu" (W/"..."), ma put({ ifMatch }) chi nhan ETag "manh".
// Truoc day client giu ETag yeu nen moi lan luu deu bi tu choi (kho chung dung yen tu 12/12). Luon dua ve dang manh.
export const strongEtag = e => String(e || '').replace(/^W\//, '') || null;

export async function readCurrent(path) {
  const r = await get(path, { access: 'private', useCache: false, headers: { 'accept-encoding': 'identity' } });
  if (!r || r.statusCode !== 200) return null;
  const text = await new Response(r.stream).text();
  const j = JSON.parse(text);
  return { etag: strongEtag(r.blob.etag), state: j.state ?? null, savedAt: j.savedAt ?? null, luot: j.luot ?? null };
}

// Goi Blob mien phi: 2.000 luot ghi/liet ke moi thang, qua thi Vercel khoa kho 30 ngay (khong doc duoc ca tien do).
// So luot da dung nam canh `state` trong sync/default.json va tang cung moi lan ghi, nen khong ton them luot nao.
// Chua tinh anh nhat ky va luot xem danh sach ban sao luu, vi vay dung lai som hon han muc.
export const TRAN_THANG = 1850;
export const LOI_HET_LUOT = 'Tháng này sắp hết lượt lưu miễn phí nên tạm dừng lưu lên mạng, sang tháng sẽ tự lưu lại';
export function congLuot(cu, them, now = Date.now()) {
  const tu = new Date(now + 7 * 3600e3).toISOString().slice(0, 10), t = tu.slice(0, 7); // thang theo gio Viet Nam
  return cu?.t === t ? { ...cu, n: cu.n + them } : { t, tu, n: them };
}
