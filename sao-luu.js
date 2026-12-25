/* Quay lai ngay truoc (nut o trang Cai dat). Ban sao luu do may chu tu chup truoc khi kho chung bi ghi de (api/_sao_luu.js);
   o day chi liet ke (api/sao-luu.js), so voi hien tai va khoi phuc qua duong dong bo san co. */
(root => {
'use strict';
let C, ds = [], xem = null, ban = false; // C: ham dung chung cua app.js; xem: ban dang so sanh {b, st}; ban: dang khoi phuc

/* ---------- So sanh 2 ban tien do ---------- */
const obj = x => x && typeof x === 'object' ? x : {};
const daXong = x => !!(x?.firstDone || x?.status === 'done');
const viecU = st => Object.entries(obj(st.lt)).flatMap(([k, x]) => /^u(\d|game)/.test(k) ? Object.keys(obj(x?.done)).filter(i => x.done[i]).map(i => k + ':' + i) : []);
const giay = st => { // gio hoc C# (bai tap + bai giang) va gio hoc Unity
  let s = 0; for (const x of Object.values(obj(st.ex))) s += +x?.timeSec || 0;
  for (const x of Object.values(obj(st.lt))) { s += +x?.sec || 0; for (const y of Object.values(obj(x?.tg))) s += +y || 0; }
  return s;
};
function tomTat(st) {
  return { bai: Object.keys(obj(st.ex)).filter(k => daXong(st.ex[k])), hoc: Object.keys(obj(st.lessons)), unity: viecU(st), giay: giay(st) };
}
function soSanh(cu, nay) { // mat: dang co ma ban cu chua co; lai: ban cu co ma bay gio khong con
  const a = tomTat(cu), b = tomTat(nay), hieu = (x, y) => x.filter(k => !y.includes(k));
  return { cu: a, nay: b, mat: { bai: hieu(b.bai, a.bai), hoc: hieu(b.hoc, a.hoc) }, lai: { bai: hieu(a.bai, b.bai), hoc: hieu(a.hoc, b.hoc) } };
}

/* ---------- Giao dien ---------- */
const TEN = 'Quay lại ngày trước';
const ngay = b => C.uDate(b.ngay, true), thoiDiem = b => `${b.gio} ${ngay(b)}`;
async function goi(q = '') {
  let r; try { r = await fetch('/api/sao-luu' + q, { cache: 'no-store' }); } catch (e) { throw new Error('Không có mạng nên chưa mở được bản sao lưu.'); }
  const j = await r.json().catch(() => ({})); if (!r.ok) throw new Error(j.error || 'Máy chủ trả lỗi ' + r.status);
  return j;
}
const loi = e => C.modal(TEN, `<div class="notice warn" role="alert">${C.esc(e.message)}</div><button class="btn small" data-sl="mo">Thử lại</button>`);

function veDs() {
  const { esc } = C, n = tomTat(C.S());
  C.modal(TEN, `<p class="muted" style="margin-top:0">Bây giờ: ${n.bai.length} bài tập và ${n.hoc.length} bài học đã xong. Chọn một bản để xem khác gì, chưa có gì thay đổi cho tới khi bạn xác nhận.</p>
    ${ds.length ? `<div class="list">${ds.map(b => `<div class="item sl"><div><div class="t">${esc(ngay(b))}</div><div class="s">${b.loai === 'truoc' ? `Lúc ${b.gio}, ngay trước khi tiến độ bị xóa hoặc thay cả bản` : `Lưu lúc ${b.gio}`}</div><div class="s">${b.bai} bài tập, ${b.hoc} bài học đã xong</div></div><button class="btn small ghost" data-sl="xem" data-id="${esc(b.id)}" aria-label="Xem bản ${esc(thoiDiem(b))}">Xem</button></div>`).join('')}</div>`
      : '<p>Chưa có bản nào. Bản đầu tiên sẽ có sau khi tiến độ được lưu lên mạng.</p>'}`);
}
function veXem() {
  const { esc } = C, { b, st } = xem, r = soSanh(st, C.S());
  const hang = (t, x, y) => `<tr><td>${t}</td><td class="num">${x}</td><td class="num">${y}</td></tr>`;
  const ke = (t, x) => { const L = [...x.hoc.map(k => 'Bài học ' + C.tenHoc(k)), ...x.bai.map(k => `${k} ${C.tenBai(k)}`)]; return L.length ? `<p><b>${t} (${L.length}):</b> ${esc(L.slice(0, 8).join('; '))}${L.length > 8 ? ` và ${L.length - 8} bài khác` : ''}</p>` : ''; };
  C.modal(b.loai === 'truoc' ? `Bản lúc ${thoiDiem(b)}` : `Bản ngày ${ngay(b)}`, `<table><thead><tr><th></th><th class="num">Bản này</th><th class="num">Bây giờ</th></tr></thead><tbody>
      ${hang('Bài tập đã xong', r.cu.bai.length, r.nay.bai.length)}${hang('Bài học đã xong', r.cu.hoc.length, r.nay.hoc.length)}${hang('Việc Unity đã đánh dấu', r.cu.unity.length, r.nay.unity.length)}${hang('Giờ học đã bấm', C.fmtLong(r.cu.giay), C.fmtLong(r.nay.giay))}</tbody></table>
    ${ke('Sẽ lấy lại', r.lai)}${ke('Sẽ trở lại chưa xong', r.mat)}
    <p class="muted">Ghi chú, nhật ký, sổ lỗi và cài đặt cũng trở về như lúc đó, trên mọi máy đang đồng bộ. Bản hiện tại được giữ lại trong danh sách, nên đổi ý vẫn quay về được.</p>
    ${C.tat() ? '<div class="notice warn">Đồng bộ đang tắt trên máy này. Hãy bật lại ở trang Cài đặt rồi mới khôi phục.</div>' : ''}
    <div class="row"><button class="btn" data-sl="lam"${C.tat() ? ' disabled' : ''}>Quay lại bản này</button><button class="btn ghost" data-sl="ds">Chọn bản khác</button></div>`);
}

async function mo() {
  C.modal(TEN, '<p class="muted" role="status">Đang tải danh sách…</p>');
  try { ds = (await goi()).ds; if (dangMo()) veDs(); } catch (e) { if (dangMo()) loi(e); }
}
async function moXem(id) {
  const b = ds.find(x => x.id === id); if (!b) return;
  C.modal(TEN, '<p class="muted" role="status">Đang tải bản này…</p>');
  try { xem = { b, st: (await goi('?id=' + encodeURIComponent(id))).state }; if (dangMo()) veXem(); } catch (e) { if (dangMo()) loi(e); }
}
const dangMo = () => !document.getElementById('modal').hidden;
async function lam(nut) {
  if (ban || !xem) return;
  ban = true; nut.disabled = true; nut.textContent = 'Đang khôi phục…';
  const { b, st } = xem;
  let kq; try { kq = await C.khoiPhuc(st); } catch (e) { kq = 'Khôi phục bị lỗi: ' + e.message; }
  ban = false; xem = null;
  if (kq) return loi(new Error(kq));
  C.closeModal(); C.toast(`Đã quay lại bản ${b.loai === 'truoc' ? 'lúc ' + thoiDiem(b) : 'ngày ' + ngay(b)}`);
}

function batDau(c) {
  C = c;
  document.addEventListener('click', ev => {
    const n = ev.target.closest('[data-sl]'); if (!n || ban) return;
    const v = n.dataset.sl;
    if (v === 'mo') mo(); else if (v === 'ds') veDs(); else if (v === 'xem') moXem(n.dataset.id); else if (v === 'lam') lam(n);
  });
}
root.SaoLuu = { batDau, tomTat, soSanh };
})(globalThis);
