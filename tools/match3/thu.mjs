// Kiem tra luat ban choi thu Match-3 RPG va cho may tu choi de xem do can bang.
// Dung: node tools/match3/thu.mjs [so van moi kieu, mac dinh 200] [khoa=gia tri ...]   vd: node tools/match3/thu.mjs 300 q0.hp=60 kiem.moi=2
import assert from 'node:assert/strict';
import { macDinh, QUAI, DA } from '../../choi-match3/du-lieu.js';
import { BanCo, Tran, ngauNhien } from '../../choi-match3/luat.js';

const P = macDinh(), VAN = +process.argv[2] || 200, DOI = process.argv.slice(3).map(x => x.split('='));

/* ----- luat ban co ----- */
const dat = s => { const b = new BanCo(s.length, ngauNhien(1)); b.o = s.map(h => [...h].map(l => b.da(+l))); return b; };
const khop = s => dat(s).timKhop().map(g => `${g.l}:${g.o.length}`).sort().join(' ');
assert.equal(khop(['0001', '1212', '2121', '1212']), '0:3', 'hang ngang');
assert.equal(khop(['0121', '0212', '0121', '1212']), '0:3', 'hang doc');
assert.equal(khop(['0000', '1212', '2121', '1212']), '0:4', 'bon vien la mot nhom');
assert.equal(khop(['0001', '0212', '0121', '1212']), '0:5', 'chu L gop thanh mot nhom 5');
assert.equal(khop(['0001', '1112', '2221', '1212']), '0:3 1:3 2:3', 'ba nhom khac loai');
assert.equal(khop(['0121', '1212', '2121', '1210']), '', 'khong co gi');
for (let s = 1; s <= 1500; s++) {
  const b = new BanCo(8, ngauNhien(s));
  assert.equal(b.timKhop().length, 0, 'ban moi khong co san bo ba'); assert.ok(b.nuocDi().length, 'ban moi luon co nuoc di');
  if (s <= 60) for (let h = 0; h < 8; h++) for (let c = 0; c < 7; c++) { const m = [[h, c], [h, c + 1]]; b.hoan(...m); const co = b.timKhop().length > 0; b.hoan(...m); assert.equal(b.coKhop(...m), co, 'cach xem nhanh phai giong tim khop ca ban'); }
  const [x, y] = b.nuocDi()[0]; b.hoan(x, y); const k = b.timKhop(); assert.ok(k.length, 'nuoc di hop le phai tao ra khop');
  const xoa = k.flatMap(g => g.o), da = b.roi(xoa), ds = b.o.flat();
  assert.ok(ds.every(Boolean) && new Set(ds.map(d => d.id)).size === 64, 'roi xong ban day, khong trung vien');
  assert.equal(da.filter(d => d.moi).length, xoa.length, 'xoa bao nhieu vien thi dien bay nhieu'); assert.ok(da.every(d => d.den > d.tu), 'da chi roi xuong');
  const truoc = b.o.flat().map(d => d.id).sort().join(); b.xao(); assert.equal(b.o.flat().map(d => d.id).sort().join(), truoc, 'xao giu nguyen cac vien'); assert.ok(!b.timKhop().length && b.nuocDi().length);
}
{ // nuoc doi khong khop thi tra ve nhu cu va khong mat luot
  const t = new Tran(P, { seed: 3 }), co = new Set(t.ban.nuocDi().map(String)), cu = JSON.stringify(t.ban.o); let sai;
  for (let h = 0; h < 8 && !sai; h++) for (let c = 0; c < 7; c++) if (!co.has(String([[h, c], [h, c + 1]]))) { sai = [[h, c], [h, c + 1]]; break; }
  assert.deepEqual([...t.di(...sai)].map(x => x.p), ['doi', 'tra']); assert.equal(JSON.stringify(t.ban.o), cu); assert.equal(t.tk.luot, 0); assert.equal(t.quai.dem, P['q0.moi']);
}
{ // giap do truoc, mau tru phan con lai; khong du mana thi chieu khong chay
  const t = new Tran(P, { seed: 5 }); t.nc.giap = 4; t.quai.dem = 1; const [e] = t.luotQuai(); assert.deepEqual([e.chan, e.mat, t.nc.giap, t.nc.hp], [4, P['q0.st'] - 4, 0, P['nc.hp'] - P['q0.st'] + 4]);
  assert.equal([...t.dung('chem')].length, 0); t.nc.mana = 30; [...t.dung('chem')]; assert.equal(t.quai.hp, P['q0.hp'] - P['chem.st']); [...t.dung('no', [0, 0])]; assert.equal(t.ban.timKhop().length, 0);
  const l = structuredClone(t.luu), u = new Tran(P, { seed: 9, luu: l }); assert.deepEqual(u.nc.vang, t.nc.vang); u.nc.vang += 5; assert.equal(l.nc.vang, t.nc.vang, 'ban luu khong dinh vao van dang choi');
}
console.log('Luat choi: dat');

