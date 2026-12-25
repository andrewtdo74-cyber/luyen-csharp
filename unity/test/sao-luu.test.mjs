// node --test --experimental-test-module-mocks unity/test/sao-luu.test.mjs   (can npm install truoc)
// Kho Blob gia trong bo nho, khong dung toi kho that.
import test, { mock } from 'node:test';
import assert from 'node:assert/strict';
import { createHash } from 'node:crypto';

const kho = new Map(), dem = { put: 0, list: 0, del: 0 }; let hong = () => false;
const etag = s => `"${createHash('md5').update(s).digest('hex')}"`;
mock.module('@vercel/blob', { namedExports: {
  async put(p, body, o) {
    dem.put++; if (hong(p)) throw new Error('kho loi');
    const cu = kho.get(p);
    if (o.ifMatch ? cu?.etag !== o.ifMatch : cu && !o.allowOverwrite) throw new Error('lech');
    kho.set(p, { body, etag: etag(body), uploadedAt: new Date() }); return { etag: etag(body) };
  },
  async get(p) { const x = kho.get(p); return x ? { statusCode: 200, stream: new Response(x.body).body, blob: { etag: 'W/' + x.etag } } : null; },
  async list({ prefix }) { dem.list++; return { blobs: [...kho].filter(([p]) => p.startsWith(prefix)).map(([pathname, x]) => ({ pathname, uploadedAt: x.uploadedAt })) }; },
  async del(ds) { dem.del++; for (const p of ds) kho.delete(p); },
} });
const { GET, PUT } = await import('../../api/sync.js');
const SL = await import('../../api/sao-luu.js');
const { canXoa, docTen, matDuLieu } = await import('../../api/_sao_luu.js');
await import('../../sao-luu.js');

const U = 'https://x.test/api/', T = s => Date.parse(s + '+07:00');
const put = (state, base) => PUT(new Request(U + 'sync', { method: 'PUT', body: JSON.stringify({ state, base }) }));
const luu = async st => { const r = await put(st, (await (await GET(new Request(U + 'sync'))).json()).etag); assert.equal(r.status, 200); };
const ds = async () => (await (await SL.GET(new Request(U + 'sao-luu'))).json()).ds;
const mo = async id => SL.GET(new Request(U + 'sao-luu?id=' + encodeURIComponent(id)));
const bai = (...a) => Object.fromEntries(a.map(k => [k, { status: 'done', firstDone: 'x' }]));
const dat = t => { mock.timers.reset(); mock.timers.enable({ apis: ['Date'], now: T(t) }); };
const moi = () => { kho.clear(); hong = () => false; dem.put = dem.list = dem.del = 0; };

