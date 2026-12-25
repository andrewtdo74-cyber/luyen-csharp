// Sinh data/match3.json cho trang "Du an lop" (#u-match3) tu viec.txt, thiet-ke.md, de-bai.md va so lieu cua ban choi thu.
// Dung: node tools/match3/build.mjs
import { readFileSync, writeFileSync } from 'node:fs';
import { DA, QUAI, NHOM, macDinh } from '../../choi-match3/du-lieu.js';

const doc = p => readFileSync(new URL(p, import.meta.url), 'utf8');
const LICH = JSON.parse(doc('../../data/lich-unity.json')), BAI = new Set(JSON.parse(doc('../../data/lessons.json')).lessons.map(l => l.id)), UNITY = JSON.parse(doc('../../data/unity-lessons.json'));
const loi = (dong, s) => { throw new Error(`viec.txt dong ${dong}: ${s}`); };

const moc = [];
doc('viec.txt').split('\n').forEach((l, i) => {
  l = l.trim(); if (!l || l.startsWith('#')) return;
  if (l.startsWith('==')) { const [id, ten, y] = l.slice(2).split('|').map(x => x.trim()); moc.push({ id, ten, y, viec: [] }); return; }
  const ds = moc.at(-1)?.viec; if (!ds) loi(i + 1, 'viec nam ngoai giai doan');
  if (l.startsWith('>')) { if (!ds.length) loi(i + 1, 'goi y nam truoc viec dau tien'); ds.at(-1).goi_y.push(l.slice(1).trim()); return; }
  const o = l.split('|').map(x => x.trim()); if (o.length !== 6) loi(i + 1, `can 6 cot, dang co ${o.length}`);
  const [id, buoi, loai, cs, ten, xong] = o, on = cs === '-' ? [] : cs.split(',').map(x => x.trim());
  if (!/^[a-z0-9-]+$/.test(id) || moc.some(m => m.viec.some(v => v.id === id))) loi(i + 1, `ma viec sai hoac trung: ${id}`);
  if (!LICH.buoi.some(b => b.buoi === +buoi)) loi(i + 1, `khong co buoi ${buoi}`);
  if (!['can', 'doan', 'them'].includes(loai)) loi(i + 1, `loai la ${loai}`);
  for (const b of on) if (!BAI.has(b) && !(b.startsWith('on') && UNITY['u' + b.slice(2)]?.onc)) loi(i + 1, `khong co bai C# ${b}`);
  ds.push({ id, buoi: +buoi, loai, cs: on, ten, xong, goi_y: [] });
});

const P = macDinh(), hang = r => `| ${r.join(' | ')} |`, bang = (dau, ds) => [hang(dau), hang(dau.map(() => '---')), ...ds.map(hang)].join('\n');
const BANG = {
  hinh: doc('vong-lap.svg').trim(),
  da: bang(['Đá', 'Tác dụng', 'Mỗi viên'], DA.map(d => [d.ten, d.tac[0].toUpperCase() + d.tac.slice(1), { kiem: `${P['kiem.moi']} sát thương`, khien: `${P['khien.moi']} giáp`, thuoc: `${P['thuoc.moi']} máu`, mana: `${P['mana.moi']} mana`, vang: `${P['vang.moi']} vàng` }[d.ma]])),
  quai: bang(['Màn', 'Quái', 'Máu', 'Sát thương', 'Đánh sau mỗi'], QUAI.map((q, i) => [i + 1, q.ten, P[`q${i}.hp`], P[`q${i}.st`] + (P[`q${i}.manh`] ? `, đòn thứ ${P[`q${i}.manh`]} gấp đôi` : ''), `${P[`q${i}.moi`]} lượt`])),
  khac: bang(['Số liệu', 'Giá trị'], NHOM.filter(([n]) => n !== 'Quái').flatMap(([, r]) => r.filter(([k]) => !/^(kiem|khien|thuoc|mana|vang)\.moi$/.test(k)).map(([, t, v]) => [t, v]))),
};
const md = p => doc(p).replace(/^<!--[\s\S]*?-->\n/, '').replace(/^\{\{(\w+)\}\}$/gm, (_, k) => BANG[k] || loi(0, `khong co bang ${k}`)).trim();
const phan = s => s.split(/^## /m).slice(1).map(p => { const [t, ...b] = p.split('\n'); return { ten: t.trim(), md: b.join('\n').trim() }; });

const o = { ten: LICH.du_an_cuoi_khoa, co_de: false, moc, thiet_ke: phan(md('thiet-ke.md')), de_bai: phan(md('de-bai.md')) };
writeFileSync(new URL('../../data/match3.json', import.meta.url), JSON.stringify(o, null, 1));
const v = moc.flatMap(m => m.viec), n = l => v.filter(x => x.loai === l).length;
console.log(`${moc.length} giai doan, ${v.length} viec (${n('can')} phai co, ${n('doan')} tuy de, ${n('them')} lam them)`);
const theo = {}; for (const x of v) (theo[x.buoi] ||= []).push(x.id); console.log(Object.entries(theo).map(([b, d]) => `B${b}: ${d.length}`).join('  '));