/* ----- may tu choi ----- */
for (const [k, v] of DOI) { assert.ok(k in P && Number.isFinite(+v), `khong co so lieu ${k}`); P[k] = +v; }
const DIEM = { kiem: 3, khien: 1.6, thuoc: 1.6, mana: 1.8, vang: 1 };
function chon(t, kieu, r) { // ngau: di bua. thuong: nhin 6 nuoc, chon nuoc tot nhat. gioi: nhin het moi nuoc
  const ds = t.ban.nuocDi(); if (kieu === 'ngau') return ds[Math.floor(r() * ds.length)];
  const xem = kieu === 'gioi' ? ds : Array.from({ length: 6 }, () => ds[Math.floor(r() * ds.length)]), yeu = 1 - t.nc.hp / t.nc.max; let tot, max = -1;
  for (const m of xem) { t.ban.hoan(...m); let d = 0; for (const g of t.ban.timKhop()) { const ma = DA[g.l].ma; d += g.o.length * (DIEM[ma] + (ma === 'thuoc' ? yeu * 3 : ma === 'khien' ? (t.quai.dem === 1 ? 1.5 : 0) : 0)) + (g.o.length >= P['ban.them'] ? 7 : 0); } t.ban.hoan(...m); if (d > max) { max = d; tot = m; } }
  return tot;
}
function van(kieu, seed) {
  const t = new Tran(P, { seed }), r = ngauNhien(seed * 7 + 1), man = [];
  for (;;) {
    let l0 = t.tk.luot;
    while (!t.quaMan && !t.thua) {
      if (kieu !== 'ngau' || r() < .5) { if (t.nc.hp < t.nc.max * .5 && t.nc.mana >= P['hoi.mana']) [...t.dung('hoi')]; else if (t.nc.mana >= P['chem.mana'] * (t.nc.hp > t.nc.max * .6 ? 1 : 2)) [...t.dung('chem')]; if (t.quaMan) break; }
      [...t.di(...chon(t, kieu, r))]; if (t.tk.luot > 2000) throw new Error('van khong ket thuc');
    }
    man.push(t.tk.luot - l0); if (t.thua || t.manCuoi) return { man, thang: !t.thua, luot: t.tk.luot, combo: t.tk.combo };
    t.nghi(); for (const m of ['kiem', 'hp', 'kiem', 'khien']) if (t.nc.vang >= t.gia()) t.mua(kieu === 'ngau' ? ['kiem', 'hp', 'khien'][Math.floor(r() * 3)] : m); t.sangMan();
  }
}
for (const [kieu, ten] of [['ngau', 'Đi bừa'], ['thuong', 'Người chơi thường'], ['gioi', 'Tính kỹ từng nước']]) {
  const ds = Array.from({ length: VAN }, (_, i) => van(kieu, i + 1)), tb = a => a.length ? (a.reduce((x, y) => x + y, 0) / a.length).toFixed(1) : '-';
  console.log(`${ten.padEnd(20)} thắng cả 5 màn ${String(Math.round(ds.filter(d => d.thang).length / VAN * 100)).padStart(3)}% | qua từng màn ${QUAI.map((_, i) => Math.round(ds.filter(d => d.man.length > i + 1 || (d.man.length === i + 1 && d.thang)).length / VAN * 100) + '%').join(' ')} | lượt mỗi màn ${QUAI.map((_, i) => tb(ds.filter(d => d.man.length > i).map(d => d.man[i]))).join(' ')} | combo dài nhất TB ${tb(ds.map(d => d.combo))}`);
}
