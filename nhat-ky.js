/* Nhat ky lam game: tab "Nhat ky" cua trang #u-game. Moi muc la mot khoa rieng S.lt['nk-<id>'] = {moc, ten, ghi, d, truoc, sau, an},
   nen hai may cung them muc thi khi gop khong mat muc nao. Xoa = {xoa:1} de may khac biet ma xoa theo.
   truoc/sau = {id, w, h}: anh nam o Vercel Blob (api/anh.js), trong S chi giu ma anh. */
(root => {
'use strict';
const RONG_TOI_DA = 1600, NANG = 350_000, ANH_MOI_NGAY = 40; // giu ngoai han muc mien phi cua Vercel Blob (1 GB, 2.000 lan ghi moi thang)
const O = [['truoc', 'Trước'], ['sau', 'Sau']];
let C, nhap = null, ban = false; // C: ham dung chung cua app.js; nhap: muc dang viet; ban: dang gui anh

const src = a => a.url || `/api/anh?id=${a.id}`;
const ds = () => Object.entries(C.S().lt).filter(([k, x]) => k.startsWith('nk-') && x && !x.xoa).map(([k, x]) => ({ id: k.slice(3), ...x }))
  .sort((a, b) => b.d.localeCompare(a.d) || b.id.localeCompare(a.id));
const moc = id => C.D().game.moc.find(m => m.id === id);
const tenMoc = id => moc(id) ? `Milestone ${id.slice(1)}: ${moc(id).ten}` : 'Khác';

function hinh(x) {
  const { esc } = C, a = x.sau || x.truoc; if (!a) return '';
  const img = (y, t) => `<img loading="lazy" src="${esc(src(y))}" width="${+y.w}" height="${+y.h}" alt="${esc(`${t}: ${x.ten}`)}" style="aspect-ratio:${+a.w}/${+a.h}">`;
  if (!x.truoc || !x.sau) return `<figure class="nk-1">${img(a, x.sau ? 'Ảnh game' : 'Trước')}${x.sau ? '' : '<figcaption>Ảnh trước khi làm. Làm xong thì bấm Sửa để thêm ảnh sau.</figcaption>'}</figure>`;
  const side = (y, t, c) => `<div class="doi-s canh-s doi-${c}"><span class="doi-tag">${t}</span>${img(y, t)}</div>`;
  return C.slider(side(x.truoc, 'Trước', 'a') + side(x.sau, 'Sau', 'b'), ['Trước', 'Sau'], '', ' canh nk-doi');
}

function moForm(x, m) {
  bo();
  nhap = x ? { id: x.id, moc: x.moc, ten: x.ten, ghi: x.ghi || '', d: x.d, truoc: x.truoc, sau: x.sau, an: !!x.an } : { moc: m || C.mocDangLam(), ten: '', ghi: '', d: C.today(), an: false };
}
function bo() { for (const [k] of O) if (nhap?.[k]?.url) URL.revokeObjectURL(nhap[k].url); nhap = null; }

function form() {
  const { esc } = C, f = nhap, cu = ds().find(x => x.id !== f.id && x.sau);
  const o = ([k, t]) => { const a = f[k];
    return `<div class="nk-o" data-nk-o="${k}"><span class="f">Ảnh ${t.toLowerCase()}</span>${a
      ? `<div class="nk-xem"><img src="${esc(src(a))}" alt="Ảnh ${t.toLowerCase()} đã chọn"></div><div class="row"><label class="btn small ghost nk-chon">Đổi ảnh<input type="file" accept="image/*" data-nk-file="${k}"></label><button type="button" class="btn small ghost" data-nk="bo-anh" data-o="${k}">Bỏ ảnh</button></div>`
      : `<label class="nk-tha nk-chon"><b>Chọn ảnh ${t.toLowerCase()}</b><span>hoặc kéo thả vào đây, hoặc dán bằng Ctrl+V</span><input type="file" accept="image/*" data-nk-file="${k}"></label>${k === 'truoc' && cu ? '<div class="row"><button type="button" class="btn small ghost" data-nk="anh-cu">Dùng ảnh sau của mục gần nhất</button></div>' : ''}`}</div>`; };
  return `<div class="card nk-form"><div class="card-h" style="margin-bottom:0"><h2>${f.id ? 'Sửa mục nhật ký' : 'Thêm mục nhật ký'}</h2></div>
    <div class="uform"><div><label class="f" for="nk-ten">Bạn vừa làm được gì?</label><input class="in" id="nk-ten" data-nk-f="ten" maxlength="120" placeholder="Ví dụ: Walker biết đuổi theo player" value="${esc(f.ten)}"></div>
      <div class="nk-2"><div><label class="f" for="nk-moc">Milestone</label><select class="in" id="nk-moc" data-nk-f="moc">${C.D().game.moc.map(m => `<option value="${m.id}"${m.id === f.moc ? ' selected' : ''}>${m.id.slice(1)}. ${esc(m.ten)}</option>`).join('')}</select></div>
      <div><label class="f" for="nk-d">Ngày</label><input class="in" type="date" id="nk-d" data-nk-f="d" value="${esc(f.d)}"></div></div></div>
    <div class="nk-anh">${O.map(o).join('')}</div>
    <label class="f" for="nk-ghi">Ghi chú</label><textarea class="in" id="nk-ghi" data-nk-f="ghi" rows="4" maxlength="4000" placeholder="Làm thế nào, chỗ nào khó, lần sau muốn sửa gì">${esc(f.ghi)}</textarea>
    <label class="nk-an"><input type="checkbox" data-nk-f="hien"${f.an ? '' : ' checked'}> Hiện mục này ở trang giới thiệu game</label>
    <div class="row" style="margin-top:14px"><button class="btn" data-nk="luu"${ban ? ' disabled' : ''}>${ban ? 'Đang lưu…' : 'Lưu'}</button><button class="btn ghost" data-nk="huy"${ban ? ' disabled' : ''}>Hủy</button></div></div>`;
}

function html() {
  const { esc, md } = C, L = ds(), hien = L.filter(x => !x.an).length;
  // milestone da xong het viec ma chua co muc nao: nhac ghi lai
  const quen = C.D().game.moc.find(m => C.xongMoc(m) && !L.some(x => x.moc === m.id));
  const muc = x => `<article class="ustep nk"><div class="ustep-h gv"><div><h3>${esc(x.ten)}</h3><p class="muted gb">${esc(C.uDate(x.d))}${x.an ? ' · Không hiện ở trang giới thiệu' : ''}</p></div>
      <div class="row"><button class="btn small ghost" data-nk="sua" data-id="${esc(x.id)}">Sửa</button><button class="btn small ghost" data-nk="xoa" data-id="${esc(x.id)}">Xóa</button></div></div>${hinh(x)}${x.ghi ? `<div class="md nk-ghi">${md(x.ghi)}</div>` : ''}</article>`;
  const nhom = [...C.D().game.moc].reverse().map(m => m.id).concat('').map(id => [id, L.filter(x => (moc(x.moc) ? x.moc : '') === id)]).filter(([, a]) => a.length);
  return `<div class="nk-dau"><p class="muted">Chụp game trước và sau khi làm một việc, để thấy game lớn lên từng milestone.</p><div class="row">${nhap ? '' : '<button class="btn" data-nk="them">Thêm mục</button>'}${hien ? '<a class="btn ghost" href="game.html" target="_blank" rel="noopener">Xem trang giới thiệu</a>' : ''}</div></div>
    ${quen && !nhap ? `<div class="notice">Bạn đã xong ${esc(tenMoc(quen.id))} mà chưa ghi nhật ký. <button class="btn small" data-nk="them" data-moc="${quen.id}">Ghi lại milestone này</button></div>` : ''}
    ${nhap ? form() : ''}
    ${nhom.map(([id, a]) => `<h2 class="nk-moc">${esc(tenMoc(id))}</h2>${a.map(muc).join('')}`).join('') || (nhap ? '' : '<p class="muted">Chưa có mục nào. Mục đầu tiên nên là ảnh project trống, để sau này có cái so sánh.</p>')}`;
}

/* ---------- Anh ---------- */
async function thuNho(file) { // thu ve toi da 1600px, nen WebP (Safari khong nen duoc WebP thi dung JPEG)
  const bm = await createImageBitmap(file); let r = Math.min(1, RONG_TOI_DA / Math.max(bm.width, bm.height)), kq;
  for (const q of [.85, .75, .6, .5]) {
    const c = document.createElement('canvas'); c.width = Math.max(1, Math.round(bm.width * r)); c.height = Math.max(1, Math.round(bm.height * r));
    const g = c.getContext('2d'); g.fillStyle = '#fff'; g.fillRect(0, 0, c.width, c.height); g.imageSmoothingQuality = 'high'; g.drawImage(bm, 0, 0, c.width, c.height);
    const nen = t => new Promise(ok => c.toBlob(ok, t, q));
    let b = await nen('image/webp'); if (b?.type !== 'image/webp') b = await nen('image/jpeg');
    kq = { blob: b, w: c.width, h: c.height };
    if (b.size <= NANG) break;
    r *= .85;
  }
  bm.close(); return kq;
}
async function nhanAnh(k, file) {
  if (!file || !nhap || ban) return;
  const f = nhap;
  try {
    const a = await thuNho(file); if (nhap !== f) return;
    if (f[k]?.url) URL.revokeObjectURL(f[k].url);
    f[k] = { ...a, url: URL.createObjectURL(a.blob) }; C.ve();
  } catch (e) { C.toast('Không đọc được ảnh này. Hãy thử ảnh PNG hoặc JPG'); }
}
async function gui(a) {
  if (!a) return null;
  if (!a.blob) return { id: a.id, w: a.w, h: a.h };
  let n = {}; try { n = JSON.parse(localStorage.getItem('nkAnh')) || {}; } catch (e) { /* bo qua */ }
  if (n.d !== C.today()) n = { d: C.today(), n: 0 };
  if (n.n >= ANH_MOI_NGAY) throw new Error(`Hôm nay đã gửi ${ANH_MOI_NGAY} ảnh, mai hãy thêm tiếp`);
  let r; try { r = await fetch('/api/anh', { method: 'POST', headers: { 'content-type': a.blob.type }, body: a.blob }); } catch (e) { throw new Error('Không có mạng nên chưa gửi được ảnh'); }
  const j = await r.json().catch(() => ({})); if (!r.ok || !j.id) throw new Error(j.error || 'Máy chủ không nhận ảnh');
  try { localStorage.setItem('nkAnh', JSON.stringify({ d: n.d, n: n.n + 1 })); } catch (e) { /* bo qua */ }
  return { id: j.id, w: a.w, h: a.h };
}
async function luu() {
  const f = nhap; f.ten = f.ten.trim();
  if (!f.ten) { C.toast('Hãy ghi bạn vừa làm được gì'); return document.getElementById('nk-ten').focus(); }
  if (!f.d) f.d = C.today();
  ban = true; C.ve();
  try {
    for (const [k] of O) { const a = await gui(f[k]); if (f[k]?.url) URL.revokeObjectURL(f[k].url); f[k] = a; } // anh da gui xong thi lan thu lai khong gui nua
    const id = f.id || Date.now().toString(36) + Math.random().toString(36).slice(2, 5);
    C.S().lt['nk-' + id] = { sec: 0, dsec: {}, moc: f.moc, ten: f.ten, ghi: f.ghi.trim(), d: f.d, truoc: f.truoc, sau: f.sau, ...(f.an ? { an: 1 } : {}) };
    nhap = null; C.save(true); C.toast('Đã lưu vào nhật ký');
  } catch (e) { C.toast(`${e.message}. Nội dung bạn viết vẫn còn ở đây`); }
  ban = false; if (C.dangMo()) C.ve();
}

/* ---------- Su kien ---------- */
function batDau(c) {
  C = c;
  document.addEventListener('click', ev => {
    const b = ev.target.closest('[data-nk]'); if (!b) return;
    const d = b.dataset, x = d.id && ds().find(y => y.id === d.id);
    if (d.nk === 'luu') return ban ? undefined : luu();
    if (ban) return;
    if (d.nk === 'xoa') {
      if (!d.sure) { d.sure = 1; b.textContent = 'Bấm lần nữa để xóa'; return; }
      if (nhap?.id === d.id) bo();
      C.S().lt['nk-' + d.id] = { sec: 0, dsec: {}, xoa: 1 }; C.save(true);
    }
    if (d.nk === 'them' || (d.nk === 'sua' && x)) { moForm(x, d.moc); C.ve(); document.querySelector('.nk-form').scrollIntoView({ block: 'start' }); return document.getElementById('nk-ten').focus({ preventScroll: true }); }
    if (d.nk === 'huy') bo();
    if (d.nk === 'bo-anh') { if (nhap[d.o].url) URL.revokeObjectURL(nhap[d.o].url); delete nhap[d.o]; }
    if (d.nk === 'anh-cu') { const y = ds().find(z => z.id !== nhap.id && z.sau); if (y) nhap.truoc = { ...y.sau }; }
    C.ve();
  });
  document.addEventListener('input', ev => { const k = ev.target.dataset?.nkF; if (!k || !nhap) return; if (k === 'hien') nhap.an = !ev.target.checked; else nhap[k] = ev.target.value; });
  document.addEventListener('change', ev => { const k = ev.target.dataset?.nkFile; if (k) nhanAnh(k, ev.target.files[0]); });
  document.addEventListener('paste', ev => {
    if (!nhap || !C.dangMo()) return;
    const f = [...(ev.clipboardData?.files || [])].find(x => x.type.startsWith('image/')); if (!f) return;
    ev.preventDefault(); const k = !nhap.truoc ? 'truoc' : 'sau';
    nhanAnh(k, f).then(() => C.toast(`Đã dán vào ảnh ${k === 'truoc' ? 'trước' : 'sau'}`));
  });
  const vung = ev => nhap && ev.target.closest?.('[data-nk-o]');
  document.addEventListener('dragover', ev => { const o = vung(ev); document.querySelectorAll('.nk-o.keo').forEach(x => x !== o && x.classList.remove('keo')); if (o) { ev.preventDefault(); o.classList.add('keo'); } else if (nhap && C.dangMo()) ev.preventDefault(); });
  document.addEventListener('drop', ev => { if (!nhap || !C.dangMo()) return; ev.preventDefault(); const o = vung(ev); if (o) { o.classList.remove('keo'); nhanAnh(o.dataset.nkO, ev.dataTransfer.files[0]); } }); // tha truot ra ngoai o thi khong mo anh de len trang
}
root.NhatKy = { batDau, html, ds };
})(globalThis);
