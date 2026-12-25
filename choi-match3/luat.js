// Luat choi Match-3 RPG, khong dung toi trinh duyet: giao dien (game.js) va may tu choi (tools/match3/thu.mjs) dung chung.
// Moi luot la mot generator: moi lan yield la mot buoc cua vong lap (doi, tim, xoa, roi, quai) de giao dien ve hoac dung lai tung buoc.
import { DA, QUAI } from './du-lieu.js';

export const ngauNhien = seed => () => { // mulberry32: cung seed thi ra cung ban co
  let t = seed += 0x6D2B79F5; t = Math.imul(t ^ t >>> 15, t | 1); t ^= t + Math.imul(t ^ t >>> 7, t | 61); return ((t ^ t >>> 14) >>> 0) / 4294967296;
};
export const ke = (a, b) => Math.abs(a[0] - b[0]) + Math.abs(a[1] - b[1]) === 1;

export class BanCo {
  constructor(n, r) { this.n = n; this.r = r; this.so = 0; this.taoMoi(); }
  da(l = Math.floor(this.r() * DA.length)) { return { id: ++this.so, l }; }
  taoMoi() { // khong co san bo ba, va luon co it nhat mot nuoc di
    do {
      this.o = [];
      for (let h = 0; h < this.n; h++) { this.o.push([]); for (let c = 0; c < this.n; c++) { let x; do x = this.da(); while (this.hong(h, c, x.l)); this.o[h].push(x); } }
    } while (!this.nuocDi().length);
  }
  hoan([h1, c1], [h2, c2]) { const o = this.o; [o[h1][c1], o[h2][c2]] = [o[h2][c2], o[h1][c1]]; }
  timKhop() { // [{ l, o: [[h, c], ...] }], hai day cung loai co chung o thi gop thanh mot nhom (chu L, chu T)
    const n = this.n, day = [];
    for (const doc of [false, true]) for (let i = 0; i < n; i++) for (let j = 0; j < n;) {
      const at = k => doc ? [k, i] : [i, k], l = this.o[at(j)[0]][at(j)[1]].l; let k = j + 1;
      while (k < n && this.o[at(k)[0]][at(k)[1]].l === l) k++;
      if (k - j >= 3) day.push({ l, o: Array.from({ length: k - j }, (_, x) => at(j + x)) });
      j = k;
    }
    const nhom = [];
    for (const d of day) {
      const co = new Set(d.o.map(String)), cham = nhom.filter(g => g.o.some(x => co.has(String(x))));
      const g = { l: d.l, o: [...d.o] };
      for (const x of cham) { g.o.push(...x.o); nhom.splice(nhom.indexOf(x), 1); }
      g.o = [...new Map(g.o.map(x => [String(x), x])).values()]; nhom.push(g);
    }
    return nhom;
  }
  thuoc3([h, c]) { // o nay co nam trong day ngang hay doc tu 3 vien khong
    const o = this.o, l = o[h][c].l, dem = (dh, dc) => { let k = 0; while (o[h + dh * (k + 1)]?.[c + dc * (k + 1)]?.l === l) k++; return k; };
    return dem(0, 1) + dem(0, -1) >= 2 || dem(1, 0) + dem(-1, 0) >= 2;
  }
  coKhop(a, b) { this.hoan(a, b); const k = this.thuoc3(a) || this.thuoc3(b); this.hoan(a, b); return k; }
  nuocDi() { const ra = []; for (let h = 0; h < this.n; h++) for (let c = 0; c < this.n; c++) for (const b of [[h, c + 1], [h + 1, c]]) if (b[0] < this.n && b[1] < this.n && this.coKhop([h, c], b)) ra.push([[h, c], b]); return ra; }
  roi(xoa) { // xoa cac o, da phia tren roi xuong, dien da moi. Tra ve quang duong cua tung vien de ve
    const ra = [], n = this.n; for (const [h, c] of xoa) this.o[h][c] = null;
    for (let c = 0; c < n; c++) {
      let g = n - 1;
      for (let h = n - 1; h >= 0; h--) { const x = this.o[h][c]; if (!x) continue; if (h !== g) { this.o[g][c] = x; this.o[h][c] = null; ra.push({ x, c, tu: h, den: g }); } g--; }
      for (let h = g; h >= 0; h--) { const x = this.da(); this.o[h][c] = x; ra.push({ x, c, tu: h - g - 1, den: h, moi: true }); }
    }
    return ra;
  }
  hong(h, c, l) { const o = this.o; return (c > 1 && o[h][c - 1].l === l && o[h][c - 2].l === l) || (h > 1 && o[h - 1][c].l === l && o[h - 2][c].l === l); } // dat da loai l vao day co thanh bo ba khong
  xao() { // het nuoc di: tron lai chinh nhung vien dang co, dat tung vien sao cho khong thanh bo ba. Xui mai khong duoc thi tao ban moi
    const goc = this.o.flat();
    for (let lan = 0; lan < 200; lan++) {
      const ds = [...goc]; for (let i = ds.length - 1; i > 0; i--) { const j = Math.floor(this.r() * (i + 1)); [ds[i], ds[j]] = [ds[j], ds[i]]; }
      this.o = []; let duoc = true;
      for (let h = 0; h < this.n && duoc; h++) { this.o.push([]); for (let c = 0; c < this.n; c++) { const i = ds.findIndex(x => !this.hong(h, c, x.l)); if (i < 0) { duoc = false; break; } this.o[h].push(ds.splice(i, 1)[0]); } }
      if (duoc && this.nuocDi().length) return;
    }
    this.taoMoi();
  }
}

