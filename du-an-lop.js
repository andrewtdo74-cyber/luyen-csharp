/* Trang "Du an lop" (#u-match3, #u-match3-<ma viec>): lo trinh du an cuoi khoa Match-3 RPG, tach voi game zombie ca nhan (#u-game).
   Du lieu: data/match3.json, sinh tu tools/match3/. Tien do: S.lt.um3 = {done: {ma viec: ngay}, de: ghi chu ve de bai}. */
(root => {
'use strict';
let C, tab = 'viec', moc = '', phan = 0; // C: ham dung chung cua app.js
const LOAI = { doan: ['Tùy đề', 'Phỏng đoán: giữ hay bỏ tùy đề của thầy'], them: ['Làm thêm', 'Chỉ làm khi còn thời gian'] };
const G = () => C.D().match3, xong = id => !!C.S().lt.um3?.done?.[id];
const viec = () => G().moc.flatMap(m => m.viec.map(v => ({ ...v, m })));
const buoi = v => C.D().lichUnity.buoi.find(b => b.buoi === v.buoi), toi = (u, v) => C.uQua(u, buoi(v));
// viec nen lam: viec da toi luot truoc, theo thu tu buoi; het thi lay viec sap toi. Khong goi y viec "Lam them"
const tiep = () => [...viec()].sort((a, b) => a.buoi - b.buoi).find(v => !xong(v.id) && v.loai !== 'them');
const dem = ds => ds.filter(v => xong(v.id)).length;
const cs = id => { const { LS, esc } = C, on = id.match(/^on(\d+)$/); return on ? `<a href="#unity-${+on[1]}-on">Ôn C# buổi ${+on[1]}</a>` : `<a href="#lesson-${id}">${esc(LS[id]?.title || id)}</a>${C.lessonDone(id) ? ' (đã học)' : ''}`; };

function the(v, trongBuoi) { // the mot viec; trongBuoi: dang o trang #unity-N nen khong nhac lai ten buoi
  const { esc, inline, uCheck, uTen, uDate, uState } = C, b = buoi(v), l = LOAI[v.loai];
  const nhan = l ? ` <span class="chip" title="${l[1]}">${l[0]}</span>` : '', cho = !xong(v.id) && !trongBuoi && v.loai !== 'them' && toi(uState(), v) ? ' <span class="chip warn">Đã tới lượt</span>' : '';
  return `<div class="ustep${xong(v.id) ? ' done' : ''}"><div class="ustep-h gv"><h3>${inline(v.ten)}${nhan}${cho}</h3>${uCheck('um3', v.id)}</div><p class="gx"><b>Xong khi:</b> ${inline(v.xong)}</p>
    <p class="muted gb">${trongBuoi ? `<a href="#u-match3-${v.id}">Giai đoạn ${v.m.id.slice(1)}: ${esc(v.m.ten)}</a>` : `Làm sau <a href="#unity-${b.buoi}">buổi ${b.buoi}: ${esc(uTen(b))}</a>, ${esc(uDate(b.ngay))}`}${v.cs.length ? ` · C# liên quan: ${v.cs.map(cs).join(', ')}` : ''}</p>
    ${v.goi_y.length ? `<div class="md m3-gy"><details><summary>Gợi ý</summary><div><ul>${v.goi_y.map(g => `<li>${inline(g)}</li>`).join('')}</ul></div></details></div>` : ''}</div>`;
}

function ve(go) {
  const { $, esc, md, uHead, uKpis, uState, uDate, daysBetween } = C, v = $('#v-upage'), u = uState(), g = G();
  if (!u || !g) { v.innerHTML = uHead('Dự án lớp', 'Không tải được dữ liệu dự án.'); return; }
  const all = viec(), t = tiep(), cuoi = u.L.buoi.at(-1), con = daysBetween(u.v.d, cuoi.ngay);
  if (go === 'de-bai' || go === 'thiet-ke') { tab = go === 'de-bai' ? 'de' : 'tk'; go = ''; history.replaceState(null, '', '#u-match3'); }
  if (go) { const x = all.find(y => y.id === go); tab = 'viec'; if (x) moc = x.m.id; history.replaceState(null, '', '#u-match3'); }
  const sel = g.moc.find(m => m.id === moc) || t?.m || g.moc[0]; moc = sel.id;
  const muc = tab === 'tk' ? g.thiet_ke : g.de_bai;
  let main;
  if (tab === 'viec') main = `<div class="learn"><div class="ladder">${g.moc.map(m => { const k = dem(m.viec), n = m.viec.length, b = m.viec.map(x => x.buoi); return `<button class="rung ${k === n ? 'full' : ''}" aria-pressed="${m === sel}" data-m3moc="${m.id}"><span class="n">${m.id.slice(1)}</span><span><span class="nm">${esc(m.ten)}</span><br><span class="pc">Buổi ${Math.min(...b)}–${Math.max(...b)} · ${k}/${n} việc</span><span class="bar" style="display:block"><i style="width:${Math.round(k / n * 100)}%"></i></span></span></button>`; }).join('')}</div>
    <div><div class="lvhead"><div><span class="muted">Giai đoạn ${sel.id.slice(1)}</span><h2>${esc(sel.ten)}</h2><p class="muted" style="margin:4px 0 0">${esc(sel.y)}</p></div></div>
    ${sel.viec.map(x => the({ ...x, m: sel })).join('')}
    <p class="muted" style="font-size:14px;margin-top:16px"><b>Tùy đề</b> là phần phỏng đoán, giữ hay bỏ tùy đề của thầy. <b>Làm thêm</b> chỉ làm khi còn thời gian. Việc không có nhãn thì game Match-3 RPG nào cũng cần.</p></div></div>`;
  else { phan = Math.min(phan, muc.length - 1); const de = tab === 'de' ? `<div class="m3-de"><label class="f" for="m3-de" style="margin-top:0">Đề bài của thầy và ghi chú của bạn</label><textarea class="in" id="m3-de" data-m3de placeholder="Dán đề bài vào đây khi thầy phát, hoặc ghi câu trả lời của thầy và ý tưởng của bạn...">${esc(C.S().lt.um3?.de || '')}</textarea><p class="muted" style="font-size:13.5px">Tự lưu khi gõ và tự đồng bộ sang máy khác. Có đề rồi thì nhắn Claude "cập nhật lộ trình Match-3 theo đề của thầy".</p></div>` : '';
    main = tab === 'de' ? `<div class="m3-hai"><div class="md">${muc.map(p => `<h2>${esc(p.ten)}</h2>${md(p.md)}`).join('')}</div>${de}</div>`
      : `<div class="learn"><div class="ladder gl">${muc.map((p, i) => `<button class="rung" aria-pressed="${i === phan}" data-m3phan="${i}"><span class="nm">${esc(p.ten)}</span></button>`).join('')}</div><div class="md"><h2 style="margin-top:0">${esc(muc[phan].ten)}</h2>${md(muc[phan].md)}</div></div>`; }
  v.innerHTML = uHead('Dự án lớp', `${esc(g.ten)} · dự án cuối khóa, bảo vệ ở buổi ${cuoi.buoi}, ${esc(uDate(cuoi.ngay, true))}`)
    + (g.co_de ? '' : `<div class="notice"><b>Chưa có đề bài chính thức.</b> Lộ trình này soạn theo tên dự án và tên từng buổi trong lịch lớp. <a href="#u-match3-de-bai">Xem phần nào là phỏng đoán</a></div>`)
    + uKpis([[`${dem(all)}/${all.length}`, 'Việc đã xong'], [`${dem(all.filter(x => x.loai === 'can'))}/${all.filter(x => x.loai === 'can').length}`, 'Việc bắt buộc phải có'], [all.filter(x => !xong(x.id) && x.loai !== 'them' && toi(u, x)).length, 'Việc đã tới lượt, chưa làm'], [con > 0 ? `${con} ngày` : con === 0 ? 'Hôm nay' : 'Đã qua', con >= 0 ? 'Tới buổi bảo vệ' : 'Buổi bảo vệ']])
    + `<div class="m3-hang"><div class="card ucard"><span class="lbl">Việc tiếp theo</span>${t ? `<b class="t">${esc(t.ten)}</b><span class="s">${toi(u, t) ? 'Đã tới lượt' : `Nên làm sau buổi ${t.buoi}, ${esc(uDate(buoi(t).ngay))}`} · giai đoạn ${t.m.id.slice(1)}: ${esc(t.m.ten)}</span><div class="row uc-act"><a class="btn small" href="#u-match3-${t.id}">Mở việc này</a></div>` : '<b class="t">Đã làm hết việc trong lộ trình</b><span class="s">Chúc bạn bảo vệ tốt.</span>'}</div>
      <div class="card ucard"><span class="lbl">Bản chơi thử</span><b class="t">Chơi thử 5 màn ngay trên trình duyệt</b><span class="s">Chơi được trên điện thoại. Có chế độ xem từng bước của một lượt và chỉnh số liệu.</span><div class="row uc-act"><a class="btn small" href="choi-match3/index.html">Mở bản chơi thử</a></div></div></div>`
    + `<div class="utabs" role="tablist" aria-label="Nội dung dự án">${[['viec', 'Lộ trình'], ['tk', 'Thiết kế đề xuất'], ['de', 'Đề bài']].map(([k, x]) => `<button type="button" role="tab" aria-selected="${tab === k}" data-m3tab="${k}">${x}</button>`).join('')}</div>${main}`;
  if (go) requestAnimationFrame(() => $(`[data-udone="um3:${go}"]`, v)?.closest('.ustep').scrollIntoView({ block: 'center' }));
}

const cuaBuoi = n => G() ? viec().filter(v => v.buoi === n) : [];
const dong = () => { const t = G() && tiep(), all = G() && viec(); return all ? `Dự án cuối khóa: <a href="#u-match3">${C.esc(G().ten)}</a>, xong ${dem(all)}/${all.length} việc.${t ? ` Tiếp theo: <a href="#u-match3-${t.id}">${C.esc(t.ten)}</a>` : ''}` : ''; };

function batDau(c) {
  C = c;
  document.addEventListener('click', e => { const d = e.target.closest('button')?.dataset; if (!d) return; const y = scrollY;
    if (d.m3tab) tab = d.m3tab; else if (d.m3moc) moc = d.m3moc; else if (d.m3phan) phan = +d.m3phan; else return;
    ve(); scrollTo(0, y); C.$(d.m3tab ? `[data-m3tab="${tab}"]` : d.m3moc ? `[data-m3moc="${moc}"]` : `[data-m3phan="${phan}"]`)?.focus({ preventScroll: true }); });
  document.addEventListener('input', e => { if ('m3de' in e.target.dataset) { C.ltS('um3').de = e.target.value; C.giuTam(); } }); // luu ngay tren may, len kho chung khi roi o
  document.addEventListener('change', e => { if ('m3de' in e.target.dataset) C.save(); });
}
root.DuAnLop = { batDau, ve, the, cuaBuoi, dong };
})(window);
