// node --test unity/test/nhat-ky-api.test.mjs   (can npm install truoc)
import test from 'node:test';
import assert from 'node:assert/strict';
import { loc } from '../../api/nhat-ky.js';
import { loaiAnh, GET, POST } from '../../api/anh.js';

const id = 'a'.repeat(24);
test('trang gioi thieu chi nhan muc duoc chon hien, cu truoc moi sau', () => {
  const r = loc({ ex: { a: 1 }, lt: { u01: { note: 'rieng' }, 'nk-2': { ten: 'B', d: '2026-12-25', sau: { id, w: 9, h: 9 } }, 'nk-1': { ten: 'A', d: '2026-12-24', truoc: { id: '../x' } }, 'nk-3': { ten: 'C', an: 1 }, 'nk-4': { xoa: 1 } } });
  assert.deepEqual(r.muc.map(x => x.ten), ['A', 'B']);
  assert.equal(r.muc[0].truoc, null); assert.equal(r.muc[1].sau.id, id);
  assert.ok(!JSON.stringify(r).includes('rieng')); assert.deepEqual(loc(null).muc, []);
});
test('chi nhan webp va jpeg', () => {
  assert.equal(loaiAnh(Buffer.from([0xff, 0xd8, 0xff, 0])), 'image/jpeg');
  assert.equal(loaiAnh(Buffer.from('RIFF0000WEBPVP8 ')), 'image/webp');
  assert.equal(loaiAnh(Buffer.from('<svg onload=1>')), null);
});
test('tu choi ma anh sai, file la, trang khac gui toi', async () => {
  const u = 'https://x.test/api/anh';
  assert.equal((await GET(new Request(u + '?id=../sync'))).status, 400);
  assert.equal((await POST(new Request(u, { method: 'POST', body: '<html>' }))).status, 415);
  assert.equal((await POST(new Request(u, { method: 'POST', body: 'x', headers: { 'sec-fetch-site': 'cross-site' } }))).status, 403);
  assert.equal((await POST(new Request(u, { method: 'POST', body: Buffer.alloc(600_001) }))).status, 413);
});
