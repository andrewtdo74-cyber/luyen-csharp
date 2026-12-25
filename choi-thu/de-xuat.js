// Spitter, Boss, survivor: phan GDD v6 de trong. PA la cac phuong an de so sanh; CHON la phuong an Andrew chon ngay 2026-12-25.
// So cua phuong an duoc chon nam o du-lieu.js (nguon 'chot') va chinh duoc luc choi; PA chi con giu so cua cac phuong an khac.
import { DEM, macDinh } from './du-lieu.js';
import { Game, X } from './mo-phong.js';

// GDD: "tu dem 7, thay 3 Walker trong moi dot lon bang Spitter; dem 10 thay 3 Tank bang Boss".
// Dem 8 dot lon toan Runner nen thay o nhom 7 Walker. Boss ra luc 124 giay, thay Tank cuoi, van truoc nhom cuoi 5 giay nhu nhip cua Tank.
const THAY = { 7: ['64: 10W', '64: 3S 7W'], 8: ['27: 7W', '27: 3S 4W'], 9: ['58: 8R 4W', '58: 8R 3S 1W'], 10: ['60: 8R 4W', '60: 8R 3S 1W'] };
export function demDX(n, { s, b } = {}) {
  let w = DEM[n - 1].w;
  if (s && THAY[n]) w = w.replace(...THAY[n]);
  if (b && n === 10) w = w.replace('24: 1T | ', '').replace('88: 1T | ', '').replace('124: 1T', '124: 1B');
  return { song: DEM[n - 1].song, w };
}

// So chung cho moi phuong an
const CHUNG = {
  'S.hp': 50, 'S.speed': .8, 'S.hit': 8, 'S.wall': 3, 'phun.xa': 8, 'phun.gio': 1.2, 'phun.r': 1, 'phun.dmg': 0, 'phun.wall': 0, 'phun.moi': 3.5, 'vung.t': 0, 'vung.dps': 0, 'vung.r': 1.2,
  'B.hp': 1500, 'B.speed': 1, 'B.hit': 25, 'B.wall': 12, 'B.pha2': .6, 'B.pha3': .25,
  'sv.hp': 80, 'sv.ban': .5, 'sv.gap': .2, 'sv.hoi': 15, 'sv.doi.ban': 0, 'sv.doi.mau': 0, 'sv.doi.di': 0, 'sv.sung': 1, 'sv.toida': 2, 'sv.tam': 7, 'sv.canh': 12, 'sv.nhat': 0 };

export const CHON = { s: 'c', b: 'a', v: 'b' };
export const PA = {
  s: {
    a: { ten: 'Né đòn', so: { 'phun.dmg': 12, 'phun.moi': 3.5 } },
    b: { ten: 'Ăn mòn wall', so: { 'phun.wall': 15, 'phun.moi': 3 } },
    c: { ten: 'Vũng axit', so: {} } },
  b: {
    a: { ten: 'Đồ tể', so: {} },
    b: { ten: 'Kẻ gọi bầy', so: { 'goi.xa': 9, 'goi.moi': 14, 'goi.tran': 8 } },
    c: { ten: 'Khổng lồ axit', so: { 'nem.dmg': 12, 'nem.moi': 5, 'nem.xa': 8, 'B.wall': 10 } } },
  v: {
    a: { ten: 'Đúng như GDD', so: { 'sv.hp': 80, 'sv.ban': .5, 'sv.gap': .2, 'sv.hoi': 15, 'sv.doi.ban': 0, 'sv.sung': 2 } },
    b: { ten: 'Biết nhặt đạn', so: { 'sv.sung': 1 } },
    c: { ten: 'Khắc nghiệt', so: { 'sv.hp': 60, 'sv.ban': .65, 'sv.gap': .15, 'sv.hoi': 0, 'sv.nhat': 10, 'sv.doi.ban': 0, 'sv.doi.mau': 40, 'sv.sung': 0 } } } };
const NHOM_SO = k => /^(S|phun|vung)\./.test(k) ? 's' : /^sv\./.test(k) ? 'v' : 'b';
// so rieng cua dx, khong gom so cua phuong an duoc chon (de P cua ban choi thu quyet dinh)
const soRieng = dx => Object.assign(Object.fromEntries(Object.entries(CHUNG).filter(([k]) => { const n = NHOM_SO(k); return !(k in GOC) || (dx?.[n] && dx[n] !== CHON[n]); })), ...['v', 's', 'b'].map(k => dx?.[k] ? PA[k][dx[k]].so : {}));
const GOC = macDinh();
export const soDX = dx => ({ ...GOC, ...soRieng(dx) });

