// Ve canh game bang hinh khoi tren canvas. Khong doi trang thai game.
import { DIA_DIEM } from './du-lieu.js';
import { X, rng, to } from './mo-phong.js';
const mix = (a, b, t) => { const p = c => [1, 3, 5].map(i => parseInt(c.slice(i, i + 2), 16)), x = p(a), y = p(b); return `rgb(${x.map((v, i) => Math.round(v + (y[i] - v) * t)).join()})`; };
const TROI = [[0, '#0d1426', '#27304d'], [.18, '#33304f', '#c0664a'], [.5, '#6f9ab0', '#e8c08c'], [1, '#86b4c9', '#d5e2d8']];
const mau = (L, i) => { for (let k = 1; k < TROI.length; k++) if (L <= TROI[k][0]) return mix(TROI[k - 1][i], TROI[k][i], (L - TROI[k - 1][0]) / (TROI[k][0] - TROI[k - 1][0])); return TROI[3][i]; };
const XA = [0, 1].map(k => { const r = rng(5 + k); return Array.from({ length: 60 }, () => [2 + r() * 3, (k ? 1.4 : 2.6) + r() * 2.6, r()]); });
const SAO = (() => { const r = rng(9); return Array.from({ length: 70 }, () => [r(), r() * .5, r()]); })();

export class Ve {
  constructor(cv) { this.cv = cv; this.c = cv.getContext('2d'); this.cam = 0; this.hat = []; this.so = []; this.rung = 0; this.L = 1; this.khoi = !matchMedia('(prefers-reduced-motion:reduce)').matches; }
  size() { const d = Math.min(devicePixelRatio || 1, 2), w = innerWidth, h = innerHeight; if (this.cv.width !== Math.round(w * d) || this.cv.height !== Math.round(h * d)) { this.cv.width = Math.round(w * d); this.cv.height = Math.round(h * d); } this.w = w; this.h = h; this.c.setTransform(d, 0, 0, d, 0, 0); }
  bao(k, e, f) { // hieu ung theo su kien
    if (k === 'ha' || k === 'trung') for (let i = 0; i < (k === 'ha' ? 12 : 3); i++) this.hat.push({ x: e.x, y: (e.f || 0) * 3 + .4 + Math.random() * .4, vx: (Math.random() - .5) * 5, vy: Math.random() * 4, t: .5, m: '#8d2f36' });
    if (k === 'ban') { this.hat.push({ x: e.x + e.face * .75, y: f * 3 + .62, vx: 0, vy: 0, t: .05, m: '#fff0b0', r: .24 }); if (e.w === 'shotgun') this.rung = .18; }
    if (k === 'dau') this.rung = .25; if (k === 'sap') this.rung = .4; if (k === 'huc') this.rung = .5;
    if (k === 'axit') for (let i = 0; i < 12; i++) this.hat.push({ x: e.x, y: .1, vx: (Math.random() - .5) * 6, vy: 1 + Math.random() * 4, t: .5, m: '#b9e34a' });
    if (k === 'svban') this.hat.push({ x: e.x + .75, y: .62, vx: 0, vy: 0, t: .05, m: '#fff0b0', r: .24 });
  }
  noi(x, y, s, m = '#fff') { this.so.push({ x, y, s, m, t: 1.3 }); }
  sx(x) { return (x - this.cam) * this.s; }
  sy(y) { return this.g0 - y * this.s; }
  o(x, y, w, h, m, r = 0) { const c = this.c; c.fillStyle = m; if (r) { c.beginPath(); c.roundRect(this.sx(x), this.sy(y + h), w * this.s, h * this.s, r * this.s); c.fill(); } else c.fillRect(this.sx(x), this.sy(y + h), w * this.s + .6, h * this.s + .6); }
  chu(t, x, y, px, m = '#fff', a = 'center') { const c = this.c; c.font = `700 ${px}px "Hanken Grotesk",system-ui,sans-serif`; c.textAlign = a; c.fillStyle = m; c.fillText(t, this.sx(x), this.sy(y)); }
  thanh(x, y, w, k, m) { this.o(x - w / 2, y, w, .09, 'rgba(8,10,18,.75)'); this.o(x - w / 2, y, w * Math.max(0, k), .09, m); }

