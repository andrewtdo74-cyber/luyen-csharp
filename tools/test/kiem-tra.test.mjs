// Kiem tra chon de, cham diem va cach an khop voi ke hoach ngay. Chay: node --test tools/test/kiem-tra.test.mjs
import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
await import('../../ke-hoach.js'); await import('../../kiem-tra.js');
const KH = globalThis.KeHoach, KT = globalThis.KiemTra;
const doc = f => JSON.parse(readFileSync(new URL('../../data/' + f, import.meta.url), 'utf8'));
const D = { ...doc('lessons.json'), kiemTra: doc('kiem-tra.json'), custom: [] };
const EX = {}; for (const t of D.drills) t.vals.forEach((_, k) => { EX[`${t.id}.${k + 1}`] = { ...t, id: `${t.id}.${k + 1}`, tpl: t.id }; });
const r = Math.random, shuffle = (a, r) => { a = a.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(r() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
const trong = () => ({ lessons: {}, ex: {}, lt: {}, log: {}, days: {}, unlocked: [], tests: {} });
const so = (out, exp) => out === 'dung' ? { ok: true } : { ok: false, near: out === 'gan', line: 0, exp, act: out };
const lamBai = (S, n, { q = () => 0, c = () => 'dung' } = {}, date = '2026-12-20') => {
  const de = KT.chonDe(S, D, EX, n, r, shuffle);
  const a = { n, started: Date.now() + Math.random(), date, submitted: true, ...de, ans: Object.fromEntries(de.quiz.map(id => [id, q(id)])), txt: {}, out: Object.fromEntries(de.code.map(id => [id, c(id)])) };
  KT.cham(a, EX, so); (S.tests['L' + n] ||= { attempts: [] }).attempts.push(a); return a;
};

test('moi level: du cau, du bai code, moi bai hoc deu co; lan hai khong trung cau va mau', () => {
  for (const L of D.levels.filter(L => L.n)) for (let i = 0; i < 20; i++) {
    const S = trong(), a = lamBai(S, L.n), b = lamBai(S, L.n);
    assert.equal(a.quiz.length, L.lessons.length > 2 ? L.lessons.length * 2 : 6, `L${L.n}`);
    assert.equal(a.code.length, Math.max(3, L.lessons.length), `L${L.n}`);
    assert.deepEqual(Object.keys(a.bai), L.lessons);
    assert.ok(L.lessons.every(l => a.bai[l].c != null), `L${L.n} thieu bai code`);
    assert.ok(a.code.every(id => EX[id].pasteCheck));
    assert.equal(a.quiz.filter(x => b.quiz.includes(x)).length, 0, `L${L.n} trung cau`);
    const ta = a.code.filter(id => !EX[id].mix).map(id => EX[id].tpl); assert.equal(b.code.filter(id => ta.includes(EX[id].tpl)).length, 0, `L${L.n} trung mau`);
  }
});
test('cham: dung het 100, sai het 0, gan dung nua diem, diem cao ma khong co code dung thi khong dat', () => {
  let a = lamBai(trong(), 5); assert.equal(a.score, 100); assert.ok(a.passed); assert.deepEqual(a.yeu, []);
  a = lamBai(trong(), 5, { q: () => 2, c: () => '' }); assert.equal(a.score, 0); assert.ok(!a.passed); assert.deepEqual(a.yeu, ['t5a', 't5b']); assert.deepEqual(a.lech, {});
  a = lamBai(trong(), 5, { c: () => 'gan' }); assert.equal(a.score, 70); assert.ok(!a.passed);
  a = lamBai(trong(), 5, { c: id => EX[id].lesson === 't5b' && !EX[id].mix ? 'sai' : 'dung' }); assert.equal(a.score, 80); assert.ok(a.passed); assert.deepEqual(a.yeu, ['t5b']);
  assert.match(KT.vi(a.bai.t5b), /chưa tự viết ra đúng/);
});
test('dat bai kiem tra thay dieu kien ti le sai', () => {
  const S = trong(); for (const e of D.exercises.filter(e => e.level === 5 && e.part === 'homework').slice(0, 4)) S.ex[e.id] = { status: 'done', mode: 'helped', lastDone: '2026-12-01' };
  assert.equal(KH.tiLeSai(S, D, 5).ok, false);
  lamBai(S, 5, { c: () => 'sai' }); assert.equal(KH.tiLeSai(S, D, 5).ok, false);
  lamBai(S, 5); assert.equal(KH.tiLeSai(S, D, 5).ok, true);
});
test('bai hoc chua chac duoc uu tien 3 ngay, khong giao lai bai da ra trong kiem tra', () => {
  const S = trong(); for (const l of D.lessons.filter(l => l.level <= 5)) S.lessons[l.id] = '2026-12-01'; S.unlocked = [1, 2, 3, 4, 5];
  const a = lamBai(S, 5, { c: id => EX[id].lesson === 't5a' ? 'sai' : 'dung' }, '2026-12-19');
  assert.deepEqual(a.yeu, ['t5a']);
  for (const d of ['2026-12-20', '2026-12-22']) {
    assert.deepEqual(KH.phanTich(S, D, d).weakLessons, ['t5a']);
    const P = KH.lapKeHoach(S, D, d).plan; assert.ok(P.some(x => x.why.includes('kiểm tra Level 5')), JSON.stringify(P)); assert.ok(!P.some(x => a.code.includes(x.id)));
  }
  assert.deepEqual(KH.phanTich(S, D, '2026-12-23').weakLessons, []);
});