export class Tran {
  constructor(P, { seed = 1, luu } = {}) {
    this.P = P; this.r = ngauNhien(seed);
    this.nc = { hp: P['nc.hp'], max: P['nc.hp'], giap: 0, mana: 0, vang: 0, mua: { kiem: 0, khien: 0, hp: 0 } };
    this.tk = { luot: 0, combo: 0, st: 0, mat: 0 }; this.man = 0;
    if (luu) { this.man = luu.man; Object.assign(this.nc, structuredClone(luu.nc)); Object.assign(this.tk, luu.tk); }
    this.vaoMan();
  }
  get luu() { return { man: this.man, nc: structuredClone(this.nc), tk: { ...this.tk } }; }
  so(k) { return this.P[`q${this.man}.${k}`]; }
  vaoMan() { this.ban = new BanCo(this.P['ban.co'], this.r); this.quai = { hp: this.so('hp'), max: this.so('hp'), dem: this.so('moi'), don: 0 }; this.nc.giap = 0; }
  get quaMan() { return this.quai.hp <= 0; }
  get thua() { return this.nc.hp <= 0; }
  get donToi() { const m = this.so('manh'), manh = m > 0 && (this.quai.don + 1) % m === 0; return { manh, st: this.so('st') * (manh ? 2 : 1) }; }
  moi(ma) { return this.P[ma + '.moi'] + (this.nc.mua[ma] || 0) * (this.P['cua.' + ma] || 0); }

  tacDung(l, n, he = 1) { // n vien da loai l vua vo. he = he so combo
    const ma = DA[l].ma, v = Math.round(n * this.moi(ma) * he), a = this.nc;
    if (ma === 'kiem') this.trung(v);
    if (ma === 'khien') a.giap = Math.min(this.P['giap.max'], a.giap + v);
    if (ma === 'thuoc') a.hp = Math.min(a.max, a.hp + v);
    if (ma === 'mana') a.mana = Math.min(this.P['mana.max'], a.mana + v);
    if (ma === 'vang') a.vang += v;
    return { ma, v };
  }
  trung(v) { this.tk.st += Math.min(v, this.quai.hp); this.quai.hp = Math.max(0, this.quai.hp - v); }