  frame(g, dt, ui) {
    this.size(); const c = this.c, W = this.w, H = this.h, loot = g.ph === 'loot' || (g.ph === 'over' && g.room), dem = ['dusk', 'night', 'summary', 'win'].includes(g.ph) || (g.ph === 'over' && !g.room && g.cur.chet === 1);
    const vw = loot ? Math.max(15, W / H * 7.8) : dem ? (g.no ? 28.6 : 24.6) : Math.max(17, W / H * 8.4); this.s = W / vw;
    this.g0 = loot ? H * .5 + (g.room.d.tang === 2 ? 2.7 : 1.4) * this.s : Math.min(H * .76, H - 1.6 * this.s);
    const muc = dem ? (g.no ? -9.1 : -5.1) : /* dem no may: lui ra cho thay xe va rao */ loot ? Math.max(-1, Math.min(g.room.d.rong + 1 - vw, g.p.x - vw / 2)) : g.p.x - vw / 2;
    this.cam = this.cu === (loot ? 1 : dem ? 2 : 0) && !dem ? this.cam + (muc - this.cam) * Math.min(1, dt * 9) : muc; this.cu = loot ? 1 : dem ? 2 : 0;
    const Lm = g.ph === 'day' || loot ? .12 + .88 * g.ap / Math.max(1, g.P['day.ap']) : g.ph === 'dusk' ? .12 * g.t / Math.max(.1, g.P['night.dusk']) : 0; this.L += (Lm - this.L) * Math.min(1, dt * 2);
    c.save(); if (this.rung > 0) { this.rung -= dt; if (this.khoi) c.translate((Math.random() - .5) * this.rung * 26, (Math.random() - .5) * this.rung * 26); }
    loot ? this.phong(g, ui) : this.pho(g, dem);
    if (g.ph !== 'over' || g.p.hp > 0) this.nguoi(g); else this.xac(g.p.x, g.p.f);
    if (g.sv && !g.room) this.dongDoi(g);
    for (const z of [...g.zs].sort((a, b) => b.x - a.x)) this.zom(z, g);
    if (g.axit) this.axit(g);
    for (const b of g.bul) { c.strokeStyle = '#ffe9a8'; c.lineWidth = b.w === 'rifle' ? 3 : 2; const y = b.y + b.f * 3; c.beginPath(); c.moveTo(this.sx(b.x), this.sy(y)); c.lineTo(this.sx(b.x - Math.sign(b.vx) * .6), this.sy(y - b.vy / Math.abs(b.vx) * .6)); c.stroke(); }
    this.hat = this.hat.filter(h => (h.t -= dt) > 0); for (const h of this.hat) { h.x += h.vx * dt; h.y += h.vy * dt; h.vy -= 14 * dt; c.globalAlpha = Math.min(1, h.t * 4); const r = h.r || .07; h.r ? this.o(h.x - r, h.y - r, r * 2, r * 2, h.m, r) : this.o(h.x - r / 2, h.y, r, r, h.m); } c.globalAlpha = 1;
    this.so = this.so.filter(n => (n.t -= dt) > 0); for (const n of this.so) { c.globalAlpha = Math.min(1, n.t * 2); n.y += dt * .5; c.lineWidth = 4; c.strokeStyle = 'rgba(8,10,18,.8)'; c.font = '700 15px "Hanken Grotesk",system-ui,sans-serif'; c.textAlign = 'center'; c.strokeText(n.s, this.sx(n.x), this.sy(n.y)); this.chu(n.s, n.x, n.y, 15, n.m); } c.globalAlpha = 1;
    c.restore();
    if (g.p.hurt > 0) { const v = c.createRadialGradient(W / 2, H / 2, H * .3, W / 2, H / 2, W * .65); v.addColorStop(0, 'rgba(170,30,30,0)'); v.addColorStop(1, `rgba(170,30,30,${Math.min(.6, g.p.hurt * 2.4)})`); c.fillStyle = v; c.fillRect(0, 0, W, H); }
  }

