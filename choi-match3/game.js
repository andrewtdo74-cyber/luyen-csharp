// Giao dien ban choi thu Match-3 RPG. Luat choi nam o luat.js, so lieu o du-lieu.js.
import { DA, QUAI, CHIEU, NHOM, macDinh } from './du-lieu.js';
import { Tran, ke } from './luat.js';
import { DA_HINH, QUAI_HINH, HIEP_SI, BIEU } from './hinh.js';
const $ = s => document.querySelector(s);
const doc = k => { try { return JSON.parse(localStorage.getItem('m3r.' + k)); } catch (e) { return null; } }, ghi = (k, v) => { try { v == null ? localStorage.removeItem('m3r.' + k) : localStorage.setItem('m3r.' + k, JSON.stringify(v)); } catch (e) { /* bo nho bi chan */ } };
const so = v => String(Math.round(v * 100) / 100).replace('.', ',');

/* ----- so lieu: mac dinh + phan da chinh ----- */
const GOC = macDinh(), P = { ...GOC }, chinh = doc('chinh') || {};
for (const k in chinh) if (k in GOC && Number.isFinite(chinh[k])) P[k] = chinh[k]; else delete chinh[k];
const daChinh = () => NHOM.flatMap(([n, r]) => r.filter(([k]) => P[k] !== GOC[k]).map(([k, t]) => `${n} · ${t}: ${so(GOC[k])} → ${so(P[k])}`));

let T = null, ban = false, con = [0, 0], chon = null, chieu = null, keo = null, buoc = null, toc = 'thuong', xem = doc('trong') === 1, am = doc('am') !== 0, goiT = 0, nut = new Map();
const B = $('#ban'), dl = $('#dl'), dc = $('#dc');

/* ----- am thanh tu tao ----- */
let ac; const tieng = (loai, f, t, v = .12, f2 = f) => { if (!am) return; ac ||= new (window.AudioContext || window.webkitAudioContext)(); if (ac.state === 'suspended') ac.resume(); const n = ac.currentTime, o = ac.createOscillator(), a = ac.createGain(); o.type = loai; o.frequency.setValueAtTime(f, n); o.frequency.exponentialRampToValueAtTime(f2, n + t); a.gain.setValueAtTime(v, n); a.gain.exponentialRampToValueAtTime(.001, n + t); o.connect(a).connect(ac.destination); o.start(); o.stop(n + t); };
let tbT = 0; function bao(s, ms = 1400) { $('#tb').textContent = s; $('#tb').classList.add('hien'); clearTimeout(tbT); tbT = setTimeout(() => $('#tb').classList.remove('hien'), ms); }
const nghi = ms => new Promise(r => setTimeout(r, ms * (toc === 'cham' ? 3 : 1)));

/* ----- hop thoai ----- */
function mo(html, dong = false) { dl.innerHTML = html; dl.dataset.dong = dong ? 1 : ''; if (!dl.open) dl.showModal(); dl.querySelector('button.chinh:not(:disabled)')?.focus({ preventScroll: true }); dl.scrollTop = 0; }
dl.addEventListener('cancel', e => { e.preventDefault(); if (dl.dataset.dong) dl.close(); });
const LUAT = () => `<ul class="luat">${DA.map(d => `<li>${DA_HINH[d.ma]}<span><b>${d.ten}</b>: ${d.tac}</span></li>`).join('')}</ul>`;
function menu() { T = null; thaBuoc(); $('#san').hidden = true; const s = doc('save'), n = daChinh().length;
  mo(`<div class="cot"><div><h1>Match-3 RPG</h1><p class="mo">Bản chơi thử cho dự án cuối khóa Unity</p></div>
  <p>Đổi chỗ hai viên cạnh nhau để xếp từ 3 viên cùng loại. Mỗi loại làm một việc, dùng chúng để hạ ${QUAI.length} con quái liên tiếp.</p>${LUAT()}
  <p>Khớp từ ${so(P['ban.them'])} viên thì được đi thêm lượt. Đá rơi xuống lại khớp tiếp là combo, tác dụng mạnh dần.</p>
  <div class="hang">${s ? `<button class="chinh" data-a="tiep">Chơi tiếp màn ${s.man + 1}</button><button data-a="moi">Chơi lại từ đầu</button>` : '<button class="chinh" data-a="moi">Bắt đầu</button>'}<button data-a="chinh">Chỉnh số liệu${n ? ` (${n} đã đổi)` : ''}</button></div>
  <p class="mo nho">Chưa có đề bài của thầy, nên luật và số liệu ở đây chỉ là đề xuất. <a href="../index.html#u-match3">Về trang Dự án lớp</a></p></div>`); }
