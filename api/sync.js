// Dong bo tien do giua cac may: luu 1 file JSON rieng tu tren Vercel Blob, khoa bang "ma dong bo".
// GET  /api/sync            -> { state, etag }  (state = null neu chua co)
// PUT  /api/sync {state, base} -> { etag }  hoac 409 { conflict, state, etag } neu may khac vua luu
// Mac dinh dung kho chung sync/default.json; header x-sync-key (tuy chon, ban cu) chon kho rieng theo SHA-256 cua ma.
import { get, put } from '@vercel/blob';
import { createHash } from 'node:crypto';

const MAX_BYTES = 2_000_000;
const json = (obj, status = 200) => new Response(JSON.stringify(obj), {
  status, headers: { 'content-type': 'application/json; charset=utf-8', 'cache-control': 'no-store' },
});

function blobPath(req) {
  const key = (req.headers.get('x-sync-key') || '').trim();
  if (!key) return 'sync/default.json'; // kho chung mac dinh (dashboard chi mot nguoi dung)
  if (!/^[A-Za-z0-9-]{12,64}$/.test(key)) return null;
  return 'sync/' + createHash('sha256').update('luyen-csharp:' + key).digest('hex') + '.json';
}

async function readCurrent(path) {
  const r = await get(path, { access: 'private', useCache: false });
  if (!r || r.statusCode !== 200) return null;
  const text = await new Response(r.stream).text();
  return { etag: r.blob.etag, state: JSON.parse(text).state ?? null };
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
  const payload = JSON.stringify({ app: 'luyen-csharp', savedAt: new Date().toISOString(), state: body.state });
  const opts = { access: 'private', contentType: 'application/json', addRandomSuffix: false, cacheControlMaxAge: 60 };
  if (body.base) opts.ifMatch = body.base;
  try {
    const r = await put(path, payload, opts);
    return json({ etag: r.etag });
  } catch (e) {
    // May khac vua luu (ETag lech) hoac file da ton tai khi may nay chua co ban goc: tra ban moi nhat de client gop.
    try {
      const cur = await readCurrent(path);
      if (cur && cur.etag !== body.base) return json({ conflict: true, ...cur }, 409);
    } catch (e2) { /* bo qua, bao loi chung ben duoi */ }
    return json({ error: 'Không lưu được dữ liệu đồng bộ' }, 502);
  }
}
