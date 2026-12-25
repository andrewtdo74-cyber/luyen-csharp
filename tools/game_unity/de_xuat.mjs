// May choi thu cac phuong an Spitter, Boss, survivor (choi-thu/de-xuat.js), ghi choi-thu/ket-qua.json cho trang choi-thu/de-xuat.html.
// Chay: node tools/game_unity/de_xuat.mjs [so dem moi o, mac dinh 200] [so run moi o, mac dinh 120] [--chi=run,b: chi in vai nhom, khong ghi file]
import { Worker, isMainThread, parentPort, workerData } from 'node:worker_threads';
import { availableParallelism } from 'node:os';
import { writeFileSync } from 'node:fs';
import { macDinh, DEM, DIA_DIEM, QUEST } from '../../choi-thu/du-lieu.js';
import { GameDX } from '../../choi-thu/de-xuat.js';
import { May, NGUOI } from '../../choi-thu/may.js';

const dt = 1 / 60, tb = (a, f) => a.reduce((x, g) => x + f(g), 0) / a.length;
// gdd: dieu kien test trong GDD (pistol, 1 wall go, khong trap). cb: base co chuan bi.
const DK = { gdd: { vk: ['knife', 'pistol'], a9: 900 }, cb: { vk: ['knife', 'pistol', 'shotgun'], a9: 300, shell: 40, walls: 2, traps: ['spike', 'spike', 'spike'] } };
function choiDem(g, kieu, tk) { const m = new May(g, kieu, tk); while (g.ph === 'night' && g.t < 600) { g.buoc(dt, m.buoc(dt)); g.ev.length = 0; } if (g.t >= 600) throw new Error('Dem khong ket thuc ' + JSON.stringify(g.dx)); return g; }
const motDem = (o, i) => { const g = new GameDX(macDinh(), DEM, { seed: i + 1, che: 'dem', dem: o.n, ...DK[o.dk], dx: o.dx, sv: o.sv }); g.batDem(); return choiDem(g, o.kieu); };

// Ca run Town 1: moi ngay 1 chuyen lay dan, 1 chuyen lay do an neu dang nuoi nguoi va kho sap het, 1 chuyen lay go; AP con lai sua base. Khong tinh nguy hiem khi loot.
function motRun(o, i) {
  const P = macDinh(), g = new GameDX(P, DEM, { seed: i + 1, dx: o.dx }), s = { song: 0, gap: 0, chet: 0, di: 0, doi: 0, dem: 0, coSung: 0, coSV: 0, hai: 0, dan: 0, svDan: 0, giay: 0 };
  const gan = xs => xs.map(id => g.map.find(m => m.id === id)).sort((a, b) => g.loc[b.id] / DIA_DIEM[b.id].hop / b.slot - g.loc[a.id] / DIA_DIEM[a.id].hop / a.slot)[0];
  for (;;) {
    const chuyen = [['sung', 'canhsat', 'xang']]; if (g.sv.length && g.stock.food < g.sv.length * 2) chuyen.push(['sieuthi', 'xang']); chuyen.push(['dungcu', 'nhatho']);
    for (const xs of chuyen) { const m = gan(xs); if (!g.vao(m)) continue;
      for (const h of g.room.hop.filter(h => !h.quest)) { if (g.r() > .85) continue; let het = 1; for (const [k, n] of h.do) if (g.bo(k, n)) het = 0; if (het && !h.hiem) g.loc[m.id]--; }
      if (g.room.hop.some(h => h.nguoi)) { g.bo('nguoi', 1); s.gap++; } g.zs = []; g.ra(false); g.cat(); g.p.x = 0; }
    for (const x of g.sv) { if (!x.w) g.giao(x, 'shotgun'); if (x.hp < x.max / 2 && g.stock.bandage > 2) g.chua(x, 'bandage'); }
    for (const v of ['fixg', 'fixk']) while (g.xay(v, 1)); if (!g.walls[1]) g.xay('wall', 1); g.xay('wall', 0); for (const k of [0, 1, 2]) g.xay('spike', k) || g.xay('bear', k); while (g.xay('nghi', 0));
    while (g.p.hp < 75 && g.thuoc()) { g.p.hp = Math.min(100, g.p.hp + g.p.healN); g.p.heal = 0; }
    s.dem++; s.coSV += g.sv.length > 0; const cs = g.sv.filter(x => x.w).length; s.coSung += cs > 0; s.hai += cs > 1; s.dan += g.cur.loot9;
    g.hoangHon(); if (o.no && g.day === 10) { g.quest.b = QUEST.length; g.noMay(); } g.batDem(); choiDem(g, o.kieu, true); s.chet += g.cur.svChet || 0; s.svDan += g.cur.svDan || 0;
    if (g.ph === 'over') return s; if (g.day >= 10) { s.song = 1; s.giay = g.t; return s; } // o.no: dem 10 no may (coi nhu du do quest), khong thi giet het
    const truoc = g.sv.length; g.tiep(); s.di += truoc - g.sv.length; s.doi += g.cur.doi || 0; g.ev.length = 0;
  }
}
const lam = (o, a, b) => Array.from({ length: b - a }, (_, k) => { if (o.run) return motRun(o, a + k); const g = motDem(o, a + k), c = g.cur; return { song: +(g.ph !== 'over'), mau: c.mau, wall: c.wall, dan: c.dan9 + c.shell * 3 + (c.svDan || 0), giay: g.t, svChet: c.svChet || 0, ganh: (c.sv || 0) / (c.sung + c.can + c.bay + (c.sv || 0) || 1) }; });