function bat(luu) { T = new Tran(P, { seed: Math.floor(Math.random() * 1e9), luu }); vaoMan(); }
function vaoMan() { ghi('save', T.luu); con = [0, 0]; chon = chieu = null; ban = false; $('#san').hidden = false; if (dl.open) dl.close(); dungBan(); $('#q-hinh').innerHTML = QUAI_HINH[QUAI[T.man].ma]; $('#q-ten').textContent = QUAI[T.man].ten; hud(); pha('cho'); hoanGoi(); bao(`Màn ${T.man + 1}: ${QUAI[T.man].ten}`, 1600); }
function tamDung() { mo(`<div class="cot"><h2>Tạm dừng</h2>${LUAT()}<p class="mo">Quái đánh sau mỗi vài lượt, xem dòng chữ dưới thanh máu của nó. Dùng chiêu không mất lượt.</p><div class="hang"><button class="chinh" data-a="dong">Chơi tiếp</button><button data-a="chinh">Chỉnh số liệu</button><button data-a="menu">Về menu</button></div><p class="mo nho">Game tự lưu ở đầu mỗi màn. <a href="../index.html#u-match3">Về trang Dự án lớp</a></p></div>`, true); }
const NANG = [['kiem', 'Mài kiếm', () => `Mỗi viên Kiếm gây thêm ${so(P['cua.kiem'])} sát thương`], ['khien', 'Rèn khiên', () => `Mỗi viên Khiên thêm ${so(P['cua.khien'])} giáp`], ['hp', 'Áo giáp', () => `Thêm ${so(P['cua.hp'])} máu tối đa`]];
function cuaHang(hoi) { const g = T.gia();
  mo(`<div class="cot"><div><h2>Đã hạ ${QUAI[T.man].ten}</h2><p class="mo">Bạn nghỉ và hồi ${hoi} máu, còn ${T.nc.hp}/${T.nc.max}. Tiếp theo là ${QUAI[T.man + 1].ten}.</p></div>
  <div class="mua"><b>Bạn có ${T.nc.vang} vàng</b>${NANG.map(([m, t, s]) => `<button data-mua="${m}"${T.nc.vang < g ? ' disabled' : ''}><span>${t}${T.nc.mua[m] ? `, đã mua ${T.nc.mua[m]} lần` : ''}<small>${s()}</small></span><span class="so">${g} vàng</span></button>`).join('')}</div>
  <div class="hang cuoi"><button class="chinh" data-a="sang">Vào màn ${T.man + 2}</button></div></div>`); }
function ketThuc(thang) { ghi('save', null); const k = T.tk;
  mo(`<div class="cot"><div><h2>${thang ? 'Bạn đã hạ Rồng lửa' : `Bạn thua ở màn ${T.man + 1}`}</h2><p class="mo">${thang ? 'Xong cả năm màn. Trong dự án của bạn, có thêm quái mới chỉ là thêm dữ liệu.' : `${QUAI[T.man].ten} còn ${T.quai.hp} máu. Thử để dành mana cho chiêu Hồi phục.`}</p></div>
  <div class="tk"><div><b>${k.luot}</b>lượt đã đi</div><div><b>${k.combo}</b>combo dài nhất</div><div><b>${k.st}</b>sát thương gây ra</div><div><b>${k.mat}</b>máu đã mất</div></div>
  <div class="hang cuoi"><button data-a="menu">Về menu</button><button data-a="chinh">Chỉnh số liệu</button><button class="chinh" data-a="moi">Chơi lại</button></div></div>`); }
