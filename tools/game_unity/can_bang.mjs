// May tu choi ban choi thu de so voi bang muc tieu trong GDD: node tools/game_unity/can_bang.mjs [so lan]
import { macDinh, DEM, MUC_TIEU, DIA_DIEM } from '../../choi-thu/du-lieu.js';
import { Game, X, xepMap } from '../../choi-thu/mo-phong.js';
const N = +process.argv[2] || 20, dt = 1 / 60;
// Dung yen sau wall, chi dung pistol, giu duoc f phan toc do ban toi da. voHan: wall khong sap, de do tong luong HP mat nhu GDD.
export function dem(n, f, seed, { voHan = 1, P = macDinh(), opt = {} } = {}) {
  const g = new Game(P, DEM, { seed, che: 'dem', dem: n, vk: ['knife', 'pistol'], a9: 900, ...opt }); if (voHan) g.walls[1].hp = g.walls[1].max = 1e6;
  g.batDem(); return danhDem(g, f);
}
// het = true: het dan pistol thi doi sang shotgun roi dao, dung sat wall de chem
function danhDem(g, f, het) {
  const P = g.P; g.p.x = 2; let nghi = 0;
  while (g.ph === 'night' && g.t < 400) {
    const co = g.zs.filter(z => z.x < X.wall[1] + P['night.sight']), sat = co.sort((a, b) => Math.abs(a.x - g.p.x) - Math.abs(b.x - g.p.x))[0]; nghi -= dt;
    if (het) { const p = g.p, sung = p.mag.pistol + g.stock.a9 > 0 ? 'pistol' : g.vk.includes('shotgun') && p.mag.shotgun + g.stock.shell > 0 ? 'shotgun' : g.vk.includes('axe') ? 'axe' : 'knife'; g.doiVk(sung); if (sung === 'knife' || sung === 'axe') p.x = g.walls[1] ? 6.4 : g.walls[0] ? 4.4 : p.x; if (p.hp < 50 && !(p.heal > 0)) g.thuoc(); }
    const ban = sat && nghi <= 0 && g.p.cd <= 0 && g.p.rl <= 0; if (ban) nghi = 1 / P[g.p.w + '.rate'] / f;
    g.buoc(dt, { dx: 0, dy: 0, face: sat ? Math.sign(sat.x - g.p.x) || 1 : 1, nhan: ban, ban }); g.ev.length = 0;
  }
  return g;
}
const tb = a => a.reduce((x, y) => x + y, 0) / a.length;
if (process.argv[1].endsWith('can_bang.mjs')) {
  console.log('Dem | HP | wall mat TB (GDD) | wall mat kha (GDD) | wall that 200HP, TB: song sot, mau mat | giay');
  for (let n = 1; n <= 10; n++) {
    const run = (f, v) => Array.from({ length: N }, (_, i) => dem(n, f, i + 1, { voHan: v })), a = run(.6, 1), b = run(.75, 1), c = run(.6, 0), m = MUC_TIEU[n - 1];
    console.log([n, m[0], `${Math.round(tb(a.map(g => g.cur.wall)))} (${m[2]})`, `${Math.round(tb(b.map(g => g.cur.wall)))} (${m[3]})`, `${Math.round(tb(c.map(g => +(g.ph !== 'over'))) * 100)}%, ${Math.round(tb(c.map(g => g.cur.mau)))}`, Math.round(tb(a.map(g => g.cur.giay)))].join(' | '));
  }
  const tl = f => Array.from({ length: 5 }, (_, i) => 2 * i + 2).map(n => Math.round(tb(Array.from({ length: N }, (_, i) => dem(n, f, i + 1).cur.wall)))).join(', ');
  console.log('\nPistol giu chuot (100% toc do ban), wall mat dem 2,4,6,8,10:', tl(1));
  // Ca run: moi ngay 1 chuyen lay dan, 1 chuyen lay go, luc duoc 'phan' so container, AP con lai sua wall. Khong tinh nguy hiem khi loot.
  for (const [phan, f] of [[.4, .6], [.7, .6], [.7, .75], [1, .6], [1, .75]]) { let song = 0, dan = 0, ngay = 0, chet = {};
    for (let i = 0; i < N; i++) { const P = macDinh(), g = new Game(P, DEM, { seed: i + 1 }), kho = xs => xs.map(id => g.map.find(m => m.id === id)).sort((a, b) => g.loc[b.id] / DIA_DIEM[b.id].hop / b.slot - g.loc[a.id] / DIA_DIEM[a.id].hop / a.slot);
      while (g.day <= 10) { for (const m of [kho(['sung', 'canhsat', 'xang'])[0], kho(['dungcu', 'nhatho'])[0]]) { if (!g.vao(m)) continue; for (const h of g.room.hop.filter(h => !h.quest)) { if (g.r() > phan) continue; let het = 1; for (const [k, n] of h.do) if (g.bo(k, n)) het = 0; if (het && !h.hiem) g.loc[m.id]--; } g.zs = []; g.ra(false); g.cat(); g.p.x = 0; }
        for (const v of ['fixg', 'fixk']) while (g.xay(v, 1)); if (!g.walls[1]) g.xay('wall', 1); g.xay('wall', 0); for (const k of [0, 1, 2]) g.xay('spike', k) || g.xay('bear', k); while (g.xay('nghi', 0)); while (g.p.hp < 75 && g.thuoc()) { g.p.hp = Math.min(100, g.p.hp + g.p.healN); g.p.heal = 0; }
        dan += g.cur.loot9; ngay++; g.hoangHon(); g.batDem(); const s = danhDem(g, f, true); if (s.ph === 'over') { chet[g.day] = (chet[g.day] || 0) + 1; break; } if (s.ph === 'win') { song++; break; } g.tiep(); g.ev.length = 0; } }
    console.log(`Ca run, luc ${phan * 100}% container, toc do ban ${f * 100}%: qua 10 dem ${Math.round(song / N * 100)}%, dan loot moi ngay ${Math.round(dan / ngay)}, chet o dem`, JSON.stringify(chet)); }
  console.log('\nLoot trung binh khi luc het moi container thuong, lan dau (dan quy ra 9mm):');
  for (const [id, d] of Object.entries(DIA_DIEM)) { const s = {}; for (let i = 0; i < 400; i++) { const g = new Game(macDinh(), DEM, { seed: i + 1 }); g.vao(g.map.find(m => m.id === id)); for (const h of g.room.hop) if (!h.hiem) for (const [k, n] of h.do) s[k] = (s[k] || 0) + n / 400; }
    console.log(d.ten.padEnd(16), 'dan', Math.round((s.a9 || 0) + (s.shell || 0) * 3), JSON.stringify(Object.fromEntries(Object.entries(s).map(([k, v]) => [k, +v.toFixed(1)])))); }
  const ok = Array.from({ length: 2000 }, (_, i) => xepMap(i)).every(m => m.find(x => x.id === 'canhsat').slot >= 3 && m.some(x => ['dungcu', 'nhatho'].includes(x.id) && x.slot <= 2)); console.log('\n2000 map dung rang buoc:', ok);
}
