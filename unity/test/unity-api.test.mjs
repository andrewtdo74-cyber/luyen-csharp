// node --test unity/test/unity-api.test.mjs   (can npm install truoc)
import test from 'node:test';
import assert from 'node:assert/strict';
import { xem, docGoi, gop } from '../../api/unity.js';

const T = Date.parse('2026-12-25T04:00:00Z'); // 11 gio sang 25/12 o Viet Nam, sau buoi 2, truoc buoi 3
const goi = o => docGoi({ may: 'abc123def456', lo: 1, ...o });
const loi = (k, n = 1, t = T) => ({ k, loi: 'x', o: 'Assets/A.cs:1', ma: 'CS1002', n, d: '2026-12-25', t });

test('viec ke tiep: da hoc toi len truoc', () => {
  assert.equal(xem({}, T).viec[0].id, 'tao-project');
  const v = xem({ lt: { ugame: { done: { 'tao-project': 'x', 'di-chuyen': 'x' } } } }, T);
  assert.deepEqual([v.viec[0].id, v.viec[0].daHoc, v.xong], ['mau', false, 2]);
  assert.equal(v.buoiToi.buoi, 3);
});
test('gui lai cung goi thi khong cong doi, khong ghi', () => {
  const st = {}, g = goi({ gio: [{ d: '2026-12-25', s: 600 }], loi: [loi('aaaa', 2)] });
  assert.equal(gop(st, g, T), true); assert.equal(gop(st, g, T), false);
  assert.equal(st.lt.uedit.tg['2026-12-25'], 600); assert.equal(st.lt.uedit.loi[0].n, 2);
});
test('hai may cong gio, loi trung thi cong so lan', () => {
  const st = {};
  gop(st, goi({ gio: [{ d: '2026-12-25', s: 600 }], loi: [loi('aaaa')] }), T);
  gop(st, goi({ may: 'zzz123def456', gio: [{ d: '2026-12-25', s: 60 }], loi: [loi('aaaa', 3, T + 5)] }), T + 9);
  assert.equal(st.lt.uedit.tg['2026-12-25'], 660); assert.equal(st.lt.uedit.loi.length, 1); assert.equal(st.lt.uedit.loi[0].n, 4);
});
test('tick viec thi danh dau ca bai tap lien ket, giu nguyen phan con lai', () => {
  const st = { ex: { a: { status: 'done' } }, lt: { u02: { sec: 0, dsec: {}, note: 'ghi chu' } }, _mt: { 'lt.u02': T + 100 } };
  gop(st, goi({ xong: ['di-chuyen', 'khong-co'] }), T);
  assert.equal(st.lt.ugame.done['di-chuyen'], '2026-12-25'); assert.equal(st.lt.u02.done['g-player-di'], '2026-12-25');
  assert.equal(st.lt.u02.note, 'ghi chu'); assert.equal(st._mt['lt.u02'], T + 101); assert.deepEqual(st.ex, { a: { status: 'done' } });
});
test('loai goi sai dang', () => {
  assert.equal(docGoi({ may: '../x', lo: 1 }), null); assert.equal(docGoi(null), null); assert.equal(docGoi({ may: 'abc123def456', lo: 0 }), null);
  const g = goi({ loi: [loi('<script>'), loi('aaaa')], gio: [{ d: 'x', s: 1 }, { d: '2026-12-25', s: 1e9 }] });
  assert.equal(g.loi.length, 1); assert.deepEqual(g.gio, [{ d: '2026-12-25', s: 86400 }]);
});