dl.addEventListener('click', e => { const b = e.target.closest('button'); if (!b) return;
  if (b.dataset.mua) { if (T.mua(b.dataset.mua)) { tieng('triangle', 520, .25, .12, 1040); cuaHang(0); dl.querySelector('.mo').textContent = `Máu ${T.nc.hp}/${T.nc.max}. Tiếp theo là ${QUAI[T.man + 1].ten}.`; } return; }
  ({ menu, moi: () => bat(), tiep: () => { try { bat(doc('save')); } catch (x) { ghi('save', null); menu(); bao('Bản lưu bị hỏng, hãy chơi lại từ đầu'); } }, chinh: chinhSo, dong: () => dl.close(), sang: () => { T.sangMan(); vaoMan(); } }[b.dataset.a] || (() => {}))(); });

/* ----- chinh so ----- */
function chinhSo() { dc.innerHTML = `<div class="cot"><div class="hang" style="justify-content:space-between"><h2>Chỉnh số liệu</h2><span class="hang"><button data-c="chep">Chép số đã đổi</button><button data-c="goc">Về mặc định</button><button class="chinh" data-c="dong">Xong</button></span></div><p class="mo">Đổi rồi chơi thử để xem game khó hay dễ đi. Máu quái và cỡ bàn cờ áp dụng từ màn kế tiếp.</p><div>${NHOM.map(([n, r], i) => `<details${i < 2 ? ' open' : ''}><summary>${n}</summary><div class="chinhso">${r.map(([k, t]) => `<label class="${P[k] !== GOC[k] ? 'doi' : ''}"><span>${t} <small>mặc định ${so(GOC[k])}</small></span><input type="number" min="0" step="any" data-p="${k}" value="${P[k]}"></label>`).join('')}</div></details>`).join('')}</div></div>`; if (!dc.open) dc.showModal(); }
const CHAN = { 'ban.co': [5, 9], 'ban.them': [4, 99] };
dc.addEventListener('change', e => { const k = e.target.dataset.p; if (!k) return; let v = Math.round(parseFloat(e.target.value)); if (!(v >= 0)) v = GOC[k]; const [a, b] = CHAN[k] || [/\.(hp|max)$|^q\d\.moi$/.test(k) ? 1 : 0, 9999]; v = Math.min(b, Math.max(a, v)); e.target.value = P[k] = v; v === GOC[k] ? delete chinh[k] : chinh[k] = v; e.target.parentElement.classList.toggle('doi', v !== GOC[k]); ghi('chinh', Object.keys(chinh).length ? chinh : null); });
dc.addEventListener('click', async e => { const a = e.target.dataset.c; if (a === 'dong') dc.close(); if (a === 'goc') { Object.assign(P, GOC); for (const k in chinh) delete chinh[k]; ghi('chinh', null); chinhSo(); } if (a === 'chep') { const c = daChinh(); if (!c.length) return bao('Chưa đổi số nào'); try { await navigator.clipboard.writeText('Số liệu Match-3 RPG đã đổi:\n' + c.join('\n')); e.target.textContent = 'Đã chép'; } catch (x) { e.target.textContent = 'Trình duyệt chặn việc chép'; } } });
dc.addEventListener('close', () => { if (!T) menu(); else hud(); });

