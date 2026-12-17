// Soan ke hoach ngay mai tu thong ke (dung cho lich 23:30 cua Claude, cung thuat toan voi dashboard).
// Cach dung:
//   node tools/ke_hoach.mjs <state.json> [--date YYYY-MM-DD] [--note "..."] [--bao-cao "..."] [--write]
//   state.json: noi dung GET /api/sync ({ state }) hoac chinh object state.
//   Mac dinh --date = ngay mai theo gio Viet Nam. Khong co --write thi chi in phan tich, khong sua file.
import { readFileSync, writeFileSync, existsSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';
const ROOT = join(dirname(fileURLToPath(import.meta.url)), '..');
await import(join(ROOT, 'ke-hoach.js'));
const KH = globalThis.KeHoach;

const args = process.argv.slice(2), opt = {};
for (let i = 0; i < args.length; i++) { const a = args[i]; if (a.startsWith('--')) { const k = a.slice(2); opt[k] = args[i + 1] && !args[i + 1].startsWith('--') ? args[++i] : true; } else opt._ ||= a; }
if (!opt._) { console.error('Thiếu đường dẫn state.json'); process.exit(1); }
const raw = JSON.parse(readFileSync(opt._, 'utf8'));
const S = Object.assign({ lessons: {}, ex: {}, lt: {}, log: {}, days: {}, unlocked: [] }, raw.state ?? raw);
const D = JSON.parse(readFileSync(join(ROOT, 'data/lessons.json'), 'utf8'));
const brPath = join(ROOT, 'data/bai-rieng.json'), khPath = join(ROOT, 'data/ke-hoach.json');
D.custom = existsSync(brPath) ? JSON.parse(readFileSync(brPath, 'utf8')).exercises || [] : [];
const luPath = join(ROOT, 'data/lich-unity.json');
D.lichUnity = existsSync(luPath) ? JSON.parse(readFileSync(luPath, 'utf8')) : null; // ngay co lop Unity: toi da 2 viec, khong bai moi

const vnToday = new Intl.DateTimeFormat('en-CA', { timeZone: 'Asia/Ho_Chi_Minh' }).format(new Date());
const date = opt.date || KH.addDays(vnToday, 1);
const A = KH.phanTich(S, D, date), P = KH.lapKeHoach(S, D, date);
const LS = Object.fromEntries(D.lessons.map(l => [l.id, l]));
const title = id => LS[id]?.title || D.exercises.find(e => e.id === id)?.title || D.custom.find(c => c.id === id)?.title || (D.drills || []).find(t => id.startsWith(t.id + '.'))?.title || '';

console.log(`Ngày soạn: ${date} (hôm nay VN: ${vnToday})`);
console.log(P.co_lop_unity ? `Lớp Unity: CÓ, buổi ${P.buoi_unity} (tối đa ${KH.TOI_DA_NGAY_LOP} việc, ưu tiên ôn tập, không bài mới)` : 'Lớp Unity: không có lớp ngày này');
console.log(`Bài học đã xong: ${Object.keys(S.lessons).length}; bài tập đã xong: ${Object.values(S.ex).filter(x => x.status === 'done').length}`);
console.log(`\nVấn đề trong ${A.from}..${A.to} (${A.items.length}${A.heavy ? ', NHIỀU → không học bài mới' : ''}):`);
for (const i of A.items) console.log(`  - ${i.id} [${i.kind}, bài ${i.lesson}, L${i.level}] điểm ${i.score}: ${i.why.join(', ')}`);
console.log(`Bài học còn vướng: ${A.weakLessons.join(', ') || '—'}; level còn vướng: ${A.weakLevels.join(', ') || '—'}`);
const loi = KH.soLoi(S, D, KH.addDays(date, -7), KH.addDays(date, -1));
console.log('\nLỗi 7 ngày theo loại:'); for (const [k, o] of Object.entries(loi).sort((a, b) => b[1].n - a[1].n)) console.log(`  - ${k} (${KH.LOAI_LOI[k].ten}): ${o.n} lần, bài ${o.ids.join(', ')}${o.vd ? ` · vd cần "${o.vd.exp}" ra "${o.vd.act}"` : ''}`);
console.log('\nKế hoạch:'); for (const it of P.plan) console.log(`  - [${it.t}] ${it.id} ${title(it.id)} — ${it.why}`);
if (P.ghichu.length) console.log('Ghi chú: ' + P.ghichu.join(' '));
const dow = new Date(date + 'T00:00:00').getDay();
if (dow === 1) { const r = KH.baoCaoTuan(S, D, KH.addDays(date, -1)); console.log('\nBáo cáo tuần (tuần vừa xong):', JSON.stringify(r, null, 1)); }
for (let n = 1; n <= 16; n++) { const t = KH.tiLeSai(S, D, n); if (t.n) console.log(`Tỉ lệ sai Level ${n}: ${t.bad}/${t.n}${t.ok ? '' : ' (CHƯA ĐẠT ngưỡng mở level mới)'}`); }

if (opt.write) {
  const K = existsSync(khPath) ? JSON.parse(readFileSync(khPath, 'utf8')) : { plans: {} };
  K.plans ||= {};
  K.plans[date] = { at: new Date().toISOString(), plan: P.plan, ghichu: P.ghichu, note: typeof opt.note === 'string' ? opt.note : '', ...(typeof opt['bao-cao'] === 'string' ? { baoCao: opt['bao-cao'] } : {}), vanDe: P.vanDe, co_lop_unity: P.co_lop_unity, buoi_unity: P.buoi_unity };
  for (const d of Object.keys(K.plans).sort().slice(0, -21)) delete K.plans[d]; // giu 21 ngay gan nhat
  writeFileSync(khPath, JSON.stringify(K, null, 1) + '\n');
  console.log(`\nĐã ghi ${khPath} cho ngày ${date}.`);
}