const CHOT = [3.4, .6]; // hai chot gac sau wall
export class GameDX extends Game {
  // opt.dx: { s, b, v } ma phuong an; opt.sv: vu khi giao cho tung survivor, vd ['shotgun']; opt.tu: vao dem tu giay nay; opt.xep: wave da xep san S va B
  constructor(P, dem, opt = {}) {
    const dx = opt.dx || {}, ds = opt.xep ? dem : dem.map((d, i) => (dx.s || dx.b) && d.w === DEM[i].w ? demDX(i + 1, dx) : d);
    super(Object.assign(Object.create(P), soRieng(dx)), ds, opt); /* ke thua P: doi so luc dang choi van co hieu luc */ this.dx = dx; this.loai = 'WRTSB'; this.axit ||= []; this.vung ||= []; this.sv ||= [];
    if (this.che === 'dem') (opt.sv || []).forEach(w => this.themSV(w));
    if (opt.save) { this.sv = opt.save.sv || []; this.du = opt.save.du || []; }
  }
  save() { return { ...super.save(), ...JSON.parse(JSON.stringify({ dx: this.dx, sv: this.sv, du: this.du || [] })) }; }
  themSV(w) { const c = CHOT.find(x => !this.sv.some(s => s.x === x)), hp = this.P['sv.hp']; if (c == null) return null;
    const s = { id: this.nid++, x: c, f: 0, hp, max: hp, w: w || null, mag: 0, cd: .5, rl: 0, hurt: 0, doi: 0 }; this.sv.push(s); return s; }
  batDem() { this.axit = []; this.vung = []; super.batDem(); if (this.tu0) { this.t = this.tu0; this.cho = this.cho.filter(c => c[0] >= this.t); this.tong = this.cho.length; } }
  tuGiay(t) { this.tu0 = t; }
  dau(z, n, src) { super.dau(z, z.tt === 'choang' ? n * this.P['huc.them'] : n, src); }
  coBoss() { return this.zs.some(z => z.t === 'B') || this.cho?.some(c => c[1] === 'B'); }
  dich(z, lao) { if (lao || !this.sv?.length) return this.p; return this.sv.reduce((m, s) => Math.abs(s.x - z.x) < Math.abs(m.x - z.x) ? s : m, this.p); }
  trungDon(m, n) { if (m === this.p) return this.biDanh(n); this.svDau(m, n); }
  svDau(s, n) { if (s.hp <= 0) return; s.hp -= n; s.hurt = .15; this.yen = 0; this.cur.svMat = (this.cur.svMat || 0) + n; this.e('svdau', { x: s.x, n });
    if (s.hp <= 0) { this.sv = this.sv.filter(x => x !== s); this.cur.svChet = (this.cur.svChet || 0) + 1; this.e('svchet', { x: s.x }); this.matSung(s); } }
  matSung(s) { if (!s.w) return; const k = AMMO[s.w], cach = this.P['sv.sung']; this.stock[k] += s.mag; if (cach === 2) this.traSung(s.w); else if (cach === 1) (this.roi ||= []).push(s.w); s.w = null; }
  traSung(w) { if (this.vk.includes(w)) (this.du ||= []).push(w); else { this.vk.push(w); this.p.mag[w] = 0; } }