/* ----- ban co ----- */
const vt = (el, h, c, t) => { el.style.setProperty('--h', h); el.style.setProperty('--c', c); if (t) el.style.setProperty('--t', t); };
function them(x, h, c) { const el = document.createElement('button'); el.type = 'button'; el.className = 'da'; el.tabIndex = -1; el.innerHTML = DA_HINH[DA[x.l].ma]; vt(el, h, c); B.append(el); nut.set(x.id, el); return el; }
function dungBan() { B.innerHTML = ''; nut.clear(); B.style.setProperty('--n', T.ban.n); T.ban.o.forEach((r, h) => r.forEach((x, c) => them(x, h, c))); xep(); }
const tai = ([h, c]) => nut.get(T.ban.o[h][c].id);
function xep() { if (!T) return; con = con.map(x => Math.min(x, T.ban.n - 1)); T.ban.o.forEach((r, h) => r.forEach((x, c) => { const el = nut.get(x.id); vt(el, h, c, '.18s'); el.className = 'da'; el.tabIndex = h === con[0] && c === con[1] ? 0 : -1; el.setAttribute('aria-label', `${DA[x.l].ten}, hàng ${h + 1}, cột ${c + 1}`); })); if (chon) { tai(chon).classList.add('chon'); tai(chon).setAttribute('aria-label', 'Đang chọn ' + tai(chon).getAttribute('aria-label')); } }
function oTu(x, y) { const r = B.getBoundingClientRect(), n = T.ban.n, c = Math.floor((x - r.left) / r.width * n), h = Math.floor((y - r.top) / r.height * n); return h >= 0 && c >= 0 && h < n && c < n ? [h, c] : null; }
function bam(o) { if (ban || !T) return; hoanGoi(); con = o;
  if (chieu) { const c = chieu; chieu = null; chay(T.dung(c, o)); return; }
  if (chon && ke(chon, o)) { const a = chon; chon = null; return void chay(T.di(a, o)); }
  chon = chon && String(chon) === String(o) ? null : o; if (chon) tieng('triangle', 440, .06, .06); xep(); }
B.addEventListener('pointerdown', e => { if (ban || !T || e.button) return; const o = oTu(e.clientX, e.clientY); keo = o && { o, x: e.clientX, y: e.clientY, r: B.clientWidth / T.ban.n * .38 }; });
addEventListener('pointermove', e => { if (!keo || ban || chieu || keo.xong) return; const dx = e.clientX - keo.x, dy = e.clientY - keo.y; if (Math.max(Math.abs(dx), Math.abs(dy)) < keo.r) return; const [h, c] = keo.o, b = Math.abs(dx) > Math.abs(dy) ? [h, c + Math.sign(dx)] : [h + Math.sign(dy), c]; keo.xong = true; if (b[0] < 0 || b[1] < 0 || b[0] >= T.ban.n || b[1] >= T.ban.n) return; hoanGoi(); chon = null; con = b; chay(T.di([h, c], b)); });
addEventListener('pointercancel', () => { keo = null; });
B.addEventListener('click', e => { const k = keo; keo = null; if (k?.xong || !T) return; if (e.detail === 0) return bam(con); const o = oTu(e.clientX, e.clientY); if (o) bam(o); });
B.addEventListener('keydown', e => { const d = { ArrowUp: [-1, 0], ArrowDown: [1, 0], ArrowLeft: [0, -1], ArrowRight: [0, 1] }[e.key]; if (!d || !T) return; e.preventDefault(); if (ban) return; const n = T.ban.n; con = [Math.min(n - 1, Math.max(0, con[0] + d[0])), Math.min(n - 1, Math.max(0, con[1] + d[1]))]; xep(); tai(con).focus(); });
function hoanGoi() { clearTimeout(goiT); if (T && !ban) goiT = setTimeout(() => { if (ban || !T || dl.open || dc.open || chieu) return hoanGoi(); B.querySelectorAll('.goi').forEach(x => x.classList.remove('goi')); const m = T.ban.nuocDi(); for (const o of m[Math.floor(Math.random() * m.length)] || []) giat(tai(o), 'goi'); hoanGoi(); }, 7000); }