  *giai(combo = 0) { // lap: tim khop -> xoa -> roi, cho toi khi khong con khop
    let them = false;
    for (let nhom; (nhom = this.ban.timKhop()).length;) {
      combo++; this.tk.combo = Math.max(this.tk.combo, combo);
      const moi = !them && nhom.some(g => g.o.length >= this.P['ban.them']); them ||= moi;
      yield { p: 'tim', nhom, combo };
      const tac = nhom.map(g => ({ ...this.tacDung(g.l, g.o.length, 1 + (combo - 1) * this.P['ban.combo'] / 100), o: g.o }));
      yield { p: 'xoa', o: nhom.flatMap(g => g.o), tac, combo, them: moi };
      yield { p: 'roi', da: this.ban.roi(nhom.flatMap(g => g.o)) };
    }
    return them;
  }
  *di(a, b) { // mot luot cua nguoi choi
    this.ban.hoan(a, b); yield { p: 'doi', a, b };
    if (!this.ban.timKhop().length) { this.ban.hoan(a, b); yield { p: 'tra', a, b }; return; }
    this.tk.luot++;
    const them = yield* this.giai();
    if (!this.quaMan && !them) yield* this.luotQuai();
    yield* this.ketLuot();
  }
  *dung(ma, o) { // chieu ton mana, khong mat luot. Tra ve false neu chua du mana
    if (this.nc.mana < this.P[ma + '.mana']) return false;
    this.nc.mana -= this.P[ma + '.mana'];
    if (ma === 'chem') { const v = this.P['chem.st']; this.trung(v); yield { p: 'chieu', ma, tac: [{ ma: 'kiem', v }] }; }
    if (ma === 'hoi') { const v = this.P['hoi.hp']; this.nc.hp = Math.min(this.nc.max, this.nc.hp + v); yield { p: 'chieu', ma, tac: [{ ma: 'thuoc', v }] }; }
    if (ma === 'no') {
      const ds = []; for (let h = o[0] - 1; h <= o[0] + 1; h++) for (let c = o[1] - 1; c <= o[1] + 1; c++) if (h >= 0 && c >= 0 && h < this.ban.n && c < this.ban.n) ds.push([h, c]);
      const theo = {}; for (const x of ds) (theo[this.ban.o[x[0]][x[1]].l] ||= []).push(x);
      yield { p: 'chieu', ma, tac: [], o: ds };
      yield { p: 'xoa', o: ds, tac: Object.entries(theo).map(([l, x]) => ({ ...this.tacDung(+l, x.length), o: x })), combo: 1 };
      yield { p: 'roi', da: this.ban.roi(ds) };
      yield* this.giai(1);
    }
    yield* this.ketLuot();
    return true;
  }
  *luotQuai() {
    const q = this.quai, a = this.nc; q.dem--;
    if (q.dem > 0) { yield { p: 'quai', dem: q.dem }; return; }
    const { st, manh } = this.donToi, chan = Math.min(a.giap, st), mat = Math.min(a.hp, st - chan);
    a.giap -= chan; a.hp -= mat; this.tk.mat += mat; q.don++; q.dem = this.so('moi');
    yield { p: 'quai', danh: true, st, chan, mat, manh };
  }
  *ketLuot() {
    if (this.quaMan) return void (yield { p: 'thang' });
    if (this.thua) return void (yield { p: 'thua' });
    if (!this.ban.nuocDi().length) { this.ban.xao(); yield { p: 'xao' }; }
  }

  gia() { return this.P['cua.gia'] + Object.values(this.nc.mua).reduce((x, y) => x + y, 0) * this.P['cua.tang']; }
  mua(ma) { const g = this.gia(), a = this.nc; if (a.vang < g) return false; a.vang -= g; a.mua[ma]++; if (ma === 'hp') { a.max += this.P['cua.hp']; a.hp += this.P['cua.hp']; } return true; }
  nghi() { const a = this.nc, cu = a.hp; a.hp = Math.min(a.max, a.hp + Math.round(a.max * this.P['nghi.hoi'] / 100)); return a.hp - cu; }
  get manCuoi() { return this.man === QUAI.length - 1; }
  sangMan() { this.man++; this.vaoMan(); }
}