if (!isMainThread) parentPort.on('message', ({ id, o, a, b }) => parentPort.postMessage({ id, a, kq: lam(o, a, b) }));
else {
  const N = +process.argv[2] || 200, R = +process.argv[3] || 120, o = [], K = Object.keys(NGUOI), chi = process.argv.find(x => x.startsWith('--chi='))?.slice(6);
  for (const kieu of K) { for (const dk of ['gdd', 'cb']) { for (const s of ['', 'a', 'b', 'c']) for (const n of [7, 8, 9, 10]) o.push({ nhom: 's', pa: s, n, dk, kieu, dx: s ? { s } : {} }); for (const b of ['', 'a', 'b', 'c']) o.push({ nhom: 'b', pa: b, n: 10, dk, kieu, dx: b ? { b } : {} }); }
    for (const v of ['', 'a', 'b', 'c']) { o.push({ nhom: 'v', pa: v, n: 10, dk: 'gdd', kieu, dx: v ? { v } : {}, sv: v ? ['pistol'] : [] }); o.push({ nhom: 'run', run: 1, pa: v, kieu, dx: v ? { v } : {} }); }
    for (const pa of ['ca-', 'cab']) o.push({ nhom: 'run', run: 1, pa, kieu, dx: { s: pa[0], b: pa[1], ...(pa[2] === '-' ? {} : { v: pa[2] }) } }); // ca bo Andrew chon, khong va co survivor
    o.push({ nhom: 'no', run: 1, no: 1, pa: 'cab', kieu, dx: { s: 'c', b: 'a', v: 'b' } }); // cung bo do, dem 10 no may keo rao
    for (const [s, b] of [['a', 'a'], ['a', 'b'], ['a', 'c'], ['b', 'a'], ['b', 'b'], ['b', 'c'], ['c', 'a'], ['c', 'b'], ['c', 'c']]) o.push({ nhom: 'sb', pa: s + b, n: 10, dk: 'cb', kieu, dx: { s, b } }); }
  if (chi) o.splice(0, o.length, ...o.filter(x => chi.split(',').includes(x.nhom)));
  const viec = [], kq = o.map(() => []); o.forEach((x, id) => { const n = x.run ? R : N, k = x.run ? 10 : 50; for (let a = 0; a < n; a += k) viec.push({ id, o: x, a, b: Math.min(n, a + k) }); }); viec.sort((a, b) => !!b.o.run - !!a.o.run);
  const ws = Array.from({ length: Math.min(8, availableParallelism()) }, () => new Worker(new URL(import.meta.url)));
  await Promise.all(ws.map(w => new Promise((ok, loi) => { const tiep = () => { const v = viec.shift(); v ? w.postMessage(v) : (w.terminate(), ok()); }; w.on('message', m => { kq[m.id].push(...m.kq); tiep(); }).on('error', loi); tiep(); })));
  const tron = (v, k = 0) => +v.toFixed(k), ra = o.map((x, i) => { const { dx, sv, run, no, ...d } = x, a = kq[i];
    return run ? { ...d, song: tron(tb(a, g => g.song) * 100), gap: tron(tb(a, g => g.gap), 1), chet: tron(tb(a, g => g.chet), 1), di: tron(tb(a, g => g.di), 1), doi: tron(tb(a, g => g.doi), 1), demSV: tron(a.reduce((q, g) => q + g.coSV, 0) / a.reduce((q, g) => q + g.dem, 0) * 100), demSung: tron(a.reduce((q, g) => q + g.coSung, 0) / a.reduce((q, g) => q + g.dem, 0) * 100), demHai: tron(a.reduce((q, g) => q + g.hai, 0) / a.reduce((q, g) => q + g.dem, 0) * 100), dem: tron(tb(a, g => g.dem), 1), danNgay: tron(a.reduce((q, g) => q + g.dan, 0) / a.reduce((q, g) => q + g.dem, 0)) }
      : { ...d, song: tron(tb(a, g => g.song) * 100), mau: tron(tb(a, g => g.mau)), wall: tron(tb(a, g => g.wall)), dan: tron(tb(a, g => g.dan)), giay: tron(tb(a, g => g.giay)), ...(x.nhom === 'v' ? { svChet: tron(tb(a, g => g.svChet) * 100), ganh: tron(tb(a, g => g.ganh) * 100) } : {}) }; });
  if (!chi && !process.argv.includes('--thu')) writeFileSync(new URL('../../choi-thu/ket-qua.json', import.meta.url), JSON.stringify({ soDem: N, soRun: R, o: ra }).replace(/\{"nhom/g, '\n{"nhom') + '\n');
  for (const r of ra) console.log(Object.entries(r).map(([k, v]) => k + '=' + v).join(' '));
}
