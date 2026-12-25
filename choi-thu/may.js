// May tu choi mot dem, dung cho tools/game_unity/de_xuat.mjs va nut "Xem may choi". Khong biet truoc gi: chi thay zombie, qua axit va vung axit.
import { X } from './mo-phong.js';
export const NGUOI = { tb: { ten: 'Trung bình', ban: .6, ne: .5 }, kha: { ten: 'Khá', ban: .75, ne: .85 } }; // ban: phan toc do ban toi da (theo GDD); ne: ti le qua axit kip ne (gia dinh)
export class May {
  constructor(g, kieu = 'tb', tietKiem = false) { this.g = g; this.tk = tietKiem; /* tiet kiem dan: wall con khoe ma chi co 1-2 con dung sat wall thi ra chem */ this.k = { ...NGUOI[kieu] }; this.k.ban *= .85 + g.r() * .3; /* moi dem tay nghe lech toi da 15% */ this.nghi = 0; this.thay = {}; g.p.x = 2; }
  // tra ve inp cho Game.buoc
  buoc(dt) {
    const g = this.g, P = g.P, p = g.p, xa = X.wall[1] + P['night.sight']; this.nghi -= dt;
    let sat = null; for (const z of g.zs) if (z.hp > 0 && z.x < xa && (!sat || Math.abs(z.x - p.x) < Math.abs(sat.x - p.x))) sat = z;
    this.chonSung(sat);
    if (p.hp < 50 && !(p.heal > 0) && !(sat && Math.abs(sat.x - p.x) < 2)) g.thuoc();
    const ban = !!sat && this.nghi <= 0 && p.cd <= 0 && p.rl <= 0; if (ban) this.nghi = 1 / P[p.w + '.rate'] / this.k.ban;
    const veXe = g.no && g.keo >= 1; // rao da mo: bo base, chay ve xe
    return { dx: veXe ? (Math.abs(p.x - X.xe) > .5 ? Math.sign(X.xe - p.x) : 0) : this.ne(), e: veXe, dy: 0, face: sat ? Math.sign(sat.x - p.x) || 1 : 1, nhan: ban, ban };
  }
  chonSung(sat) { const g = this.g, p = g.p, P = g.P, co = w => g.vk.includes(w) && (p.mag[w] || 0) + g.stock[w === 'shotgun' ? 'shell' : 'a9'] > 0; if (p.rl > 0) return;
    const d = sat ? Math.abs(sat.x - p.x) : 99, gan = d < 7.5; g.doiVk(co('shotgun') && (gan || !co('pistol')) ? 'shotgun' : co('pistol') ? 'pistol' : g.vk.includes('axe') ? 'axe' : 'knife');
    const w = g.walls[1] || g.walls[0], x0 = X.wall[g.walls[1] ? 1 : 0], o = this.tk && w && w.hp > w.max / 2 ? g.zs.filter(z => z.hp > 0 && z.x > x0 && z.x < x0 + 2.5) : [], chem = o.length > 0 && o.length <= 2 && !g.zs.some(z => z.x > 0 && z.x < x0);
    this.xap = chem || (!co('pistol') && !co('shotgun')); if (chem && d < P['melee.range']) g.doiVk(g.vk.includes('axe') ? 'axe' : 'knife'); }
  ne() { const g = this.g, p = g.p, phai = (g.walls[0] ? X.wall[0] : g.walls[1] ? X.wall[1] : 6) - 1, trai = X.left + 1;
    const nguy = [...(g.axit || []).filter(a => a.wall == null && (this.thay[a.id] ??= g.r() < this.k.ne) && a.T - a.t < .8).map(a => [a.x, a.r + .3]), ...(g.vung || []).filter(v => (this.thay['v' + v.id] ??= g.r() < this.k.ne + .1)).map(v => [v.x, v.r + .3])];
    const dinh = x => nguy.some(([a, r]) => Math.abs(a - x) < r);
    if (!dinh(p.x)) { const nha = !g.walls[0] && !g.walls[1] && g.sv?.length ? 2.8 : this.xap ? phai + .4 : 2; /* wall sap ma con dong doi thi dung ngay sau ho */ return Math.abs(p.x - nha) > .4 && !dinh(p.x + Math.sign(nha - p.x) * .5) && !nguy.length ? Math.sign(nha - p.x) : 0; }
    let tot = null; for (let x = trai; x <= phai; x += .25) if (!dinh(x) && (tot == null || Math.abs(x - p.x) < Math.abs(tot - p.x))) tot = x; return tot == null ? 0 : Math.sign(tot - p.x); }
}