  pho(g, dem) {
    const c = this.c, W = this.w, H = this.h, L = this.L, s = this.s, t = c.createLinearGradient(0, 0, 0, this.g0); t.addColorStop(0, mau(L, 1)); t.addColorStop(1, mau(L, 2)); c.fillStyle = t; c.fillRect(-20, -20, W + 40, H + 40);
    if (L < .2) { c.fillStyle = '#dfe6ff'; for (const [x, y, r] of SAO) { c.globalAlpha = (1 - L / .2) * (.3 + r * .6); c.fillRect(x * W, y * this.g0, 1.5 + r, 1.5 + r); } c.globalAlpha = 1 - L / .2; c.fillStyle = '#e9e4cf'; c.beginPath(); c.arc(W * .8, H * .16, 24, 0, 7); c.fill(); c.globalAlpha = 1; }
    XA.forEach((ds, k) => { const p = k ? .5 : .25, m = mix(k ? '#141a2c' : '#1d2540', k ? '#6d8a8c' : '#93adb0', L); let x = -70; for (const [w, h, r] of ds) { const px = (x - this.cam * p) * s; if (px > -w * s && px < W) { c.fillStyle = m; c.fillRect(px, this.g0 - h * s, w * s + 1, h * s); if (L < .3 && r > .6) { c.fillStyle = 'rgba(240,190,100,.22)'; c.fillRect(px + w * s * .3, this.g0 - h * s * .75, s * .28, s * .36); } } x += w + .2; } });
    // toa nha
    for (const m of g.map) if (m.x > this.cam - 5 && m.x < this.cam + W / s + 5) this.nha(m, g, dem);
    // base
    const d = (a, b = .5) => mix('#1a2036', a, b + (1 - b) * L); this.o(-5, 0, 8.2, 2.7, d('#6a6257')); this.o(-5.3, 2.7, 8.8, .28, d('#4a443d')); this.o(-3.9, .9, 1.1, 1, d('#3d4650')); this.o(-1.9, 0, 1.1, 1.75, d('#4b3a2c')); this.o(.5, .9, 1.6, 1, L < .3 ? '#d9a552' : d('#3d4650')); this.o(1.25, .9, .1, 1, d('#4a443d')); this.o(-2.2, 2.05, 1.7, .5, d('#3b352e'), .05); this.chu('BASE', -1.35, 2.2, Math.max(12, s * .26), d('#f0e6d2', .7));
    // mat duong
    const v = c.createLinearGradient(0, this.g0, 0, H); v.addColorStop(0, mix('#242a3b', '#8f918b', L)); v.addColorStop(.16, mix('#242a3b', '#8f918b', L)); v.addColorStop(.17, mix('#171b29', '#5b5f63', L)); v.addColorStop(1, mix('#0f1320', '#484c51', L)); c.fillStyle = v; c.fillRect(-20, this.g0, W + 40, H - this.g0 + 40);
    c.fillStyle = mix('#33384a', '#c9c3a4', L); for (let x = Math.floor(this.cam / 3) * 3; x < this.cam + W / s + 3; x += 3) c.fillRect(this.sx(x), this.g0 + (H - this.g0) * .55, 1.3 * s, 4);
    if (L < .35) { const a = (1 - L / .35), y = c.createRadialGradient(this.sx(1.3), this.sy(1.3), 0, this.sx(1.3), this.sy(1.3), 7 * s); y.addColorStop(0, `rgba(255,196,105,${.3 * a})`); y.addColorStop(1, 'rgba(255,196,105,0)'); c.fillStyle = y; c.fillRect(-20, -20, W + 40, H + 40);
      if (dem) { const px = this.sx(g.p.x), py = this.sy(.65), f = g.p.face, q = c.createLinearGradient(px, 0, px + f * 17 * s, 0); q.addColorStop(0, `rgba(255,240,200,${.3 * a})`); q.addColorStop(1, 'rgba(255,240,200,.02)'); c.fillStyle = q; c.beginPath(); c.moveTo(px, py); c.lineTo(px + f * 17 * s, py - 2.6 * s); c.lineTo(px + f * 17 * s, py + 1.3 * s); c.fill(); } }
    this.raoXe(g, d);
    // wall, trap
    X.wall.forEach((x, i) => { const w = g.walls[i]; if (w) this.wall(x, w); else if (g.ph === 'day' && Math.abs(g.p.x) < 16) this.oTrong(x, 1.6, i ? 'Wall ngoài' : 'Wall trong'); });
    X.trap.forEach((x, i) => { const w = g.traps[i]; if (w) this.bay(x, w); else if (g.ph === 'day' && Math.abs(g.p.x) < 16) this.oTrong(x, .35, 'Trap ' + (i + 1)); });
  }
  // xe tai lat chan duong ben trai (rao) va xe cua player; dem no may thi day toi keo xe tai sang ben duong
  raoXe(g, d) { const c = this.c, s = this.s, no = g.no && g.ph !== 'dusk' && g.ph !== 'day', k = g.keo || 0, mo = no && k >= 1, y = -1.15 * k, xt = -9 - .2 * k, run = no && !mo && this.khoi && g.ph === 'night' ? Math.sin(performance.now() / 28) * .012 : 0;
    this.o(xt, y + .12, 2.1, 1.25, d('#8c8f94'), .05); for (const o of [.35, .85, 1.35]) this.o(xt + o, y + .16, .06, 1.17, d('#6f7378')); this.o(xt + 2.1, y + .12, .75, .95, d('#a8553c'), .1); this.o(xt + 2.3, y + .55, .4, .36, d('#2c3640'), .05); // thung va cabin nam nghieng
    for (const o of [.3, 1.15, 2.3]) { c.fillStyle = d('#22262c'); c.beginPath(); c.arc(this.sx(xt + o + .2), this.sy(y + 1.42), .21 * s, 0, 7); c.fill(); c.fillStyle = d('#7d838a'); c.beginPath(); c.arc(this.sx(xt + o + .2), this.sy(y + 1.42), .09 * s, 0, 7); c.fill(); }
    if (no && !mo) { c.strokeStyle = '#c9c3a4'; c.lineWidth = 2; c.beginPath(); c.moveTo(this.sx(xt + 2.8), this.sy(y + .4)); c.lineTo(this.sx(X.xe - 1.3), this.sy(.42)); c.stroke(); }
    if (mo) { const q = c.createLinearGradient(this.sx(X.xe - 1.3), 0, this.sx(X.xe - 6), 0); q.addColorStop(0, 'rgba(255,240,190,.55)'); q.addColorStop(1, 'rgba(255,240,190,0)'); c.fillStyle = q; c.beginPath(); c.moveTo(this.sx(X.xe - 1.28), this.sy(.5)); c.lineTo(this.sx(X.xe - 6), this.sy(1.5)); c.lineTo(this.sx(X.xe - 6), this.sy(-.2)); c.fill(); }
    const x = X.xe, xe = d('#3f7c86'); this.o(x - 1.3, .22 + run, 2.6, .46, xe, .12); c.fillStyle = xe; c.beginPath(); c.moveTo(this.sx(x - .75), this.sy(.66 + run)); c.lineTo(this.sx(x - .42), this.sy(1.08 + run)); c.lineTo(this.sx(x + .55), this.sy(1.08 + run)); c.lineTo(this.sx(x + .95), this.sy(.66 + run)); c.fill();
    c.fillStyle = d('#c5dbe0', .35); c.beginPath(); c.moveTo(this.sx(x - .58), this.sy(.68 + run)); c.lineTo(this.sx(x - .35), this.sy(1 + run)); c.lineTo(this.sx(x + .02), this.sy(1 + run)); c.lineTo(this.sx(x + .02), this.sy(.68 + run)); c.fill(); c.beginPath(); c.moveTo(this.sx(x + .1), this.sy(.68 + run)); c.lineTo(this.sx(x + .1), this.sy(1 + run)); c.lineTo(this.sx(x + .5), this.sy(1 + run)); c.lineTo(this.sx(x + .78), this.sy(.68 + run)); c.fill();
    for (const o of [-.8, .8]) { c.fillStyle = d('#1c2026'); c.beginPath(); c.arc(this.sx(x + o), this.sy(.23), .23 * s, 0, 7); c.fill(); c.fillStyle = d('#9aa2aa'); c.beginPath(); c.arc(this.sx(x + o), this.sy(.23), .1 * s, 0, 7); c.fill(); }
    this.o(x - 1.32, .42 + run, .12, .16, no ? '#fff3c0' : d('#d8d2b8'), .04); this.o(x + 1.22, .42 + run, .1, .16, no ? '#ff6a55' : d('#8a3a34'), .03);
    if (mo && g.ph === 'night') this.chu('E: lên xe', x, 1.55, 15, '#ffd36b'); else if (g.ph === 'day' && g.duocNo() && Math.abs(g.p.x - x) < 5) this.chu('E: nổ máy', x, 1.35, 14, '#ffd36b'); }
  oTrong(x, h, t) { const c = this.c; c.setLineDash([5, 4]); c.strokeStyle = 'rgba(255,255,255,.55)'; c.lineWidth = 1.5; c.strokeRect(this.sx(x - .35), this.sy(h), .7 * this.s, h * this.s); c.setLineDash([]); this.chu(t, x, h + .18, 12, 'rgba(255,255,255,.85)'); }
  wall(x, w) { const k = w.hp / w.max; for (let i = 0; i < 4; i++) { this.o(x - .22 + (i % 2) * .05, i * .42, .42, .39, ['#8a6238', '#7d5832', '#94693d', '#775330'][i], .04); if (k < .7 && i % 2 === 0) this.o(x - .1, i * .42 + .1, .2, .05, '#2d2015'); if (k < .35) this.o(x - .18, i * .42 + .22, .28, .06, '#2d2015'); } this.o(x - .3, 0, .1, 1.75, '#5d4226'); this.thanh(x, 1.95, 1.3, k, k > .5 ? '#7fcf83' : k > .25 ? '#efb24c' : '#e8604f'); this.chu(Math.ceil(w.hp), x, 2.13, 12); }
  bay(x, t) { if (t.t === 'spike') for (let i = 0; i < 5; i++) { const c = this.c, a = this.sx(x - .5 + i * .2); c.fillStyle = '#c9d0d8'; c.beginPath(); c.moveTo(a, this.g0); c.lineTo(a + .1 * this.s, this.sy(.34)); c.lineTo(a + .2 * this.s, this.g0); c.fill(); } else { this.o(x - .4, 0, .8, .1, '#aeb6bf'); for (let i = 0; i < 4; i++) this.o(x - .36 + i * .2, .08, .08, .14, '#e4e8ec'); } this.chu(t.t === 'spike' ? 'x' + t.n : 'Bear', x, .5, 12); }
  nha(m, g, dem) { const d = DIA_DIEM[m.id], L = this.L, k = a => mix('#141a2c', a, .3 + .7 * L), x = m.x, cao = d.tang === 2 ? 4.1 : 2.9;
    this.o(x - 4, 0, 8, cao, k(d.mau)); this.o(x - 4.15, cao, 8.3, .2, k('#2f3338')); for (let f = 0; f < d.tang; f++) for (const o of [-3.2, -1.9 - (f ? 0 : .1), 1.2, 2.4]) this.o(x + o, 1 + f * 1.75, .85, .8, L < .25 && (o + f) % 2 > 1 ? '#b88a45' : k('#c5dbe0'), .03);
    if (m.id === 'nhatho') { const c = this.c; c.fillStyle = k('#5b4e73'); c.beginPath(); c.moveTo(this.sx(x - 1.5), this.sy(cao)); c.lineTo(this.sx(x), this.sy(cao + 1.7)); c.lineTo(this.sx(x + 1.5), this.sy(cao)); c.fill(); this.o(x - .06, cao + 1.5, .12, .8, k('#efe6d0')); this.o(x - .25, cao + 1.95, .5, .12, k('#efe6d0')); }
    if (m.id === 'xang') for (const o of [-3, 3]) { this.o(x + o - .25, 0, .5, 1.05, k('#e9e4d8'), .06); this.o(x + o - .16, .65, .32, .24, k('#30343a')); }
    this.o(x - 2.1, cao - .62, 4.2, .52, k('#1d2127'), .05); this.chu(d.ten, x, cao - .47, Math.max(12, this.s * .3), k('#ffffff')); this.o(x - .55, 0, 1.1, 1.65, k('#23272d')); this.o(x + .3, .75, .1, .1, k('#e8c46a'));
    if (!dem && g.ph === 'day' && Math.abs(m.x - g.p.x) < 7) this.chu(`${g.apVao(m)} AP · ${d.giay} giây · rủi ro ${d.rui.toLowerCase()}`, x, 1.8, 13, '#fff'); }