  /* ----- axit: bay theo vong cung qua wall, roi xuong diem da ngam ----- */
  phun(z, x, o = {}) { const P = this.P; this.axit.push({ x0: z.x, x, t: 0, T: P['phun.gio'], r: P['phun.r'], dmg: P['phun.dmg'], id: this.nid++, ...o }); this.e('phun', { x: z.x }); }
  buocAxit(dt) { const P = this.P;
    for (const a of this.axit) { if ((a.t += dt) < a.T) continue; a.xong = 1; this.e('axit', { x: a.x });
      if (a.wall != null) { const w = this.walls[a.wall]; if (w) { this.wallDau(a.wall, P['phun.wall']); continue; } }
      if (a.dmg) for (const m of [this.p, ...this.sv]) if (Math.abs(m.x - a.x) < a.r) { this.trungDon(m, a.dmg); if (this.ph !== 'night') return; }
      if (P['vung.t'] && !a.sach) this.vung.push({ x: a.x, r: P['vung.r'], t: P['vung.t'], n: .5, id: a.id }); }
    this.axit = this.axit.filter(a => !a.xong);
    for (const v of this.vung) { v.t -= dt; if ((v.n -= dt) > 0) continue; v.n = .5; for (const m of [this.p, ...this.sv]) if (Math.abs(m.x - v.x) < v.r) { this.trungDon(m, P['vung.dps'] / 2); if (this.ph !== 'night') return; } }
    this.vung = this.vung.filter(v => v.t > 0); }
  wallDau(i, n) { const w = this.walls[i]; if (!w) return; n = Math.min(n, w.hp); w.hp -= n; this.cur.wall += n; this.yen = 0; if (w.hp <= 0) { this.walls[i] = null; this.e('sap'); } }
  wallNgoai() { return this.walls[1] ? 1 : this.walls[0] ? 0 : null; }
  toi(z, x, v, dt) { const d = x - z.x, b = v * (z.slow > 0 ? this.P['spike.slow'] : 1) * dt; z.face = Math.sign(this.p.x - z.x) || -1; if (Math.abs(d) <= b) { z.x = x; return true; } z.x += Math.sign(d) * b; this.quaTrap(z, z.x - Math.sign(d) * b); return false; }
  quaTrap(z, x0) { const P = this.P; this.traps.forEach((t, i) => { const tx = X.trap[i]; if (!t || t.n <= 0 || z.bay === t.id || (x0 - tx) * (z.x - tx) > 0) return; z.bay = t.id; t.n--; this.e('bay', { x: tx, v: t.t }); if (t.t === 'spike') { z.slow = P['spike.time']; this.dau(z, P['spike.dmg'], 'bay'); } else z.hold = P['bear.time']; if (t.n <= 0) this.traps[i] = null; }); }

