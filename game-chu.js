/* Game zombie ban console (#zombie, #zombie-<manh>): hoc xong moi level C# thi viet them mot manh vao cung mot project Rider.
   Du lieu: data/game-console.json (sinh tu tools/game_console/), chi tai khi can. Tien do: S.lt['zc<n>'] = {done: {b<buoc>: ngay}}.
   Code cat tam de mang sang may khac: S.lt.zcode = {n, code, at}, chi mot ban moi nhat cho gon kho dong bo. */
(root => {
'use strict';
let C, G = null, dangTai = null, dan = {}, kq = {}, mo = {}, giai = {}, cur = 0; // dan: output da dan; kq: ket qua so; mo: buoc dang mo; giai: loi giai da mo
const buocXong = (n, k) => !!C.S().lt['zc' + n]?.done?.['b' + k];
const manh = n => G.manh[n - 1], dem = m => m.buoc.filter((_, i) => buocXong(m.n, i + 1)).length, manhXong = m => dem(m) === m.buoc.length;
const conHoc = n => C.LV(n).lessons.filter(l => !C.lessonDone(l));
const tiep = () => G.manh.find(m => !manhXong(m));

function tai() {
  return G ? Promise.resolve(true) : (dangTai ||= fetch('data/game-console.json', { cache: 'no-cache' }).then(r => r.ok ? r.json() : Promise.reject(r.status)).then(j => { G = j; return true; }).catch(() => { dangTai = null; return false; }));
}

/* ---------- Trang chinh ---------- */
function trangThai(m) { // [chu, mau]
  const k = dem(m), h = conHoc(m.n).length;
  return k === m.buoc.length ? ['Đã xong', 'ok'] : k ? [`Đang làm ${k}/${m.buoc.length}`, 'warn'] : h ? [`Sau Level ${m.n}`, ''] : ['Làm được rồi', 'key'];
}
const caiDat = `<ol><li>Mở Rider, chọn <b>New Solution</b>, loại <b>Console</b>, đặt tên <code>ZombieConsole</code>. Đây là project riêng, không chung với <code>HocCSharp</code>.</li>
<li>Chọn cùng bản .NET bạn đang dùng để học, rồi bấm <b>Create</b>.</li><li>Mở <code>Program.cs</code>, xóa hết code có sẵn. Từ mảnh 1 tới mảnh cuối đều viết tiếp trong project này.</li></ol>`;
function veChinh(v) {
  const { esc, inline } = C, t = tiep(), xong = G.manh.filter(manhXong).length, h = t ? conHoc(t.n) : [];
  const cuoi = G.manh.at(-1).buoc.at(-1).man.split('\n'), tu = cuoi.findLastIndex(x => x.startsWith('--- DEM'));
  const the = !t ? '<div class="card zc-tiep"><div><h2>Xong cả 16 mảnh!</h2><p class="muted">Bạn đã tự viết một game hoàn chỉnh. Mở lại mảnh 16, mục "Tự chế thêm" để gửi game cho bạn bè.</p></div></div>'
    : `<div class="card zc-tiep"><div><span class="muted">Mảnh tiếp theo</span><h2>${t.n}. ${esc(t.ten)}</h2><p>${inline(t.mota)}</p><p class="muted">${t.buoc.length} bước, khoảng ${t.phut} phút.${h.length ? ` Nên học xong Level ${t.n} trước, còn ${h.length} bài.` : ''}</p></div>
      <div class="row">${h.length ? `<a class="btn" href="#lesson-${h[0]}">Học tiếp Level ${t.n}</a><a class="btn ghost" href="#zombie-${t.n}">Xem trước mảnh ${t.n}</a>` : `<a class="btn" href="#zombie-${t.n}">${dem(t) ? 'Làm tiếp' : 'Bắt đầu'} mảnh ${t.n}</a>`}</div></div>`;
  v.innerHTML = `<div class="pagehead"><div><h1>Game zombie</h1><p class="muted">Học xong mỗi level, bạn viết thêm một mảnh vào cùng một game chữ. Đủ ${G.manh.length} mảnh là có game hoàn chỉnh.</p></div><span class="chip ${xong ? 'ok' : ''}">${xong}/${G.manh.length} mảnh</span></div>
    <div class="zc-dau"><div>${the}<div class="md"><details${xong || t && dem(t) ? '' : ' open'}><summary>Chuẩn bị một lần: tạo project ZombieConsole</summary><div>${caiDat}</div></details>
      <details><summary>Cách làm một mảnh</summary><div><ol><li>Đọc yêu cầu của bước, xem màn hình mẫu.</li><li>Tự viết trong Rider. Bí thì mở từng gợi ý một.</li><li>Chạy, gõ đúng những gì mẫu đã gõ, dán kết quả vào ô so.</li><li>Khớp thì bước tự đánh dấu xong. Lời giải nằm cuối mỗi bước, để dành cho lúc bí hẳn.</li></ol></div></details></div></div>
      <figure class="zc-hinh"><pre class="zc-man">${C.expectHTML(cuoi.slice(tu).join('\n'))}</pre><figcaption class="muted">Game của bạn sau mảnh 16</figcaption></figure></div>
    <div class="sec"><h2>${G.manh.length} mảnh</h2><div class="list">${G.manh.map(m => { const [c, mau] = trangThai(m); return `<a class="item" href="#zombie-${m.n}"><span class="tag">${m.n}</span><span><span class="t">${esc(m.ten)}</span><br><span class="s">${inline(m.mota)}</span></span><span class="chip ${mau}">${c}</span></a>`; }).join('')}</div></div>`;
}

/* ---------- Trang mot manh ---------- */
const goHTML = lan => lan.map((l, i) => { // gop chu go lap lai: ban x3
  const g = []; for (const x of l) g.at(-1)?.[0] === x ? g.at(-1)[1]++ : g.push([x, 1]);
  return `<p class="zc-go">${lan.length > 1 ? `<b>Lần chạy ${i + 1}:</b> ` : '<b>Gõ lần lượt:</b> '}${g.map(([x, k]) => `<kbd>${C.esc(x)}</kbd>${k > 1 ? `<span class="muted">× ${k}</span>` : ''}`).join(' ')}</p>`;
}).join('');
const manHTML = b => { const moi = new Set(b.moi); return b.man.split('\n').map((x, i) => { const h = C.expectHTML(x); return !b.moi.length || moi.has(i) ? h : `<span class="cu">${h}</span>`; }).join('\n'); };
const giaiHTML = b => b.khac.map(([d, ds]) => `<div class="zc-khac"><span class="muted">Quanh dòng ${d}</span><pre>${ds.map(([k, x]) => `<span class="${k === '+' ? 'them' : k === '-' ? 'bo' : 'giu'}"><i aria-hidden="true">${k}</i>${k === '-' ? `<s>${C.esc(x)}</s>` : C.hl(x, 'csharp') || ' '}</span>`).join('')}</pre></div>`).join('');
function buocHTML(m, b, k, dau) { // dau: buoc dau tien chua xong, mo san
  const { esc, md, inline } = C, id = `${m.n}-${k}`, xong = buocXong(m.n, k), r = kq[id];
  const so = b.so ? `<details class="zc-so"${dan[id] || r ? ' open' : ''}><summary>So kết quả của bạn</summary><div><label class="f" for="zc-dan-${id}" style="margin-top:0">Chép hết chữ trong khung Run rồi dán vào đây</label><textarea class="code out" id="zc-dan-${id}" data-zcdan="${id}" spellcheck="false" autocapitalize="off">${esc(dan[id] || '')}</textarea><div class="row"><button class="btn small" data-zcso="${id}">So kết quả</button></div><div class="zc-kq" aria-live="polite">${r ? ketQua(m, b, k, r) : ''}</div></div></details>` : '';
  return `<details class="ustep zc-b${xong ? ' done' : ''}" id="zc-b${k}"${(mo[id] ?? dau) ? ' open' : ''} data-zcb="${id}"><summary class="ustep-h"><span class="n" aria-hidden="true">${xong ? '✓' : k}</span><h3>${inline(b.ten)}</h3></summary>
    <div class="md">${md(b.md)}</div>
    ${b.man ? `<h4>Màn hình mẫu</h4>${b.go.some(l => l.length) ? goHTML(b.go) : ''}<pre class="zc-man" tabindex="0" aria-label="Màn hình mẫu bước ${k}">${manHTML(b)}</pre><p class="muted zc-chu">${b.giong ? 'Màn hình giống hệt bước trước.' : b.moi.length ? 'Phần mờ là phần đã có từ bước trước.' : ''}${b.go.some(l => l.length) ? ' Chữ tô màu là chữ bạn gõ.' : ''}</p>` : ''}
    <div class="md zc-them"><h4>Gợi ý</h4>${b.goi_y.map((g, i) => `<details><summary>Gợi ý ${i + 1}</summary><div>${md(g)}</div></details>`).join('')}
    ${so}<details class="zc-giai"${giai[id] ? ' open' : ''}><summary>Lời giải của bước này</summary><div>${giai[id] ? `<p class="muted">Dòng xanh là thêm vào, dòng gạch đỏ là bỏ đi. Đã bỏ qua những dòng chỉ đổi thụt lề. Tự gõ lại, đừng sao chép.</p>${giaiHTML(b)}` : `<p>Thử các gợi ý ở trên trước nhé. Vẫn bí hẳn thì mở, đọc hiểu rồi đóng lại và tự gõ.</p><button class="btn small ghost" data-zcgiai="${id}">Mở lời giải</button>`}</div></details></div>
    <label class="uchk"><input type="checkbox" data-zcx="${id}"${xong ? ' checked' : ''}> Xong bước này</label></details>`;
}
function ketQua(m, b, k, r) {
  if (r.ok) return `<div class="res ok"><b>Khớp với màn hình mẫu.</b> Bước ${k} đã xong.${k < m.buoc.length ? ` <a href="#zc-b${k + 1}" data-zcden="${m.n}-${k + 1}">Sang bước ${k + 1}</a>` : ''}</div>`;
  return `<div class="res bad"><b>Khác ở dòng ${r.line + 1}.</b><pre>Mẫu:    ${C.esc(r.exp)}\nCủa bạn: ${C.esc(r.act)}</pre><span class="muted" style="font-size:14px">Xem lại khoảng trắng, dấu câu, chữ hoa. ${b.go.some(l => l.length) ? 'Kiểm tra bạn đã gõ đúng thứ tự như mẫu.' : ''}${/new Random\(7\)/.test(m.code) ? ' Số ngẫu nhiên lệch thì kiểm tra <code>new Random(7)</code>.' : ''}</span></div>`;
}
const luc = at => { const d = new Date(at); return `${d.toLocaleTimeString('vi-VN', { hour: '2-digit', minute: '2-digit' })} ngày ${d.getDate()}/${d.getMonth() + 1}`; };
function benHTML(m) {
  const z = C.S().lt.zcode;
  return `<aside class="zc-ben"><div class="card"><h2 class="h">Tiến độ mảnh ${m.n}</h2><div class="bar" style="margin:10px 0"><i style="width:${Math.round(dem(m) / m.buoc.length * 100)}%"></i></div><ol class="zc-muc">${m.buoc.map((b, i) => `<li class="${buocXong(m.n, i + 1) ? 'xong' : ''}"><a href="#zc-b${i + 1}" data-zcden="${m.n}-${i + 1}">${C.inline(b.ten)}</a></li>`).join('')}</ol></div>
    <div class="card"><h2 class="h">Code của bạn</h2><p class="muted">Dán <code>Program.cs</code> vào đây để cất, mở máy khác vẫn thấy. Chỉ giữ bản mới nhất.</p><textarea class="code" id="zc-code" aria-label="Code của bạn" data-zccode spellcheck="false" autocapitalize="off">${C.esc(z?.code || '')}</textarea>
    <p class="muted" id="zc-luc">${z?.code ? `Cất lúc ${luc(z.at)}, ở mảnh ${z.n}.` : 'Chưa cất code nào.'}</p><div class="row"><button class="btn small ghost" data-zcchep>Sao chép code</button><button class="btn small ghost" data-zchoi>Nhờ Claude gợi ý</button></div></div></aside>`;
}
function veManh(v, m) {
  const { esc, inline, md } = C, h = conHoc(m.n), tr = m.n > 1 && !manhXong(manh(m.n - 1)) && manh(m.n - 1), s = manh(m.n + 1);
  const nhac = tr ? `Mảnh này viết tiếp từ mảnh ${tr.n}. <a href="#zombie-${tr.n}">Làm nốt mảnh ${tr.n}: ${esc(tr.ten)}</a>` : h.length ? `Mảnh này dùng kiến thức Level ${m.n}. Còn ${h.length} bài chưa học: ${h.map(l => `<a href="#lesson-${l}">${esc(C.LS(l).title)}</a>`).join(', ')}.` : '';
  v.innerHTML = `<a class="crumb" href="#zombie">← 16 mảnh</a><div class="pagehead"><div><span class="muted">Mảnh ${m.n} · Level ${m.n}</span><h1>${esc(m.ten)}</h1><p class="muted">${inline(m.mota)}</p></div><span class="chip">khoảng ${m.phut} phút</span></div>
    ${nhac ? `<div class="notice">${nhac}</div>` : ''}
    <div class="zc-hai"><div><div class="md">${md(m.md)}<p><b>Dùng tới:</b> ${inline(m.dung)}</p></div>${m.buoc.map((b, i) => buocHTML(m, b, i + 1, i === m.buoc.findIndex((_, j) => !buocXong(m.n, j + 1)))).join('')}
      ${manhXong(m) ? `<div class="res ok zc-xong"><b>Xong mảnh ${m.n}!</b> ${s ? `Mảnh sau: <a href="#zombie-${s.n}">${esc(s.ten)}</a>${conHoc(s.n).length ? `, làm khi học xong Level ${s.n}.` : '.'}` : 'Bạn vừa viết xong cả một game.'}</div>` : ''}
      <div class="sec md"><h2>Tự chế thêm</h2><p class="muted">Không bắt buộc. Đổi nhiều thì màn hình sẽ khác mẫu của mảnh sau, nên cất lại một bản code gốc trước.</p>${md(m.them)}</div>
      <div class="md"><details class="zc-giai"${giai['m' + m.n] ? ' open' : ''}><summary>Toàn bộ code sau mảnh ${m.n}</summary><div>${giai['m' + m.n] ? C.codeBlock(m.code, 'csharp') : `<p>Dùng để đối chiếu khi code của bạn lệch quá xa và không tìm ra chỗ sai.</p><button class="btn small ghost" data-zcgiai="m${m.n}">Mở code đầy đủ</button>`}</div></details></div></div>${benHTML(m)}</div>`;
  v.querySelectorAll('.zc-b .zc-man').forEach(cuonToiMoi);
}
function cuonToiMoi(p) { // man hinh dai: cuon toi phan moi dau tien, chua lai vai dong
  const k = manh(cur).buoc[+p.closest('.zc-b').dataset.zcb.split('-')[1] - 1], d = k.moi[0] || 0, cao = p.scrollHeight / Math.max(1, k.man.split('\n').length);
  if (p.offsetHeight) p.scrollTop = Math.max(0, (d - 2) * cao);
}

async function ve(n) {
  const v = C.$('#v-zombie'); cur = n || 0;
  if (!G) { v.innerHTML = '<p class="muted">Đang tải…</p>'; if (!await tai()) { v.innerHTML = '<div class="notice warn">Không tải được dữ liệu game. Hãy tải lại trang.</div>'; return; } if (!/^#zombie(-\d+)?$/.test(location.hash) || cur !== (n || 0)) return; }
  n && manh(n) ? veManh(v, manh(n)) : (cur = 0, veChinh(v));
}
const veLai = () => { const y = scrollY; ve(cur); scrollTo(0, y); };
function danhDau(id, xong) {
  const [n, k] = id.split('-').map(Number), m = (C.ltS('zc' + n).done ||= {});
  if (xong) m['b' + k] = C.today(); else delete m['b' + k];
  C.save();
}
function den(id) { mo[id] = true; veLai(); const el = document.getElementById('zc-b' + id.split('-')[1]); el?.scrollIntoView({ block: 'start' }); el?.querySelector('summary').focus({ preventScroll: true }); }

/* ---------- The o trang Hoc va dong nhac o Hom nay ---------- */
const theTrong = (n, kieu) => { tai().then(ok => { if (ok) document.querySelectorAll(`[data-zcthe="${kieu}${n}"]`).forEach(e => { e.outerHTML = kieu === 'the' ? the(n) : nhac(); }); }); return `<span data-zcthe="${kieu}${n}"></span>`; };
function the(n) {
  if (n < 1 || n > 16) return '';
  if (!G) return theTrong(n, 'the');
  const m = manh(n), k = dem(m), h = conHoc(n).length;
  return `<div class="card zc-the" style="margin-top:16px"><div><b>Game zombie, mảnh ${n}: ${C.esc(m.ten)}</b><p class="muted" style="margin:4px 0 0">${k === m.buoc.length ? 'Đã viết xong mảnh này.' : k ? `Đang làm ${k}/${m.buoc.length} bước.` : `${C.inline(m.mota)} Khoảng ${m.phut} phút${h ? ', làm sau khi học xong level này' : ''}.`}</p></div><a class="btn small ghost" href="#zombie-${n}">${k === m.buoc.length ? 'Xem lại' : k ? 'Làm tiếp' : 'Mở mảnh ' + n}</a></div>`;
}
function nhac() { // chi nhac khi da dat muc tieu ngay va manh ke tiep da du kien thuc
  if (!G) return theTrong(0, 'nhac');
  const t = tiep(); if (!t || conHoc(t.n).length) return '';
  return `<div class="notice row" style="justify-content:space-between"><span><b>Còn sức? Viết tiếp game zombie.</b> Mảnh ${t.n}: ${C.esc(t.ten)}, khoảng ${t.phut} phút.</span><a class="btn small" href="#zombie-${t.n}">Mở mảnh ${t.n}</a></div>`;
}

function hoiClaude(m) {
  const k = m.buoc.findIndex((_, i) => !buocXong(m.n, i + 1)), b = m.buoc[Math.max(0, k)], code = C.S().lt.zcode?.code || '(chưa dán code)';
  return `Tôi đang tự viết game zombie console bằng C#, mảnh ${m.n} "${m.ten}", bước ${Math.max(0, k) + 1} "${b.ten}".\n\nYêu cầu của bước:\n${b.md}\n\nCode hiện tại của tôi:\n\`\`\`csharp\n${code}\n\`\`\`\n\nTôi mới học tới Level ${m.n} (${m.dung.replace(/`/g, '')}). Chỉ cho tôi chỗ đang sai và gợi ý từng bước nhỏ. Đừng viết lời giải, đừng dùng kiến thức cao hơn. Code không ghi chú, chuỗi tiếng Việt không dấu.`;
}
function gan(v) {
  v.addEventListener('click', ev => {
    const t = ev.target.closest('[data-zcso],[data-zcgiai],[data-zcden],[data-zcchep],[data-zchoi]'); if (!t) return;
    const d = t.dataset;
    if (d.zcden) { ev.preventDefault(); return den(d.zcden); }
    if (d.zcgiai) { giai[d.zcgiai] = true; return veLai(); }
    if (d.zcso) {
      const id = d.zcso, [n, k] = id.split('-').map(Number), b = manh(n).buoc[k - 1];
      if (!(dan[id] || '').trim()) return C.toast('Hãy dán kết quả trong khung Run vào ô trước.');
      kq[id] = C.compareOut(dan[id], b.man); if (kq[id].ok) { danhDau(id, true); mo[id] = true; }
      veLai(); return v.querySelector(`[data-zcso="${id}"]`)?.focus({ preventScroll: true });
    }
    if ('zcchep' in d) { const c = C.S().lt.zcode?.code; return c ? C.copyText(c, 'Đã chép code') : C.toast('Chưa cất code nào.'); }
    if ('zchoi' in d) C.copyText(hoiClaude(manh(cur)), 'Đã chép câu hỏi, dán vào Claude');
  });
  v.addEventListener('change', ev => { const id = ev.target.dataset.zcx; if (!id) return; danhDau(id, ev.target.checked); mo[id] = !ev.target.checked; veLai(); document.querySelector(`[data-zcb="${id}"]>summary`)?.focus({ preventScroll: true }); });
  v.addEventListener('input', ev => {
    const t = ev.target; if (t.dataset.zcdan) dan[t.dataset.zcdan] = t.value;
    if ('zccode' in t.dataset) { C.S().lt.zcode = { n: cur, code: t.value.trim() && t.value, at: Date.now() }; C.$('#zc-luc').textContent = t.value.trim() ? `Cất lúc ${luc(Date.now())}, ở mảnh ${cur}.` : 'Chưa cất code nào.'; C.save(); }
  });
  v.addEventListener('toggle', ev => { const id = ev.target.dataset?.zcb; if (id) { mo[id] = ev.target.open; if (ev.target.open) { const p = ev.target.querySelector('.zc-man'); if (p) cuonToiMoi(p); } } }, true);
}
root.GameChu = { batDau: c => { C = c; gan(C.$('#v-zombie')); }, ve, the, nhac };
})(window);