/* ----- thanh mau, chieu ----- */
const thanh = (el, a, b) => { el.querySelector('i').style.transform = `scaleX(${Math.max(0, Math.min(1, a / b))})`; el.querySelector('b').textContent = `${a}/${b}`; };
function hud() { if (!T) return; const { nc: a, quai: q } = T, d = T.donToi;
  $('#man').innerHTML = `<span>${QUAI.map((_, i) => `<i class="${i <= T.man ? 'x' : ''}"></i>`).join('')}</span><span>Màn ${T.man + 1}/${QUAI.length}</span>`;
  thanh($('#quai .thanh'), q.hp, q.max); thanh($('#nc .thanh'), a.hp, a.max);
  $('#don').textContent = q.hp <= 0 ? 'Đã bị hạ' : `${q.dem <= 1 ? 'Đánh sau lượt này' : `Đánh sau ${q.dem} lượt`}: ${d.st} sát thương${d.manh ? ', đòn mạnh' : ''}`; $('#don').className = q.dem <= 1 && q.hp > 0 ? 'gan' : '';
  $('#nc .kho').innerHTML = [['khien', 'Giáp', a.giap], ['mana', 'Mana', `${a.mana}/${P['mana.max']}`], ['vang', 'Vàng', a.vang]].map(([m, t, v]) => `<span title="${t}">${DA_HINH[m]}<span>${t} ${v}</span></span>`).join('');
  const cu = document.activeElement?.dataset?.ch; $('#chieu').innerHTML = CHIEU.map(c => { const g = P[c.ma + '.mana'], du = a.mana >= g; return `<button data-ch="${c.ma}" class="${du ? 'du' : ''}" aria-pressed="${chieu === c.ma}"${du ? '' : ' disabled'}>${BIEU[c.ma]}<span>${c.ten}</span><small>${g} mana</small></button>`; }).join(''); if (cu) $(`[data-ch="${cu}"]`)?.focus();
  B.classList.toggle('chon-o', !!chieu); }
$('#chieu').addEventListener('click', e => { const m = e.target.closest('button')?.dataset.ch; if (!m || ban) return; chon = null; if (m === 'no') { chieu = chieu ? null : 'no'; if (chieu) bao('Chọn một viên để nổ 3×3 quanh nó'); xep(); return hud(); } chieu = null; chay(T.dung(m)); });

/* ----- hieu ung ----- */
const MAU = { kiem: '#ff9a8c', khien: '#a9cff8', thuoc: '#9fe6a8', mana: '#d3bbfb', vang: '#ffd769' };
function noi(cha, x, y, s, mau) { const e = document.createElement('span'); e.className = 'noi'; e.textContent = s; e.style.cssText = `left:${x}%;top:${y}%;color:${mau}`; cha.append(e); setTimeout(() => e.remove(), 1000 * (toc === 'cham' ? 2 : 1)); }
const giat = (el, l) => { el.classList.remove(l); void el.offsetWidth; el.classList.add(l); };
function hienTac(tac) { const n = T.ban.n; for (const t of tac) if (t.v) { const tb = i => t.o ? (t.o.reduce((s, o) => s + o[i], 0) / t.o.length + .5) / n * 100 : 50; noi(B, Math.min(88, Math.max(12, tb(1))), Math.max(10, tb(0)), (t.ma === 'kiem' ? '-' : '+') + t.v, MAU[t.ma]); if (t.ma === 'kiem') { noi($('#quai'), 50, 45, '-' + t.v, MAU.kiem); giat($('#q-hinh'), 'rung'); } } }