  phong(g, ui) { const c = this.c, R = g.room, d = R.d, W = this.w; c.fillStyle = '#0c0f17'; c.fillRect(-20, -20, W + 40, this.h + 40);
    for (let f = 0; f < d.tang; f++) { const y = f * 3; this.o(0, y, d.rong, 2.75, mix(d.mau, '#22262f', .62)); this.o(0, y, d.rong, .35, mix(d.mau, '#1a1d25', .75)); for (let x = 3; x < d.rong - 2; x += 6) { this.o(x - .5, y + 2.6, 1, .08, '#f3e3b4'); const v = c.createRadialGradient(this.sx(x), this.sy(y + 2.5), 0, this.sx(x), this.sy(y + 2.5), 3 * this.s); v.addColorStop(0, 'rgba(255,226,160,.2)'); v.addColorStop(1, 'rgba(255,226,160,0)'); c.fillStyle = v; c.fillRect(this.sx(x - 3), this.sy(y + 2.75), 6 * this.s, 2.75 * this.s); } this.o(-.25, y - .25, d.rong + .5, .25, '#3a3f4a'); }
    this.o(-.25, 0, .25, d.tang * 3 - .25, '#3a3f4a'); this.o(d.rong, 0, .25, d.tang * 3 - .25, '#3a3f4a'); this.o(-.25, d.tang * 3 - .25, d.rong + .5, .25, '#3a3f4a');
    this.o(.25, 0, 1.1, 1.75, '#c9973f'); this.o(.37, 0, .86, 1.62, '#6a4b22'); this.chu('CỬA RA', .85, 1.9, 12, '#ffd98c');
    if (d.tang > 1) { for (let y = .15; y < 3.3; y += .3) this.o(R.thang - .35, y, .7, .07, '#aab2bd'); this.o(R.thang - .4, 0, .08, 3.5, '#8e97a3'); this.o(R.thang + .32, 0, .08, 3.5, '#8e97a3'); if (Math.abs(g.p.x - R.thang) < 1) this.chu(g.p.f ? 'S: xuống' : 'W: lên', R.thang, g.p.f * 3 + 1.9, 14); }
    const gan = g.gan(); for (const h of R.hop) { const y = h.f * 3, x = h.x, a = h.xong ? .45 : 1; c.globalAlpha = a;
      if (h.loai === 0) { this.o(x - .45, y, .9, 1.35, '#8a6a48', .03); for (const k of [.12, .52, .92]) this.o(x - .37, y + k, .74, .3, h.xong ? '#2c2620' : '#c8a878'); } else if (h.loai === 1) { this.o(x - .4, y, .8, 1.15, '#6d7d8c', .04); this.o(x - .02, y + .08, .04, 1, '#46525e'); this.o(x + .08, y + .5, .06, .16, '#d8dee4'); } else if (h.loai === 2) { this.o(x - .42, y, .84, .65, '#a47b4a', .04); this.o(x - .42, y + .28, .84, .08, '#6e5130'); } else if (h.loai === 3) { this.o(x - .45, y, .9, .95, '#434a57', .06); this.o(x - .2, y + .3, .4, .4, '#e8b84a', .2); } else if (h.nguoi) { if (!h.xong) this.nguoi(g, { x, f: h.f, face: g.p.x < x ? -1 : 1, w: 'tay', rl: 0, heal: 0, swing: 0, move: 0, step: 0 }, '#4f8fb8'); } else { this.o(x - .4, y, .8, .7, '#e0b43c', .05); this.o(x - .08, y + .15, .16, .4, '#3a2f10'); }
      c.globalAlpha = 1; if (h === gan && !h.xong) { this.chu(h.t > 0 ? (h.nguoi ? 'Đang cứu' : 'Đang lục') : h.nguoi ? 'Giữ E: cứu người' : h.hiem ? 'Giữ E: mở két hiếm' : h.quest ? 'Giữ E: đồ quest' : 'Giữ E', x, y + 1.72, 14); if (h.t > 0) this.thanh(x, y + 1.5, 1.2, h.t / h.can, '#ffd36b'); } }
    if (g.p.f === 0 && g.p.x < 1.8) this.chu('E: rút ra ngoài', 1.6, 2.2, 14); }

