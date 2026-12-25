// Mo phong game, khong dung toi trinh duyet: trang choi va tools/game_unity/can_bang.mjs dung chung file nay.
import { DIA_DIEM, QUEST, ITEM, VK, docDot } from './du-lieu.js';
export const X = { wall: [5, 7], trap: [9, 11.5, 14], left: -6, xe: -4.4, baseR: 7.6, slotL: [-16, -29, -42, -55], slotR: [24, 37, 50] };
export const rng = s => () => { s = s + 0x6D2B79F5 | 0; let t = Math.imul(s ^ s >>> 15, 1 | s); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };
const xao = (a, r) => { a = [...a]; for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(r() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
const kep = (v, a, b) => Math.max(a, Math.min(b, v));
export function xepMap(seed) { // rang buoc GDD: Police o slot 3-4; Hardware hoac Church o slot 1-2
  const r = rng(seed), slots = [...X.slotL.map((x, i) => ({ x, slot: i + 1 })), ...X.slotR.map((x, i) => ({ x, slot: i + 1 }))];
  for (;;) {
    const ids = xao(Object.keys(DIA_DIEM), r), m = slots.map((s, i) => ({ ...s, id: ids[i] })), at = id => m.find(x => x.id === id).slot;
    if (at('canhsat') >= 3 && Math.min(at('dungcu'), at('nhatho')) <= 2) return m;
  }
}
export const to = z => z.t === 'T' || z.t === 'B'; // con to: cao gap doi, mien day lui
const logMoi = () => ({ ban: 0, trung: 0, dan9: 0, shell: 0, wall: 0, mau: 0, sung: 0, can: 0, bay: 0, ha: 0, giay: 0, loot9: 0, nguoc: 0 });

export class Game {
  // opt: { seed, che: 'run' | 'dem', dem, vk, a9, shell, r556, walls, traps, no (dem thu la dem no may), save }
  constructor(P, DEM, opt = {}) {
    Object.assign(this, { P, DEM, seed: opt.seed ?? 1, che: opt.che || 'run', day: opt.dem || 1, ev: [], zs: [], bul: [], nid: 1, t: 0, bag: [], plus: 0, room: null, log: [], no: 0, keo: 0 });
    this.r = rng((this.seed * 7919 + (opt.save?.day || 0) * 101) | 0);
    this.map = xepMap(this.seed);
    this.loc = Object.fromEntries(Object.entries(DIA_DIEM).map(([k, d]) => [k, d.hop]));
    this.stock = { a9: P['start.a9'], shell: 0, r556: 0, wood: P['start.wood'], nail: P['start.nail'], metal: 0, food: 0, bandage: P['start.bandage'], medkit: 0 };
    this.vk = opt.vk || ['knife', 'pistol'];
    this.walls = [null, { hp: P['wall.hp'], max: P['wall.hp'] }]; this.traps = [null, null, null]; this.quest = { b: 0, n: 0 };
    this.p = { x: 0, f: 0, face: 1, hp: P['player.hp'], w: 'pistol', mag: {}, cd: 0, rl: 0, heal: 0, hurt: 0, swing: 0, move: 0, step: 0 };
    if (opt.save) { const s = opt.save; Object.assign(this, { day: s.day, loc: s.loc, stock: s.stock, vk: s.vk, walls: s.walls, traps: s.traps, quest: s.quest, plus: s.plus, log: s.log, cuoiThu: s.cuoiThu || 0 }); Object.assign(this.p, { hp: s.hp, mag: s.mag }); }
    else for (const w of this.vk) if (VK[w][1]) this.p.mag[w] = this.nap(w);
    this.cur = logMoi();
    if (this.che === 'dem') {
      for (const k of ['a9', 'shell', 'r556']) this.stock[k] = opt[k] || 0;
      this.p.mag = {}; for (const w of this.vk) if (VK[w][1]) this.p.mag[w] = this.nap(w);
      this.walls = opt.walls === 2 ? [{ hp: P['wall.hp'], max: P['wall.hp'] }, { hp: P['wall.hp'], max: P['wall.hp'] }] : opt.walls === 0 ? [null, null] : this.walls;
      this.traps = (opt.traps || []).concat([null, null, null]).slice(0, 3).map(t => this.trap(t)); this.no = opt.no ? 1 : 0; this.hoangHon();
    } else this.sang(!!opt.save);
  }
  nap(w) { const k = VK[w][1], n = Math.min(this.P[w + '.mag'], this.stock[k]); this.stock[k] -= n; return n; }
  trap(t) { return t ? { t, n: t === 'spike' ? this.P['spike.uses'] : 1, id: this.nid++ } : null; }
  e(k, d = {}) { this.ev.push({ k, ...d }); }
  save() { return JSON.parse(JSON.stringify({ seed: this.seed, day: this.day, loc: this.loc, stock: this.stock, vk: this.vk, walls: this.walls, traps: this.traps, quest: this.quest, plus: this.plus, log: this.log, hp: this.p.hp, mag: this.p.mag, cuoiThu: this.cuoiThu || 0 })); }
  z(t, x, o = {}) { const hp = this.P[t + '.hp']; const z = { id: this.nid++, t, x, f: 0, hp, max: hp, atk: 0, j: this.r() * .7, slow: 0, hold: 0, hurt: 0, face: -1, seen: 0, ph: this.r() * 6, ...o }; this.zs.push(z); return z; }

  /* ----- ban ngay ----- */
  sang(tai) { // tai: mo lai ban luu, viec dau ngay da lam luc luu
    this.ph = 'day'; this.no = this.keo = 0; this.ap = this.P['day.ap']; this.zs = []; this.bul = []; this.cur = logMoi(); this.p.x = 0; this.p.f = 0; this.p.rl = this.p.heal = 0;
    if (this.day > 1 && !tai) for (const k in this.loc) this.loc[k] = Math.min(DIA_DIEM[k].hop, this.loc[k] + this.P['loot.regen']);
    for (let i = 0; i < 4; i++) { const tr = i < 2; this.z('W', tr ? -14 - this.r() * 42 : 18 + this.r() * 34, { lang: 1 }); }
    this.e('sang');
  }
  cua() { return this.ph === 'day' ? this.map.find(m => Math.abs(m.x - this.p.x) < 1.6) : null; }
  apVao(m) { return this.P['slot.' + m.slot]; }
  vao(m) {
    const ap = this.apVao(m); if (this.ph !== 'day' || this.ap < ap) return false;
    this.ap -= ap; const d = DIA_DIEM[m.id], r = this.r, q = QUEST[this.quest.b], hop = [];
    this.street = { zs: this.zs, x: this.p.x };
    const cho = []; for (let f = 0; f < d.tang; f++) for (let x = 4; x <= d.rong - 4; x += 1.35) cho.push([x + r() * .3, f]);
    const pos = xao(cho, r), n = Math.min(this.loc[m.id], pos.length - 4);
    for (let i = 0; i < n; i++) hop.push({ x: pos[i][0], f: pos[i][1], loai: Math.floor(r() * 3), can: 1 + r() * 2, t: 0, do: this.gieo(d) });
    const xa = pos.slice(n).sort((a, b) => b[1] * 50 + b[0] - a[1] * 50 - a[0]);
    const [a, b, bn] = d.hiem, coroi = a === 'backpack' ? this.plus : this.vk.includes(a);
    hop.push({ x: xa[0][0], f: xa[0][1], loai: 3, can: 4, t: 0, hiem: 1, do: a && !coroi ? [[a, 1]] : [[b, this.sl(b, bn)]] });
    if (q && q[1] === m.id) for (let i = 0; i < q[2] - this.quest.n - this.bag.filter(x => x[0] === q[0]).length && xa[i + 1]; i++) hop.push({ x: xa[i + 1][0], f: xa[i + 1][1], loai: 4, can: 2, t: 0, quest: 1, do: [[q[0], 1]] });
    this.zs = []; const nz = d.zom[0] + Math.floor(r() * (d.zom[1] - d.zom[0] + 1));
    for (let i = 0; i < nz; i++) { const run = d.giay > 60 && this.day >= 3 && i % 4 === 3; this.z(run ? 'R' : 'W', 6 + r() * (d.rong - 7), { f: Math.floor(r() * d.tang), ngu: r() < .6 ? 1 : 0, face: r() < .5 ? -1 : 1 }); }
    this.room = { id: m.id, d, hop, t: d.giay, thang: d.rong - 1.6 }; Object.assign(this.p, { x: 1.2, f: 0, face: 1 }); this.bul = []; this.ph = 'loot'; this.e('vao'); return true;
  }
  sl(k, n) { return Math.max(1, Math.round(n * (k === 'a9' || k === 'shell' ? this.P['loot.ammo'] : ['wood', 'nail', 'metal'].includes(k) ? this.P['loot.mat'] : 1))); }
  gieo(d) { const out = [], r = this.r, tong = d.loot.reduce((a, x) => a + x[1], 0);
    for (let k = r() < .1 ? 0 : r() < .35 ? 2 : 1; k > 0; k--) { let v = r() * tong; const it = d.loot.find(x => (v -= x[1]) < 0) || d.loot[0]; out.push([it[0], this.sl(it[0], it[2] + Math.floor(r() * (it[3] - it[2] + 1)))]); } return out; }
  oTui() { return this.P['bag.slots'] + (this.plus ? this.P['bag.plus'] : 0); }
  bo(k, n) { // bo vao tui, tra ve so khong con cho
    const mx = ITEM[k][1]; for (const s of this.bag) if (s[0] === k && s[1] < mx) { const a = Math.min(n, mx - s[1]); s[1] += a; n -= a; }
    while (n > 0 && this.bag.length < this.oTui()) { const a = Math.min(n, mx); this.bag.push([k, a]); n -= a; } return n; }
  vut(i) { if (this.bag[i] && !this.bag[i][0].startsWith('q')) this.bag.splice(i, 1); }
  gan() { const h = this.room?.hop.filter(h => h.f === this.p.f && !h.xong && Math.abs(h.x - this.p.x) < .9).sort((a, b) => Math.abs(a.x - this.p.x) - Math.abs(b.x - this.p.x))[0]; return h; }
  ra(tre) {
    if (this.ph !== 'loot') return; const id = this.room.id; let mat = 0;
    if (tre) { mat = Math.ceil(this.bag.length / 2); this.bag = xao(this.bag, this.r).slice(mat); this.p.hp = Math.max(1, this.p.hp - this.P['player.hp'] * this.P['late.hp'] / 100); }
    const x = this.street.x; this.zs = this.street.zs; this.bul = []; this.room = null; this.ph = 'day'; Object.assign(this.p, { x, f: 0, heal: 0 }); this.e('ra', { tre, mat, id });
  }
  cat() { if (!this.bag.length) return; const d = this.bag; this.bag = [];
    for (const [k, n] of d) { if (VK[k]) { if (!this.vk.includes(k)) { this.vk.push(k); if (VK[k][1]) this.p.mag[k] = 0; } } else if (k === 'backpack') this.plus = 1;
      else if (k[0] === 'q') { const q = QUEST[this.quest.b]; if (q && q[0] === k && ++this.quest.n >= q[2]) { this.quest = { b: this.quest.b + 1, n: 0 }; this.e('quest'); } }
      else { this.stock[k] += n; if (k === 'a9') this.cur.loot9 += n; if (k === 'shell') this.cur.loot9 += n * 3; } }
    this.e('cat', { d }); }
  gia(v) { const P = this.P; return { wall: [P['wall.ap'], { wood: P['wall.wood'], nail: P['wall.nail'] }], fixg: [1, { wood: P['fix.wood'] }], fixk: [1, { metal: P['fix.metal'] }], spike: [1, { wood: P['spike.wood'], nail: P['spike.nail'] }], bear: [1, { metal: P['bear.metal'] }], nghi: [1, {}] }[v]; }
  duoc(v, i) { const [ap, c] = this.gia(v), w = this.walls[i];
    if (this.ph !== 'day' || Math.abs(this.p.x) > 16) return 'Chỉ làm được khi ở base';
    if (v === 'wall' && w) return 'Đã có wall'; if (v.startsWith('fix') && (!w || w.hp >= w.max)) return 'Wall đang đầy máu';
    if ((v === 'spike' || v === 'bear') && this.traps[i]) return 'Ô này đã có trap'; if (v === 'nghi' && this.p.hp >= this.P['player.hp']) return 'Máu đang đầy';
    if (this.ap < ap) return 'Không đủ AP'; for (const k in c) if (this.stock[k] < c[k]) return 'Thiếu ' + ITEM[k][0].toLowerCase(); return ''; }
  xay(v, i) { if (this.duoc(v, i)) return false; const [ap, c] = this.gia(v), P = this.P; this.ap -= ap; for (const k in c) this.stock[k] -= c[k];
    if (v === 'wall') this.walls[i] = { hp: P['wall.hp'], max: P['wall.hp'] }; else if (v.startsWith('fix')) this.walls[i].hp = Math.min(this.walls[i].max, this.walls[i].hp + P['fix.hp']);
    else if (v === 'nghi') this.p.hp = Math.min(P['player.hp'], this.p.hp + P['player.hp'] * P['rest.heal'] / 100); else this.traps[i] = this.trap(v);
    this.e('xay', { v }); return true; }
  thuoc() { const s = this.stock, P = this.P, thieu = P['player.hp'] - this.p.hp; if (thieu <= 0 || this.p.heal > 0) return false;
    const k = [['food', P['heal.food']], ['bandage', P['heal.bandage']], ['medkit', P['heal.medkit']]].filter(x => s[x[0]] > 0); if (!k.length) return false;
    const c = k.find(x => x[1] >= thieu) || k[k.length - 1]; s[c[0]]--; this.p.heal = P['heal.time']; this.p.healN = c[1]; this.p.rl = 0; this.e('bang', { v: c[0] }); return true; }

  /* ----- hoang hon, dem ----- */
  hoangHon() { this.cat(); this.zs = []; this.bul = []; this.ph = 'dusk'; this.t = this.P['night.dusk']; this.p.x = kep(this.p.x, X.left + 1, 3); this.p.face = 1; this.e('hoanghon'); }
  // Roi thi tran: tu dem 10, du do quest thi no may cho xe keo rao. Rao mo (keo = 1) thi ve xe bam E la thang, du con zombie.
  // Boss con song thi thanh dung o keo.boss %; Boss chet sau giay 150 thi phan con lai xong trong khoang 2 giay, khoi bat nguoi choi dung cho.
  // Chua no may thi dem nao cung giet het nhu dem 10.
  duocNo() { return !this.no && this.che === 'run' && this.day >= this.DEM.length && this.quest.b >= QUEST.length && (this.ph === 'day' || this.ph === 'dusk'); }
  noMay() { if (!this.duocNo()) return false; this.no = 1; if (this.ph === 'day') this.hoangHon(); this.e('nomay'); return true; }
  buocKeo(dt, inp) { const P = this.P, tran = this.coBoss() ? Math.min(1, P['keo.boss'] / 100) : 1, cu = this.keo; this.keo = Math.max(cu, Math.min(tran, this.t / P['keo.gio'], cu + dt * Math.max(.05, 1 / P['keo.gio'])));
    if (cu < tran && this.keo >= tran) this.e(tran < 1 ? 'ketrao' : 'raomo');
    if (this.keo >= 1 && inp?.e && Math.abs(this.p.x - X.xe) < 1.6) this.xongDem(true); }
  batDem() { const d = this.DEM[Math.min(this.day, this.DEM.length) - 1]; this.ph = 'night'; this.t = this.keo = 0; this.yen = 0; this.song = d.song; const wx = X.wall[1], P = this.P;
    this.cho = []; for (const [t, g] of docDot(d.w, d.song, this.loai)) { let i = 0; for (const [k, n] of g) for (let j = 0; j < n; j++) this.cho.push([t, k, wx + P['night.spawn'] + (k === 'R' ? j : i++) * P['night.gap']]); }
    this.tong = this.cho.length; this.e('dem'); }
  xongDem(thoat) { const P = this.P; this.cur.giay = Math.round(this.t); this.cur.dem = this.day; this.cur.conWall = this.walls.map(w => w ? Math.round(w.hp) : null); this.cur.conMau = Math.round(this.p.hp); this.log.push(this.cur); this.ph = thoat ? 'win' : 'summary';
    this.stock.a9 += P['reward.a9']; this.stock.wood += P['reward.wood']; this.bul = []; this.e('xongdem'); }
  tiep() { if (this.ph === 'summary') { this.day++; this.sang(); } }
  chet() { this.cur.dem = this.day; this.cur.giay = this.ph === 'night' ? Math.round(this.t) : 0; this.cur.chet = this.ph === 'night' ? 1 : 2; this.log.push(this.cur); this.ph = 'over'; this.e('chet'); }

  dau(z, n, src) { if (z.hp <= 0) return; const a = Math.min(n, z.hp); z.hp -= n; z.hurt = .12; z.ngu = 0; z.seen = 8; this.yen = 0; if (this.ph === 'night') this.cur[src] += a; this.e('trung', { x: z.x, f: z.f, src, t: z.t });
    if (z.hp <= 0) { if (this.ph === 'night') this.cur.ha++; this.e('ha', { x: z.x, f: z.f, t: z.t, face: z.face }); } }
  on(x) { for (const z of this.zs) if (Math.abs(z.x - x) < this.P['noise.gun']) { z.ngu = 0; z.seen = 8; }
    if (this.ph === 'loot' && this.r() < .06) this.z('W', .3, { seen: 12, face: 1 }); }
  biDanh(n) { this.p.hp -= n; this.p.hurt = .25; if (this.ph === 'night') this.cur.mau += n; this.yen = 0; this.e('dau', { n }); if (this.p.hp <= 0) { this.p.hp = 0; this.chet(); } }
  doiVk(w) { if (this.vk.includes(w) && this.p.w !== w) { this.p.w = w; this.p.rl = 0; this.p.cd = Math.max(this.p.cd, .15); this.e('doi'); } }
  napDan() { const p = this.p, k = VK[p.w][1]; if (!k || p.rl > 0 || p.mag[p.w] >= this.P[p.w + '.mag']) return; if (this.stock[k] <= 0) return this.e('hetdan'); p.rl = this.P[p.w + '.reload']; this.e('nap'); }
  // inp: { dx, dy, face, ban, nhan (vua bam chuot), nap, e }
  buoc(dt, inp) {
    if (!['day', 'loot', 'dusk', 'night'].includes(this.ph)) return;
    const P = this.P, p = this.p, W = p.w, am = VK[W][1];
    for (const k of ['cd', 'hurt', 'swing']) if (p[k] > 0) p[k] -= dt;
    if (inp.face) p.face = inp.face;
    if (p.heal > 0 && (p.heal -= dt) <= 0) { p.hp = Math.min(P['player.hp'], p.hp + p.healN); this.e('khoe'); }
    const lo = this.ph === 'loot' ? .6 : this.ph === 'day' ? -60 : X.left, hi = this.ph === 'loot' ? this.room.d.rong - .6 : this.ph === 'day' ? 55 : X.wall[1] + P['night.sight'];
    p.move = inp.dx; p.x = kep(p.x + inp.dx * P['player.speed'] * dt, lo, hi); if (inp.dx) p.step += dt;
    // sung va can chien
    if (p.rl > 0 && (p.rl -= dt) <= 0) { const n = Math.min(P[W + '.mag'] - p.mag[W], this.stock[am]); p.mag[W] += n; this.stock[am] -= n; p.rl = 0; this.e('napxong'); }
    if (inp.nap) this.napDan();
    const auto = !am || W === 'smg' || (W === 'pistol' && P['pistol.auto']);
    if ((inp.nhan || (inp.ban && auto)) && p.cd <= 0 && p.heal <= 0) {
      if (!am) { p.cd = 1 / P[W + '.rate']; p.swing = Math.min(.25, p.cd); this.e('chem');
        const z = this.zs.filter(z => z.hp > 0 && z.f === p.f && (z.x - p.x) * p.face > -.3 && Math.abs(z.x - p.x) < P['melee.range'] + (to(z) ? .4 : 0)).sort((a, b) => Math.abs(a.x - p.x) - Math.abs(b.x - p.x))[0]; if (z) this.dau(z, P[W + '.dmg'], 'can');
      } else if (p.rl > 0) { /* dang nap */ } else if (p.mag[W] > 0) {
        p.mag[W]--; p.cd = 1 / P[W + '.rate']; const n = W === 'shotgun' ? P['shotgun.pellets'] : 1;
        if (this.ph === 'night' || this.ph === 'dusk') { this.cur.ban++; if (am === 'a9') this.cur.dan9++; else this.cur.shell++; } else this.cur.nguoc += am === 'a9' ? 1 : 3;
        const phat = { trung: 0 };
        for (let i = 0; i < n; i++) { const g = W === 'shotgun' ? (this.r() * 2 - 1) * P['shotgun.spread'] * Math.PI / 180 : 0; this.bul.push({ x: p.x + p.face * .45, y: .62, vx: p.face * 34 * Math.cos(g), vy: 34 * Math.sin(g), f: p.f, w: W, dmg: P[W + '.dmg'], con: W === 'rifle' ? P['rifle.pierce'] : 1, hit: [], phat, d: 0 }); }
        this.on(p.x); this.e('ban', { w: W });
      } else { p.cd = .25; this.stock[am] > 0 ? this.napDan() : this.e('hetdan'); }
    }
    if (am && p.mag[W] === 0 && this.stock[am] > 0 && p.rl <= 0 && p.cd <= 0) this.napDan();
    // dan bay
    const xa = this.ph === 'night' ? X.wall[1] + P['night.sight'] : 1e9;
    for (const b of this.bul) { const x0 = b.x; b.x += b.vx * dt; b.y += b.vy * dt; b.d += Math.abs(b.vx * dt); const a = Math.min(x0, b.x) - .25, c = Math.max(x0, b.x) + .25, s = Math.sign(b.vx);
      const tr = this.zs.filter(z => z.hp > 0 && z.f === b.f && z.x >= a && z.x <= c && z.x < xa + .3 && b.y > 0 && b.y < (to(z) ? 2 : 1) && !b.hit.includes(z.id)).sort((u, v) => (u.x - v.x) * s);
      for (const z of tr) { if (b.con <= 0) break; b.con--; b.hit.push(z.id); if (!b.phat.trung) { b.phat.trung = 1; if (this.ph === 'night' && !b.src) this.cur.trung++; } if (b.w === 'shotgun' && !to(z)) z.x += s * P['shotgun.knock']; this.dau(z, b.dmg, b.src || 'sung'); }
      if (b.con <= 0 || b.d > 26 || b.y < 0 || (this.ph === 'loot' && (b.x < 0 || b.x > this.room.d.rong))) b.xoa = 1; }
    this.bul = this.bul.filter(b => !b.xoa);
    if (this.ph === 'loot') this.buocLoot(dt, inp); else if (this.ph === 'day') { for (const z of this.zs) this.zNgay(z, dt, 0); if (this.ph === 'day' && Math.abs(p.x) < X.baseR) this.cat(); if (this.ph === 'day' && this.ap <= 0 && Math.abs(p.x) < X.baseR) this.hoangHon(); }
    else if (this.ph === 'dusk') { if ((this.t -= dt) <= 0) this.batDem(); } else this.buocDem(dt, inp);
    this.zs = this.zs.filter(z => z.hp > 0);
  }
  danh(z, dt, m = this.p) { z.atk += dt; z.dang = 1; if (z.atk >= this.P['z.interval']) { z.atk = 0; this.trungDon(m, this.P[z.t + '.hit']); } }
  // Ba cho de lop con (de-xuat.js) them zombie va dong doi: zombie nham ai, ai an don, va con nao tu xu ly rieng (tra ve true)
  dich() { return this.p; }
  trungDon(m, n) { this.biDanh(n); }
  rieng() { return false; }
  coBoss() { return false; }
  zNgay(z, dt, trong) { const P = this.P, p = this.p, d = p.x - z.x, cung = z.f === p.f; if (z.hurt > 0) z.hurt -= dt; z.dang = 0; if (this.ph === 'over') return;
    if (z.ngu) { if (cung && Math.abs(d) < P['wake.near']) { z.ngu = 0; z.seen = 8; this.e('day', { x: z.x, f: z.f }); } return; }
    const trongBase = !trong && Math.abs(p.x) < X.baseR + 1.5; // ban ngay base an toan
    if (cung && Math.abs(d) < P['see.near'] && (z.face * d > 0 || Math.abs(d) < 2)) z.seen = 5; else z.seen -= dt;
    let s = P[z.t + '.speed'], muc = null;
    if (z.seen > 0 && !trongBase) muc = cung ? p.x : this.room.thang; 
    if (muc != null) { const m = muc - z.x; z.face = Math.sign(m) || z.face; if (cung && Math.abs(m) < P['z.reach']) return this.danh(z, dt); if (!cung && Math.abs(m) < .2) { z.f = p.f; return; } z.atk = Math.min(z.atk, P['z.interval'] * .5); z.x += z.face * s * dt; }
    else { z.lt = (z.lt || 0) - dt; if (z.lt <= 0) { z.lt = 1 + this.r() * 3; z.v = this.r() < .4 ? 0 : 1; if (this.r() < .5) z.face = -z.face; } z.x += z.v * z.face * s * .4 * dt; }
    if (trong) { if (z.x < 1.5 && z.seen <= 0) z.face = 1; z.x = kep(z.x, .2, this.room.d.rong - .5); } else if (z.x > -11 && z.x < 0) { z.x = -11; z.face = -1; } else if (z.x < 13 && z.x >= 0) { z.x = 13; z.face = 1; } else z.x = kep(z.x, -60, 55);
  }
  buocLoot(dt, inp) { const p = this.p, R = this.room; R.t -= dt; for (const z of [...this.zs]) { this.zNgay(z, dt, 1); if (this.ph !== 'loot') return; }
    if (inp.dy && R.d.tang > 1 && Math.abs(p.x - R.thang) < 1 && !(p.leo > 0)) { const f = kep(p.f + (inp.dy > 0 ? 1 : -1), 0, R.d.tang - 1); if (f !== p.f) { p.f = f; p.leo = .35; this.e('leo'); } } if (p.leo > 0) p.leo -= dt;
    const h = this.gan(); if (inp.e && h && !inp.dx) { h.t += dt; if (h.t >= h.can) { const duoc = [], du = []; for (const [k, n] of h.do) { const c = this.bo(k, n); if (n - c) duoc.push([k, n - c]); if (c) du.push([k, c]); } h.do = du; h.t = 0;
      if (!du.length) { h.xong = 1; if (!h.hiem && !h.quest) this.loc[R.id]--; } this.e('luc', { duoc, day: du.length, x: h.x, f: h.f }); } } else if (h) h.t = Math.max(0, h.t - dt * 2);
    if (R.t <= 0) this.ra(true); }
  buocDem(dt, inp) { const P = this.P; this.t += dt; this.yen += dt;
    while (this.cho.length && this.cho[0][0] <= this.t) { const [, k, x] = this.cho.shift(); this.z(k, x); }
    const con = this.zs.length + this.cho.length, lao = !this.song && !this.coBoss() && !this.cho.length && this.zs.length <= P['rush.count'];
    for (const z of this.zs) { if (this.ph !== 'night') return; z.dang = 0; if (z.hurt > 0) z.hurt -= dt; if (z.slow > 0) z.slow -= dt; if (z.hold > 0) { z.hold -= dt; continue; } if (this.rieng(z, dt, lao)) continue;
      const m = this.dich(z, lao), d = m.x - z.x, dir = Math.sign(d) || -1; z.face = dir; if (Math.abs(d) < P['z.reach'] + (to(z) ? .3 : 0) && !this.chan(z, m.x, lao)) { this.danh(z, dt, m); continue; }
      const wi = this.chan(z, m.x, lao); const wx = wi ? X.wall[wi - 1] + dir * -(.45 + z.j) : null;
      if (wi && (wx - z.x) * dir <= 0) { const w = this.walls[wi - 1], n = Math.min(w.hp, P[z.t + '.wall'] * dt); w.hp -= n; this.cur.wall += n; this.yen = 0; z.dang = 1; z.go = 1; if (w.hp <= 0) { this.walls[wi - 1] = null; this.e('sap'); } continue; }
      z.go = 0; const x0 = z.x; z.x += dir * P[z.t + '.speed'] * (lao ? P['rush.speed'] : 1) * (z.slow > 0 ? P['spike.slow'] : 1) * dt; z.atk = Math.min(z.atk, P['z.interval'] * .5);
      this.traps.forEach((t, i) => { const tx = X.trap[i]; if (t && t.n > 0 && z.bay !== t.id && (x0 - tx) * (z.x - tx) <= 0) { z.bay = t.id; t.n--; this.e('bay', { x: tx, v: t.t }); if (t.t === 'spike') { z.slow = P['spike.time']; this.dau(z, P['spike.dmg'], 'bay'); } else z.hold = P['bear.time']; if (t.n <= 0) this.traps[i] = null; } }); }
    if (this.ph !== 'night') return;
    if (lao && this.yen > P['rush.idle']) for (const z of this.zs) z.hp = 0;
    if (this.no) this.buocKeo(dt, inp); else if (this.song ? this.t >= this.song : con === 0) { this.zs = []; this.xongDem(); } }
  chan(z, tx, lao) { if (lao && this.P['rush.pass']) return 0; let k = 0, best = 1e9; this.walls.forEach((w, i) => { if (!w) return; const x = X.wall[i]; if ((z.x - x) * (tx - x) < 0 && Math.abs(z.x - x) < best) { best = Math.abs(z.x - x); k = i + 1; } }); return k; }
  conLai() { return this.zs.length + (this.cho?.length || 0); }
}