/* ----- vong lap: chay tung buoc ma luat.js dua ra ----- */
const PHA = {
  cho: ['Chờ người chơi', 'Chỉ lúc này bàn cờ mới nhận chạm. Đá đang chạy mà vẫn cho bấm thì hai lượt sẽ đè lên nhau.', 'trang-thai'],
  doi: ['Đổi chỗ', 'Đổi hai viên trong mảng trước, rồi mới cho hình chạy theo. Không tạo được bộ ba thì đổi lại.', 'doi-cho'],
  tim: ['Tìm khớp', 'Xét từng hàng rồi từng cột, đánh dấu mọi ô thuộc một dãy từ 3 viên cùng loại.', 'tim-khop'],
  xoa: ['Xóa', 'Xóa các ô đã đánh dấu và tính tác dụng: kiếm trừ máu quái, khiên cộng giáp.', 'xoa-roi'],
  roi: ['Rơi và điền', 'Mỗi cột dồn đá xuống ô trống, phía trên sinh đá mới. Xong thì quay lại Tìm khớp.', 'dien-moi'],
  quai: ['Lượt quái', 'Trừ bộ đếm của quái. Về 0 thì quái đánh, giáp đỡ trước, phần còn lại mới trừ máu.', 'quai-dem-luot'],
};
let phaNay = 'cho';
function pha(p) { phaNay = p; B.classList.toggle('khoa', p !== 'cho'); const el = $('#trong'); el.hidden = !xem; $('#b-trong').setAttribute('aria-pressed', xem); if (!xem) return;
  el.innerHTML = `<ol>${Object.entries(PHA).map(([k, [t]]) => `<li${k === p ? ' aria-current="step"' : ''}>${t}</li>`).join('')}</ol><p>${PHA[p][1]} <a href="../index.html#u-match3-${PHA[p][2]}">Việc này trong lộ trình</a></p><div class="toc" role="group" aria-label="Tốc độ">${[['thuong', 'Thường'], ['cham', 'Chậm'], ['buoc', 'Từng bước']].map(([k, t]) => `<button data-toc="${k}" aria-pressed="${toc === k}">${t}</button>`).join('')}${toc === 'buoc' ? `<button class="chinh" data-buoc${buoc ? '' : ' disabled'}>Bước tiếp</button>` : ''}</div>`; }
const choBuoc = () => toc === 'buoc' && xem ? new Promise(r => { buoc = r; pha(phaNay); $('[data-buoc]')?.focus({ preventScroll: true }); }).then(() => { buoc = null; }) : null;
const thaBuoc = () => buoc?.();
$('#trong').addEventListener('click', e => { const b = e.target.closest('button'); if (!b) return; if (b.dataset.toc) { toc = b.dataset.toc; if (toc !== 'buoc') thaBuoc(); pha(phaNay); $(`[data-toc="${toc}"]`).focus({ preventScroll: true }); } if ('buoc' in b.dataset) thaBuoc(); });
async function chay(gen) { const t = T; ban = true; clearTimeout(goiT); xep(); hud(); let het = '';
  for (const e of gen) { await VE[e.p](e); if (T !== t) return; if (e.p === 'thang' || e.p === 'thua') het = e.p; }
  ban = false; if (het) return ketMan(het); const o = B.contains(document.activeElement) || document.activeElement === document.body; xep(); hud(); pha('cho'); if (o && B.matches(':focus-within')) tai(con).focus({ preventScroll: true }); hoanGoi(); }