  /* ----- zombie dac biet; tra ve true la da xu ly xong con nay ----- */
  rieng(z, dt, lao) {
    if (z.t === 'S') return this.spitter(z, dt, lao);
    if (z.t === 'B') return this['boss_' + (this.dx.b || 'a')](z, dt);
    return false;
  }
  spitter(z, dt, lao) { const P = this.P; if (lao) return false; // chong ket: con 3 zombie tro xuong thi Spitter cung lao vao
    const x = X.wall[1] + P['phun.xa'] + z.j; if (z.x > x) { this.toi(z, x, P['S.speed'], dt); return true; }
    z.face = -1; z.cho = (z.cho ?? 1 + z.j * 2) - dt; z.dang = z.cho < .5 ? 1 : 0; if (z.cho > 0) return true;
    z.cho = P['phun.moi']; const w = this.wallNgoai(); P['phun.wall'] && w != null ? this.phun(z, X.wall[w], { wall: w }) : this.phun(z, this.p.x, P['phun.dmg'] ? {} : { dmg: 8 }); /* nham player, khong nham survivor vi ho dung yen */ return true; }
  pha(z) { const k = z.hp / z.max, P = this.P, n = k <= P['B.pha3'] ? 3 : k <= P['B.pha2'] ? 2 : 1; if (n > (z.pha || 1)) { z.pha = n; z.tt = null; this.e('pha', { n }); } return z.pha ||= 1; }
  // di toi wall roi dap nhu Tank, nhan toc do va luc dap
  dap(z, dt, kv = 1, kw = 1) { const P = this.P, m = this.dich(z), i = this.chan(z, m.x) - 1; if (i < 0) { if (Math.abs(m.x - z.x) < P['z.reach'] + .3) { this.danh(z, dt, m); return true; } this.toi(z, m.x, P['B.speed'] * kv, dt); return false; }
    if (this.toi(z, X.wall[i] + .6 * Math.sign(z.x - m.x), P['B.speed'] * kv, dt)) { z.dang = 1; this.wallDau(i, P['B.wall'] * kw * dt); return true; } return false; }
  boss_a(z, dt) { const P = this.P, n = this.pha(z); if (n === 1) { this.dap(z, dt); return true; } if (n === 3) { this.dap(z, dt, 1.6, 1.5); return true; }
    z.tt ||= 'lui'; z.dem = (z.dem || 0) - dt; const w = this.wallNgoai(), moc = w != null ? X.wall[w] : this.dich(z).x;
    if (z.tt === 'lui') { if (this.toi(z, moc + .6 + P['huc.lui'], 2, dt)) { z.tt = 'gong'; z.dem = 1.5; this.e('gong', {}); } }
    else if (z.tt === 'gong') { if (z.dem <= 0) { z.tt = 'huc'; z.toiX = moc + (w != null ? .6 : 0); } }
    else if (z.tt === 'huc') { if (this.toi(z, z.toiX, P['huc.toc'], dt)) { if (w != null) this.wallDau(w, P['huc.wall']); else for (const m of [this.p, ...this.sv]) if (Math.abs(m.x - z.x) < 1.2) { this.trungDon(m, P['B.hit']); if (this.ph !== 'night') return true; } this.e('huc', { x: z.x }); z.tt = 'choang'; z.dem = P['huc.choang']; } }
    else if (z.dem <= 0) z.tt = 'lui';
    return true; }
  boss_b(z, dt) { const P = this.P, n = this.pha(z); if (n === 3) { this.dap(z, dt, 1.4, 1); return true; }
    if (!this.toi(z, X.wall[1] + P['goi.xa'], P['B.speed'], dt)) return true; z.dem = (z.dem ?? 2) - dt; z.tt = z.dem < 1.2 ? 'gao' : null;
    if (z.dem <= 0) { z.dem = P['goi.moi']; this.e('goi', { x: z.x }); const con = this.zs.filter(k => k.bay2).length, so = Math.min(n === 1 ? 4 : 5, P['goi.tran'] - con); for (let i = 0; i < so; i++) this.z(n === 1 ? 'W' : 'R', X.wall[1] + P['night.spawn'] + i, { bay2: 1 }); }
    return true; }
  boss_c(z, dt) { const P = this.P, n = this.pha(z), nhanh = n === 3 ? .6 : 1; z.dem = (z.dem ?? 2) - dt; let yen = true;
    if (n === 1) yen = this.toi(z, X.wall[1] + P['nem.xa'], P['B.speed'], dt); else this.dap(z, dt, n === 3 ? 1.5 : 1, 1);
    z.tt = yen && z.dem < .8 ? 'gao' : null;
    if (yen && z.dem <= 0) { z.dem = P['nem.moi'] * nhanh; const x = this.p.x; for (const d of n === 1 ? [0, -2.4, 2.4] : [0]) this.phun(z, Math.min(X.wall[0] - .5, x + d), { sach: 1, dmg: P['nem.dmg'], T: P['phun.gio'] + Math.abs(d) * .06 }); }
    return true; }

  /* ----- survivor o chot gac ----- */
  buocSV(dt) { const P = this.P; for (const s of this.sv) { if (s.hurt > 0) s.hurt -= dt; if (!s.w) continue; const k = AMMO[s.w], ti = P['sv.ban'] * (s.doi ? P['sv.doi.ban'] : 1); s.cd -= dt; if (ti <= 0) continue;
      if (s.rl > 0) { if ((s.rl -= dt) <= 0) { const n = Math.min(P[s.w + '.mag'] - s.mag, this.stock[k]); s.mag += n; this.stock[k] -= n; } continue; }
      if (s.mag <= 0) { if (this.stock[k] > 0) s.rl = P[s.w + '.reload']; continue; }
      const tam = s.w === 'shotgun' ? P['sv.tam'] : 99, m = this.zs.find(z => z.hp > 0 && z.x > s.x && z.x < X.wall[1] + Math.min(P['night.sight'], P['sv.canh']) && z.x - s.x < tam); if (!m || s.cd > 0) continue;
      s.cd = 1 / P[s.w + '.rate'] / ti; s.mag--; if (k === 'a9') this.cur.svDan = (this.cur.svDan || 0) + 1; else this.cur.svDan = (this.cur.svDan || 0) + 3; const n = s.w === 'shotgun' ? P['shotgun.pellets'] : 1, phat = { trung: 0 };
      for (let i = 0; i < n; i++) { const g = s.w === 'shotgun' ? (this.r() * 2 - 1) * P['shotgun.spread'] * Math.PI / 180 : 0; this.bul.push({ x: s.x + .45, y: .62, vx: 34 * Math.cos(g), vy: 34 * Math.sin(g), f: 0, w: s.w, dmg: P[s.w + '.dmg'], con: s.w === 'rifle' ? P['rifle.pierce'] : 1, hit: [], phat, d: 0, src: 'sv' }); } this.e('svban', { w: s.w, x: s.x }); } }
  buocDem(dt, inp) { this.cur.sv ||= 0; this.buocAxit(dt); if (this.ph !== 'night') return; this.buocSV(dt); super.buocDem(dt, inp); }

