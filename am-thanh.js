/* Bo am thanh tam trong tab Asset cua #u-game: nghe thu tung tieng va tai goi cho Unity. Du lieu va file do tools/build_am_thanh.py sinh ra:
   data/am-thanh.json, unity/am-thanh/*.mp3, unity/ZombieTown-AmThanhTam.unitypackage. */
(root => {
'use strict';
let C, D = null, loi = false, mo = false, dang = null, truoc = {}; // C: ham dung chung cua app.js; mo: danh sach tung tieng dang mo; dang: ten tieng dang keu; truoc: bien the vua keu cua tung tieng
const may = typeof Audio === 'undefined' ? null : new Audio();
const DAI = 3; // giay: tieng dai hon thi bam lan nua la dung, tieng ngan thi keu lai

async function tai() {
  try { const r = await fetch('data/am-thanh.json', { cache: 'no-cache' }); if (!r.ok) throw 0; D = await r.json(); } catch { loi = true; }
  if (C.dangMo()) C.ve();
}
const nut = (f, ten, x) => `<button type="button" class="at-nut" data-at="${f}" data-n="${x.n || 1}" data-dai="${x.lap || x.giay > DAI ? 1 : ''}" aria-pressed="${dang === f}"><i aria-hidden="true"></i><span><b>${C.esc(ten)}</b>${x.phu}</span></button>`;
function html() {
  if (!D && !loi) tai();
  const { esc } = C;
  const nghe = D ? `<div class="at-ds at-canh">${D.canh.map(c => nut(c.f, c.ten, { giay: 99, phu: `<small>${esc(c.mo)}</small>` })).join('')}</div>
  <details class="xtra at-tung"${mo ? ' open' : ''}><summary>Nghe từng tiếng (${D.nhom.reduce((a, g) => a + g.tieng.length, 0)})</summary><div>${D.nhom.map(g => `<h3>${esc(g.ten)}</h3><div class="at-ds">${g.tieng.map(t => nut(t.f, t.nhan, { ...t, phu: `<code>${esc(t.f)}</code>${t.khi || t.n > 1 ? `<small>${esc([t.n > 1 && `${t.n} bản khác nhau`, t.khi].filter(Boolean).join(', '))}</small>` : ''}` })).join('')}</div>`).join('')}</div></details>`
    : `<p class="muted">${loi ? 'Không tải được danh sách nghe thử. Bạn vẫn tải được gói bên dưới.' : 'Đang tải danh sách nghe thử...'}</p>`;
  return `<div class="md" id="am-thanh-tam" style="margin-bottom:28px"><h2 style="margin-top:0">Bộ âm thanh tạm cho Town 1</h2>
  <p>Tiếng súng, zombie, wall, trap, lúc đi loot, giao diện, cùng nhạc nền ngày và đêm. Dùng để làm game trước khi có âm thanh thật.</p>
  ${nghe}
  <p><a class="btn" href="unity/ZombieTown-AmThanhTam.unitypackage" download>Tải bộ âm thanh</a></p>
  <ol><li>Mở project ZombieTown, nhấp đúp vào file vừa tải rồi bấm <b>Import</b>. Âm thanh nằm ở <code>Assets/_Game/Audio/AmThanhTam</code>.</li>
  <li><b>Có nhạc nền, chưa cần code:</b> kéo <code>music_day</code> từ cửa sổ Project thả vào Hierarchy. Unity tạo một vật có Audio Source. Tick <b>Loop</b>, để <b>Volume</b> khoảng 0,5 rồi bấm Play.</li>
  <li><b>Tiếng súng, zombie, wall</b> phải gọi bằng code đúng lúc chuyện đó xảy ra. Phần này học ở <a href="#unity-16">buổi 16 về Audio</a>.</li></ol>
  <ul><li>File có đuôi <code>_1</code>, <code>_2</code> là các bản khác nhau của cùng một tiếng. Mỗi lần phát chọn ngẫu nhiên một bản để nghe không bị lặp.</li>
  <li>Độ to đã cân sẵn giữa các tiếng: súng to, bước chân nhỏ. Cứ để Volume là 1, chỉ giảm nhạc.</li>
  <li><code>music_day</code>, <code>music_night</code>, <code>container_search</code> và <code>zombie_sleep</code> lặp liền mạch, dùng với Loop.</li>
  <li><code>pistol_reload</code> và <code>shotgun_reload</code> dài đúng thời gian nạp đạn trong GDD.</li>
  <li>Tiếng nào nghe chưa ổn thì nhắn Claude tên tiếng đó. Nhập gói mới là âm thanh trong game tự đổi theo.</li></ul></div>`;
}
const danhDau = () => document.querySelectorAll('[data-at]').forEach(b => b.setAttribute('aria-pressed', b.dataset.at === dang));
function dung() { may.pause(); dang = null; danhDau(); }
function phat(b) {
  const f = b.dataset.at, n = +b.dataset.n;
  if (dang === f && b.dataset.dai) return dung();
  let i = 1 + Math.floor(Math.random() * n); if (n > 1 && i === truoc[f]) i = i % n + 1; truoc[f] = i;
  may.src = `unity/am-thanh/${n > 1 ? `${f}_${i}` : f}.mp3`; dang = f; danhDau();
  may.play().catch(e => { if (e.name === 'AbortError') return; dung(); C.toast('Không phát được âm thanh này'); });
}
function batDau(c) {
  C = c;
  document.addEventListener('click', ev => { const b = ev.target.closest?.('[data-at]'); if (b) phat(b); else if (dang && ev.target.closest?.('[data-gtab]')) dung(); });
  document.addEventListener('toggle', ev => { if (ev.target.matches?.('.at-tung')) mo = ev.target.open; }, true);
  may.addEventListener('ended', dung);
  root.addEventListener('hashchange', () => { if (dang && !C.dangMo()) dung(); });
}
root.AmThanh = { batDau, html };
})(globalThis);