function ketMan(het) { hud(); if (het === 'thua') { tieng('sawtooth', 220, .8, .12, 60); return ketThuc(false); } [523, 659, 784].forEach((f, i) => setTimeout(() => tieng('triangle', f, .3, .14), i * 120)); T.manCuoi ? ketThuc(true) : cuaHang(T.nghi()); }
const VE = {
  async doi({ a, b }) { pha('doi'); tieng('triangle', 330, .1, .08, 440); vt(tai(a), ...a); vt(tai(b), ...b); await nghi(190); await choBuoc(); },
  async tra({ a, b }) { vt(tai(a), ...a); vt(tai(b), ...b); tieng('square', 180, .1, .05, 120); bao('Không tạo được bộ ba nên đổi lại', 1100); await nghi(190); },
  async tim({ nhom, combo }) { pha('tim'); for (const g of nhom) for (const o of g.o) tai(o).classList.add('khop'); if (combo > 1) noi(B, 50, 40, `Combo ×${combo}`, '#fff'); await nghi(200); await choBuoc(); },
  async xoa({ o, tac, combo, them: t }) { pha('xoa'); const el = B.querySelectorAll('.khop'); o.length && el.forEach(x => x.classList.add('vo')); tieng('triangle', 440 * 2 ** (Math.min(combo, 10) / 6), .22, .14, 660 * 2 ** (Math.min(combo, 10) / 6)); hienTac(tac); if (t) bao('Thêm một lượt', 900); hud(); await nghi(190); await choBuoc(); },
  async roi({ da }) { pha('roi'); const moi = da.filter(d => d.moi).map(d => [them(d.x, d.tu, d.c), d]); const song = new Set(T.ban.o.flat().map(x => x.id)); for (const [id, el] of nut) if (!song.has(id)) { el.remove(); nut.delete(id); } void B.offsetWidth; let xa = 0; for (const d of da) { const k = d.den - d.tu; xa = Math.max(xa, k); vt(nut.get(d.x.id), d.den, d.c, `${(110 + 45 * k) * (toc === 'cham' ? 3 : 1)}ms`); } await nghi(130 + 45 * xa); await choBuoc(); },
  async chieu({ ma, tac, o }) { hud(); if (ma === 'no') { for (const x of o) tai(x).classList.add('khop'); tieng('sawtooth', 160, .35, .14, 50); await nghi(260); return; } if (ma === 'chem') { tieng('sawtooth', 700, .2, .1, 120); hienTac(tac.map(t => ({ ...t, o: null }))); } else { tieng('triangle', 520, .35, .13, 1040); noi($('#nc'), 50, 20, '+' + tac[0].v, MAU.thuoc); } await nghi(320); },
  async quai(e) { pha('quai'); if (e.danh) { giat($('#q-hinh'), 'lao'); tieng('square', 150, .22, .12, 60); await nghi(140); giat($('#nc'), 'rung'); noi($('#nc'), 50, 10, e.mat ? '-' + e.mat : 'Đỡ hết', e.mat ? MAU.kiem : MAU.khien); if (e.chan && e.mat) noi($('#nc'), 80, 10, `Giáp -${e.chan}`, MAU.khien); } hud(); await nghi(e.danh ? 420 : 120); await choBuoc(); },
  async xao() { bao('Hết nước đi, xáo lại bàn cờ', 1600); B.classList.add('xao'); await nghi(260); xep(); B.classList.remove('xao'); await nghi(260); },
  async thang() { tieng('sawtooth', 200, .5, .1, 50); await nghi(450); }, async thua() { await nghi(450); },
};

/* ----- nut tren cung ----- */
const veAm = () => { $('#b-am').innerHTML = am ? BIEU.tieng : BIEU.tat; $('#b-am').setAttribute('aria-label', am ? 'Tắt tiếng' : 'Bật tiếng'); $('#b-am').title = am ? 'Tắt tiếng' : 'Bật tiếng'; };
$('#b-am').onclick = () => { am = !am; ghi('am', am ? 1 : 0); veAm(); }; $('#b-dung').innerHTML = BIEU.dung; $('#b-dung').onclick = tamDung; $('#b-trong').innerHTML = BIEU.mo;
$('#b-trong').onclick = () => { xem = !xem; ghi('trong', xem ? 1 : 0); document.body.classList.toggle('co-trong', xem); if (!xem) { toc = 'thuong'; thaBuoc(); } pha(phaNay); };
addEventListener('keydown', e => { if (e.key === 'Escape' && T && !dl.open && !dc.open) { e.preventDefault(); tamDung(); } });
document.body.classList.toggle('co-trong', xem); $('#nc .h').innerHTML = HIEP_SI; veAm(); menu();