  /* ----- ca run: gap khi loot, an moi sang, giao sung ----- */
  vao(m) { if (!super.vao(m)) return false; this.cuu = 0; if (!this.dx.v || this.sv.length >= this.P['sv.toida'] || this.r() >= this.P['sv.gap']) return true;
    const R = this.room, cho = []; for (let f = 0; f < R.d.tang; f++) for (let x = 5; x <= R.d.rong - 3; x += .5) if (!R.hop.some(h => h.f === f && Math.abs(h.x - x) < 1.1) && Math.abs(x - R.thang) > 1.2) cho.push([x, f]);
    const c = cho[Math.floor(this.r() * cho.length)]; if (c) R.hop.push({ x: c[0], f: c[1], loai: 5, can: 3, t: 0, quest: 1, nguoi: 1, do: [['nguoi', 1]] }); return true; }
  bo(k, n) { if (k !== 'nguoi') return super.bo(k, n); this.cuu++; return 0; }
  ra(tre) { if (this.ph !== 'loot') return; const n = this.cuu; this.cuu = 0; super.ra(tre); if (!n) return; if (tre) return this.e('lacnguoi'); this.themSV(null); this.cur.gap = 1; this.e('venha'); }
  sang(tai) { super.sang(tai); const P = this.P; this.axit = []; this.vung = []; this.sv ||= []; if (this.day < 2 || tai) return;
    for (const w of this.roi || []) this.traSung(w); this.roi = []; // qua duoc dem thi nhat lai sung roi o chot
    const b = { an: 0, dan: 0, doi: 0, di: 0 };
    for (const s of [...this.sv]) { if (this.stock.food > 0) { this.stock.food--; s.doi = 0; s.hp = Math.min(s.max, s.hp + P['sv.hoi']); this.stock.a9 += P['sv.nhat']; b.an++; b.dan += P['sv.nhat']; continue; }
      s.doi++; b.doi++; s.hp -= P['sv.doi.mau']; if (s.hp > 0 && !(P['sv.doi.di'] && s.doi >= P['sv.doi.di'])) continue;
      this.sv = this.sv.filter(x => x !== s); b.di++; if (s.w && (s.hp > 0 || P['sv.sung'])) this.lay(s); }
    if (b.an || b.doi) { this.cur.doi = b.doi; this.e('ansang', b); } }
  // sung co the giao: sung du trong kho, roi toi sung nguoi choi dang mang
  sungKho() { return [...new Set([...(this.du || []), ...this.vk])].filter(w => AMMO[w]); }
  giao(s, w) { if (s.w || !this.sungKho().includes(w)) return false; const i = (this.du || []).indexOf(w);
    if (i >= 0) this.du.splice(i, 1); else { this.vk = this.vk.filter(x => x !== w); this.stock[AMMO[w]] += this.p.mag[w] || 0; delete this.p.mag[w]; if (this.p.w === w) { this.p.w = this.vk.find(x => AMMO[x]) || this.vk[0]; this.p.rl = 0; } }
    s.w = w; s.mag = 0; s.rl = 0; return true; }
  lay(s) { if (!s.w) return false; this.stock[AMMO[s.w]] += s.mag; s.mag = 0; this.traSung(s.w); s.w = null; return true; }
  chua(s, k) { if (s.hp >= s.max || !(this.stock[k] > 0)) return false; this.stock[k]--; s.hp = Math.min(s.max, s.hp + this.P['heal.' + k]); return true; }
}
export const AMMO = { pistol: 'a9', smg: 'a9', shotgun: 'shell', rifle: 'r556' };