test('moi ngay mot ban: lan ghi dau tien cua ngay giu lai ban cuoi ngay truoc', async () => {
  moi(); dat('2026-12-24T21:00:00'); await luu({ ex: bai('1.1') });
  dat('2026-12-24T23:50:00'); await luu({ ex: bai('1.1', '1.2'), lessons: { t1a: 'x' } });
  assert.equal([...kho.keys()].length, 1);
  dat('2026-12-25T06:30:00'); await luu({ ex: bai('1.1', '1.2', '1.3'), lessons: { t1a: 'x' } }); // 23:30 ngay 24 theo UTC
  dat('2026-12-25T07:00:00'); await luu({ ex: bai('1.1', '1.2', '1.3', '1.4'), lessons: { t1a: 'x' } });
  const L = await ds(); assert.deepEqual(L, [{ id: '2026-12-24T235000-ngay-b2-h1', ngay: '2026-12-24', gio: '23:50', loai: 'ngay', bai: 2, hoc: 1 }]);
  assert.deepEqual(Object.keys((await (await mo(L[0].id)).json()).state.ex), ['1.1', '1.2']);
  assert.equal(dem.put, 5); // 4 lan luu + 1 ban sao
});
test('xoa sach, thieu bai: giu ban ngay truoc do; hoc binh thuong thi khong', async () => {
  moi(); dat('2026-12-25T09:00:00'); await luu({ ex: bai('1.1', '1.2'), _resetAt: 5 });
  dat('2026-12-25T09:05:00'); await luu({ ex: bai('1.1', '1.2', '1.3'), _resetAt: 5 }); assert.equal(kho.size, 1);
  dat('2026-12-25T09:10:00'); await luu({}); assert.deepEqual((await ds()).map(b => b.id), ['2026-12-25T090500-truoc-b3-h0']);
  const a = { ex: bai('a', 'b'), lt: { n: 1 } };
  assert.equal(matDuLieu(a, { ...a, _resetAt: 9 }), true); assert.equal(matDuLieu(a, { ex: a.ex }), true);
  assert.equal(matDuLieu(a, { ex: { a: a.ex.a, b: { status: 'new' } }, lt: { n: 2 } }), true); assert.equal(matDuLieu(a, { ...a, lt: { n: 2, m: 1 } }), false);
  assert.equal(matDuLieu(a, { ex: 'x', lt: 5 }), true);
});
test('pha lien tuc khong lam het luot ghi, cac ban som van con', async () => {
  moi(); dat('2026-12-25T09:00:00'); await luu({ ex: bai('1.1') });
  for (let i = 0; i < 30; i++) { dat(`2026-12-25T10:${String(i).padStart(2, '0')}:00`); await luu({ ex: bai('x' + i) }); }
  const L = await ds(); assert.equal(L.length, 20); assert.equal(L.at(-1).id, '2026-12-25T090000-truoc-b1-h0');
});
test('khong sao luu duoc: chan ghi khi sap mat du lieu, van cho luu binh thuong', async () => {
  moi(); dat('2026-12-24T09:00:00'); await luu({ ex: bai('1.1') });
  hong = p => p.startsWith('sao-luu/'); const e = kho.get('sync/default.json').etag;
  dat('2026-12-25T09:00:00'); assert.equal((await put({}, e)).status, 502); assert.equal(kho.get('sync/default.json').etag, e);
  await luu({ ex: bai('1.1', '1.2') });
});
test('lech ETag: tra 409, khong chup thua', async () => {
  moi(); dat('2026-12-25T09:00:00'); await luu({ ex: bai('1.1') });
  const r = await put({}, '"cu"'); assert.equal(r.status, 409); assert.equal((await put({}, null)).status, 409); assert.equal(kho.size, 1);
});
test('moc sua o tuong lai bi keo ve hien tai', async () => {
  moi(); dat('2026-12-25T09:00:00'); await luu({ ex: bai('a', 'b'), _resetAt: 9e15, _mt: { 'ex.a': 9e15, 'ex.b': 5 } });
  const s = JSON.parse(kho.get('sync/default.json').body).state, n = T('2026-12-25T09:00:00');
  assert.deepEqual([s._resetAt, s._mt], [n, { 'ex.a': n, 'ex.b': 5 }]);
});
test('don ban cu: 60 ngay giu het, xa hon thi moi thang giu ban cuoi', () => {
  const b = (ngay, loai = 'ngay') => ({ id: ngay, ngay, loai });
  const L = [b('2026-12-20'), b('2026-12-20', 'truoc'), b('2026-10-26'), b('2026-10-25'), b('2026-10-24', 'truoc'), b('2026-10-03'), b('2026-09-30'), b('2026-09-01')];
  assert.deepEqual(canXoa(L, T('2026-12-25T09:00:00')).map(x => x.ngay), ['2026-10-24', '2026-10-03', '2026-09-01']);
});
test('lan dau mo danh sach thi chup ban hien tai mot lan; ma la bi tu choi', async () => {
  moi(); assert.deepEqual(await ds(), []);
  dat('2026-12-25T09:00:00'); await luu({ ex: bai('1.1') }); await ds(); assert.equal((await ds()).length, 1); assert.equal(dem.put, 2);
  for (const id of ['../sync/default', 'x', '', '2026-12-25T090000-ngay-b1-h0/..']) assert.equal((await mo(id)).status, 400);
  assert.equal((await mo('2026-12-25T090001-ngay-b1-h0')).status, 404); assert.equal(docTen('sao-luu/la.json'), null);
});
test('dem luot ghi trong thang, gan het thi ngung nhan de kho khong bi khoa', async () => {
  const luot = () => JSON.parse(kho.get('sync/default.json').body).luot;
  moi(); dat('2026-12-24T09:00:00'); await luu({ ex: bai('1.1') }); await luu({ ex: bai('1.1', '1.2') });
  assert.deepEqual(luot(), { t: '2026-12', tu: '2026-12-24', n: 2 });
  dat('2026-12-25T09:00:00'); await luu({ ex: bai('1.1', '1.2', '1.3') }); assert.equal(luot().n, 5); // 1 lan ghi + chup ban ngay + liet ke de don
  assert.equal(luot().n, dem.put + dem.list);
  const x = kho.get('sync/default.json'), j = JSON.parse(x.body); j.luot.n = 1850; x.body = JSON.stringify(j);
  const e = x.etag; dem.put = 0; const r = await put({ ex: bai('1.1', '1.2', '1.3', '1.4') }, e);
  assert.equal(r.status, 429); assert.match((await r.json()).error, /hết lượt/); assert.equal(dem.put, 0);
  const st = JSON.parse(kho.get('sync/default.json').body).state; assert.equal(Object.keys(st.ex).length, 3); // tien do cu con nguyen
  dat('2027-01-01T00:10:00'); await luu({ ex: bai('1.1', '1.2', '1.3', '1.4') }); assert.equal(luot().t, '2027-01'); assert.equal(luot().n, 3); // sang thang dem lai, theo gio Viet Nam
});
test('so sanh hai ban', () => {
  const r = SaoLuu.soSanh({ ex: { ...bai('1', '2'), 3: { status: 'new', timeSec: 60 } }, lt: { u01: { done: { a: 'x' }, tg: { d: 30 } } } }, { ex: bai('2', '4', '5'), lessons: { t1a: 'x' } });
  assert.deepEqual([r.lai.bai, r.mat.bai, r.mat.hoc, r.cu.unity, r.cu.giay], [['1'], ['4', '5'], ['t1a'], ['u01:a'], 90]);
  assert.equal(SaoLuu.tomTat({}).giay, 0);
});
