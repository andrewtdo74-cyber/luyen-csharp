// Dong bo tien do giua cac may: luu 1 file JSON rieng tu tren Vercel Blob, khoa bang "ma dong bo".
// GET  /api/sync            -> { state, etag }  (state = null neu chua co)
// PUT  /api/sync {state, base} -> { etag, luot }  hoac 409 { conflict, state, etag } neu may khac vua luu
// Mac dinh dung kho chung sync/default.json; header x-sync-key (tuy chon, ban cu) chon kho rieng theo SHA-256 cua ma.
import { put } from '@vercel/blob';
import { createHash } from 'node:crypto';
import { LOI_HET_LUOT, TRAN_THANG, congLuot, json, readCurrent, strongEtag } from './_kho.js';
import { saoLuu } from './_sao_luu.js';

const MAX_BYTES = 2_000_000;
const CHUNG = 'sync/default.json';
const cungBan = (a, b) => !!a && !!b && a.replace(/"/g, '') === b.replace(/"/g, '');

function chinhMoc(st, now = Date.now()) { // moc sua o tuong lai (dong ho may sai, hoac ai do co y) se thang moi lan sua sau do, ke ca khoi phuc ban sao luu
  const han = now + 3600e3, mt = st._mt || {};
  if (st._resetAt > han) st._resetAt = now;
  for (const k in mt) if (mt[k] > han) mt[k] = now;
}

function blobPath(req) {
  const key = (req.headers.get('x-sync-key') || '').trim();
  if (!key) return CHUNG; // kho chung mac dinh (dashboard chi mot nguoi dung)
  if (!/^[A-Za-z0-9-]{12,64}$/.test(key)) return null;
  return 'sync/' + createHash('sha256').update('luyen-csharp:' + key).digest('hex') + '.json';
}

export async function GET(req) {
  const path = blobPath(req);
  if (!path) return json({ error: 'Mã đồng bộ không hợp lệ' }, 400);
  try {
    const cur = await readCurrent(path);
    return json(cur || { state: null, etag: null });
  } catch (e) {
    return json({ error: 'Không đọc được dữ liệu đồng bộ' }, 502);
  }
}

export async function PUT(req) {
  const path = blobPath(req);
  if (!path) return json({ error: 'Mã đồng bộ không hợp lệ' }, 400);
  const text = await req.text();
  if (text.length > MAX_BYTES) return json({ error: 'Dữ liệu quá lớn' }, 413);
  let body;
  try { body = JSON.parse(text); } catch (e) { return json({ error: 'JSON không hợp lệ' }, 400); }
  if (!body || typeof body.state !== 'object' || body.state === null) return json({ error: 'Thiếu state' }, 400);
  chinhMoc(body.state);
  const opts = { access: 'private', contentType: 'application/json', addRandomSuffix: false, cacheControlMaxAge: 60 };
  const base = strongEtag(body.base);
  if (base) opts.ifMatch = base;
  let chua = null, luot; // chua: ban cu chua sao luu
  if (path === CHUNG) try {
    chua = await readCurrent(path);
    luot = congLuot(chua?.luot, 1);
    if (luot.n > TRAN_THANG) return json({ error: LOI_HET_LUOT }, 429);
    if (chua && cungBan(chua.etag, base)) { luot.n += await saoLuu(chua, body.state); chua = null; } // lech ETag thi lenh put ben duoi thuong bi tu choi, khong co gi bi ghi de
  } catch (e) {
    console.error('sync sao luu', e && e.message);
    return json({ error: 'Chưa sao lưu được bản cũ nên chưa ghi đè' }, 502);
  }
  try {
    const r = await put(path, JSON.stringify({ app: 'luyen-csharp', savedAt: new Date().toISOString(), luot, state: body.state }), opts);
    if (chua) await saoLuu(chua, body.state).catch(() => {}); // hai ETag viet khac nhau nhung van la mot ban
    return json({ etag: r.etag, luot });
  } catch (e) {
    // May khac vua luu (ETag lech) hoac file da ton tai khi may nay chua co ban goc: tra ban moi nhat de client gop.
    try {
      const cur = await readCurrent(path);
      if (cur && cur.etag !== base) return json({ conflict: true, ...cur }, 409);
    } catch (e2) { /* bo qua, bao loi chung ben duoi */ }
    console.error('sync PUT failed', path, base, e && e.message);
    return json({ error: 'Không lưu được dữ liệu đồng bộ' }, 502);
  }
}
