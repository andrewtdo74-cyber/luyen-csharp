// Xem cac ban sao luu tien do (tao boi _sao_luu.js). Chi doc: khong co duong nao de xoa hay sua ban sao luu tu ben ngoai.
// Khoi phuc la viec cua trang web: no tai mot ban ve roi luu qua PUT /api/sync nhu "Nhap file".
// GET /api/sao-luu          -> { ds: [{ id, ngay, gio, loai, bai, hoc }] }  moi nhat truoc
// GET /api/sao-luu?id=...   -> { state, savedAt }
import { json, readCurrent } from './_kho.js';
import { chupNgay, duong, lietKe } from './_sao_luu.js';

export async function GET(req) {
  const id = new URL(req.url).searchParams.get('id');
  try {
    if (id != null) {
      const p = duong(id); if (!p) return json({ error: 'Mã bản sao lưu không hợp lệ' }, 400);
      const r = await readCurrent(p);
      return r?.state ? json({ state: r.state, savedAt: r.savedAt }) : json({ error: 'Không có bản sao lưu này' }, 404);
    }
    let ds = await lietKe();
    if (!ds.length) { // lan dau dung: chup luon ban hien tai, khoi doi toi ngay mai
      const cur = await readCurrent('sync/default.json');
      if (cur?.state) { await chupNgay(cur); ds = await lietKe(); }
    }
    return json({ ds: ds.map(({ path, luc, ...b }) => b) });
  } catch (e) {
    console.error('sao-luu GET', e && e.message);
    return json({ error: 'Không đọc được bản sao lưu' }, 502);
  }
}
