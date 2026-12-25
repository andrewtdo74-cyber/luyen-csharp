// GET /api/nhat-ky -> du lieu cho trang gioi thieu game (game.html). Chi doc, va chi tra cac muc nhat ky duoc chon hien ra,
// nen nguoi xem trang gioi thieu khong tai tien do hoc va khong the ghi gi vao kho chung.
import { readFileSync } from 'node:fs';
import { json, readCurrent } from './_kho.js';

const GAME = JSON.parse(readFileSync(new URL('../data/game-unity.json', import.meta.url), 'utf8'));
const anh = a => a && /^[a-f0-9]{24}$/.test(a.id) ? { id: a.id, w: +a.w || 16, h: +a.h || 9 } : null;

export function loc(st) {
  const muc = Object.entries(st?.lt || {}).filter(([k, x]) => k.startsWith('nk-') && x && !x.xoa && !x.an)
    .map(([k, x]) => ({ id: k.slice(3), moc: String(x.moc || ''), ten: String(x.ten || ''), ghi: String(x.ghi || ''), d: String(x.d || ''), truoc: anh(x.truoc), sau: anh(x.sau) }))
    .sort((a, b) => a.d.localeCompare(b.d) || a.id.localeCompare(b.id));
  const gt = GAME.tai_lieu.find(x => x.id === 'tong-quan')?.md.split('\n\n')[0] || '';
  return { ten: GAME.ten, gioiThieu: gt, moc: GAME.moc.map(m => ({ id: m.id, ten: m.ten })), muc };
}

export async function GET() {
  try {
    const r = json(loc((await readCurrent('sync/default.json'))?.state));
    r.headers.set('cache-control', 'public, max-age=0, s-maxage=60'); // nhieu nguoi xem cung luc van chi doc kho moi phut mot lan
    return r;
  } catch (e) { return json({ error: 'Không đọc được nhật ký' }, 502); }
}
