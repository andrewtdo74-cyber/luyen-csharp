// Anh cua nhat ky lam game (tab Nhat ky o #u-game). Trinh duyet da thu nho anh truoc khi gui.
// POST /api/anh   (than la file webp/jpeg) -> { id }   id = SHA-256 cua noi dung, nen gui lai cung anh khong ton them cho hay luot ghi
// GET  /api/anh?id=...                     -> file anh, giu trong cache mai mai (noi dung cua mot id khong bao gio doi)
import { get, head, put } from '@vercel/blob';
import { createHash } from 'node:crypto';
import { json } from './_kho.js';

export const TOI_DA = 600_000;
const duong = id => `nhat-ky/${id}`;

export function loaiAnh(b) { // xem byte dau file, khong tin content-type nguoi gui khai
  if (b[0] === 0xff && b[1] === 0xd8 && b[2] === 0xff) return 'image/jpeg';
  if (b.length > 12 && b.toString('latin1', 0, 4) === 'RIFF' && b.toString('latin1', 8, 12) === 'WEBP') return 'image/webp';
  return null;
}

export async function GET(req) {
  const id = new URL(req.url).searchParams.get('id') || '';
  if (!/^[a-f0-9]{24}$/.test(id)) return json({ error: 'Mã ảnh không hợp lệ' }, 400);
  try {
    const r = await get(duong(id), { access: 'private' });
    if (!r || r.statusCode !== 200) return json({ error: 'Không có ảnh này' }, 404);
    return new Response(r.stream, { headers: { 'content-type': r.blob.contentType, 'cache-control': 'public, max-age=31536000, s-maxage=31536000, immutable', 'x-content-type-options': 'nosniff' } });
  } catch (e) {
    console.error('anh GET', e && e.message);
    return json({ error: 'Không đọc được ảnh' }, 502);
  }
}

export async function POST(req) {
  const tu = req.headers.get('sec-fetch-site');
  if (tu && tu !== 'same-origin') return json({ error: 'Chỉ gửi ảnh được từ dashboard' }, 403);
  if (+req.headers.get('content-length') > TOI_DA) return json({ error: 'Ảnh quá lớn' }, 413);
  const b = Buffer.from(await req.arrayBuffer());
  if (b.length > TOI_DA) return json({ error: 'Ảnh quá lớn' }, 413);
  const loai = loaiAnh(b);
  if (!loai) return json({ error: 'Chỉ nhận ảnh WebP hoặc JPEG' }, 415);
  const id = createHash('sha256').update(b).digest('hex').slice(0, 24);
  if (await head(duong(id)).catch(() => null)) return json({ id });
  try {
    await put(duong(id), b, { access: 'private', contentType: loai, addRandomSuffix: false, allowOverwrite: true, cacheControlMaxAge: 31536000 });
    return json({ id });
  } catch (e) {
    console.error('anh POST', e && e.message);
    return json({ error: 'Không lưu được ảnh' }, 502);
  }
}