  /* phan de xuat (de-xuat.js): survivor o chot gac, qua axit, vung axit */
  dongDoi(g) { for (const s of g.sv) { this.nguoi(g, { x: s.x, f: 0, face: 1, w: s.w || 'tay', rl: s.rl, move: 0, step: 0, swing: 0, heal: 0 }, s.hurt > 0 ? '#ffffff' : '#4f8fb8'); this.thanh(s.x, 1.32, .8, s.hp / s.max, '#7fc4ef'); } }
  axit(g) { const c = this.c, s = this.s;
    for (const v of g.vung) { c.globalAlpha = Math.min(1, v.t) * .75; c.fillStyle = '#9ccc3c'; c.beginPath(); c.ellipse(this.sx(v.x), this.sy(.02), v.r * s, .16 * s, 0, 0, 7); c.fill(); } c.globalAlpha = 1;
    for (const a of g.axit) { const k = Math.min(1, a.t / a.T), y = .9 * (1 - k) + 13 * k * (1 - k); if (a.wall == null) { c.strokeStyle = `rgba(214,240,110,${.35 + .6 * k})`; c.lineWidth = 2.5; c.beginPath(); c.ellipse(this.sx(a.x), this.sy(0), a.r * s, .15 * s, 0, 0, 7); c.stroke(); }
      c.fillStyle = '#b9e34a'; c.beginPath(); c.arc(this.sx(a.x0 + (a.x - a.x0) * k), this.sy(y), .2 * s, 0, 7); c.fill(); c.fillStyle = '#eaffa0'; c.beginPath(); c.arc(this.sx(a.x0 + (a.x - a.x0) * k) - .05 * s, this.sy(y + .06), .07 * s, 0, 7); c.fill(); } }
  nguoi(g, p = g.p, ao = '#d07a3a') { const c = this.c, s = this.s, x = this.sx(p.x), y = this.sy(p.f * 3), f = p.face, b = p.move ? Math.sin(p.step * 13) : 0; c.save(); c.translate(x, y); c.scale(f * s, s);
    this.chan2(b * .2 * (p.move * f < 0 ? -1 : 1), '#2f3b52'); this.r(-.17, -.76, .34, .42, ao, .08); this.r(-.25, -.72, .13, .32, '#4d5b3f', .05); c.fillStyle = '#e9b98d'; c.beginPath(); c.arc(.02, -.88, .13, 0, 7); c.fill(); this.r(-.13, -1.03, .29, .1, '#3b2d25', .04);
    const w = p.w; c.save(); c.translate(.02, -.62);
    if (w === 'tay') { c.rotate(1.2); this.r(0, -.04, .3, .09, '#e9b98d', .04); }
    else if (w === 'knife' || w === 'axe') { c.rotate(p.swing > 0 ? -.9 + (1 - p.swing / .25) * 1.7 : -.15); this.r(0, -.04, .3, .09, '#e9b98d', .04); w === 'axe' ? (this.r(.26, -.03, .42, .05, '#8a6238'), this.r(.58, -.13, .13, .22, '#c5ccd4', .03)) : this.r(.28, -.04, .3, .06, '#d8dee4', .02); }
    else { if (p.rl > 0) c.rotate(.6); const d = { pistol: .22, shotgun: .52, smg: .38, rifle: .66 }[w]; this.r(0, -.04, .26, .09, '#e9b98d', .04); this.r(w === 'pistol' ? .22 : .05, -.08, d, .08, w === 'shotgun' ? '#6b4a2c' : '#20242b', .02); this.r(w === 'pistol' ? .22 : .12, -.04, .07, .13, '#20242b', .01); }
    c.restore(); c.restore();
    if (p.rl > 0) this.thanh(p.x, p.f * 3 + 1.2, .9, 1 - p.rl / g.P[p.w + '.reload'], '#ffe08a'); else if (p.heal > 0) this.thanh(p.x, p.f * 3 + 1.2, .9, 1 - p.heal / Math.max(.01, g.P['heal.time']), '#8be29a'); }
  r(x, y, w, h, m, r = 0) { const c = this.c; c.fillStyle = m; c.beginPath(); c.roundRect(x, y, w, h, r); c.fill(); }
  chan2(b, m) { const c = this.c; c.strokeStyle = m; c.lineWidth = .13; c.lineCap = 'round'; for (const k of [1, -1]) { c.beginPath(); c.moveTo(0, -.38); c.lineTo(b * k, -.06); c.stroke(); } }
  zom(z, g) { const c = this.c, k = to(z) ? 2 : 1, s = this.s * k, m = { W: ['#5d7a55', '#7fa06f'], R: ['#93483f', '#a9b06a'], T: ['#4c5470', '#7b8f7a'], S: ['#7c5a94', '#b9e34a'], B: ['#7a2c34', '#a88f78'] }[z.t]; z.ph += z.ngu || z.hold > 0 || g.ph === 'over' ? 0 : .016 * g.P[z.t + '.speed'] * 5 + .02; const b = Math.sin(z.ph * 1.6);
    c.save(); c.translate(this.sx(z.x), this.sy(z.f * 3)); if (z.ngu) { c.rotate(-z.face * Math.PI / 2 * .97); c.translate(0, -.05 * s); } c.scale(z.face * s, s); if (z.t === 'R') c.transform(1, 0, -.22, 1, 0, 0);
    const tr = z.hurt > 0; this.chan2(z.ngu ? 0 : b * .17, tr ? '#fff' : '#3b3a45'); this.r(-.18, -.75, to(z) ? .42 : .34, .42, tr ? '#fff' : m[0], .07); this.r(-.1, -.5, .1, .16, tr ? '#fff' : m[1], .02); c.fillStyle = tr ? '#fff' : m[1]; c.beginPath(); c.arc(.04, -.87, .135, 0, 7); c.fill(); c.fillStyle = '#ffdf6b'; c.fillRect(.08, -.91, .05, .045); const v = z.dang ? Math.sin(z.ph * 3) * .12 : b * .03; if (z.ngu) this.r(-.05, -.68, .1, .36, m[1], .04); else { this.r(.06, -.68 + v, .36, .09, tr ? '#fff' : m[1], .04); this.r(.02, -.58 - v, .34, .09, tr ? '#fff' : m[1], .04); } c.restore();
    const t = z.f * 3 + (z.ngu ? .5 : k * 1.1) + (z.t === 'B' ? .3 : 0); if (z.hp < z.max) this.thanh(z.x, t, k * .8, z.hp / z.max, '#e8604f'); if (z.ngu) this.chu('z z', z.x, t, 13, '#c8d2e6'); else if (z.hold > 0) this.chu('Bị giữ', z.x, t + .15, 12, '#ffd36b');
    else if (z.t === 'B') { const tt = { gong: 'Sắp húc!', huc: 'Húc!', choang: 'Choáng, bắn ngay', gao: 'Đang gồng' }[z.tt]; this.chu(`Boss · pha ${z.pha || 1}${tt ? ' · ' + tt : ''}`, z.x, t + .22, 14, tt ? '#ffd36b' : '#fff'); } }
  xac(x, f) { this.o(x - .5, f * 3, 1, .22, '#d07a3a', .1); this.o(x + .45, f * 3 + .02, .24, .24, '#e9b98d', .12); }
}
