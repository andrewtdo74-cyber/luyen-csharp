// So lieu cua ban choi thu. Moi dong: [ma, ten hien, gia tri, nguon]. nguon 'gdd' = lay tu GDD v6, 'gd' = GDD chua ghi, tam gia dinh, 'chot' = Andrew chon 2026-12-25 tu cac phuong an o de-xuat.js.
export const NHOM = [
  ['Người chơi', [
    ['player.hp', 'Máu tối đa', 100, 'gdd'], ['player.speed', 'Tốc độ (unit/s)', 5, 'gdd'],
    ['start.a9', 'Đạn 9mm lúc bắt đầu', 36, 'gdd'], ['start.bandage', 'Băng gạc lúc bắt đầu', 2, 'gdd'],
    ['start.wood', 'Gỗ lúc bắt đầu', 0, 'gd'], ['start.nail', 'Đinh lúc bắt đầu', 0, 'gd'],
    ['heal.bandage', 'Băng gạc hồi máu', 25, 'gd'], ['heal.medkit', 'Medkit hồi máu', 60, 'gd'], ['heal.food', 'Thức ăn hồi máu', 10, 'gd'],
    ['heal.time', 'Thời gian băng bó (giây)', 1, 'gd'], ['bag.slots', 'Số ô ba lô', 8, 'gd'], ['bag.plus', 'Ba lô lớn thêm số ô', 4, 'gd']]],
  ['Pistol', [['pistol.dmg', 'Sát thương', 20, 'gdd'], ['pistol.rate', 'Phát/giây', 3, 'gdd'], ['pistol.mag', 'Băng đạn', 12, 'gdd'], ['pistol.reload', 'Nạp đạn (giây)', 1.2, 'gdd'], ['pistol.auto', 'Giữ chuột bắn liên tục (1 = có)', 0, 'gd']]],
  ['Shotgun', [['shotgun.dmg', 'Sát thương mỗi viên bi', 10, 'gdd'], ['shotgun.pellets', 'Số viên bi', 6, 'gdd'], ['shotgun.rate', 'Phát/giây', 1, 'gdd'], ['shotgun.mag', 'Băng đạn', 6, 'gdd'], ['shotgun.reload', 'Nạp đạn (giây)', 2.5, 'gdd'], ['shotgun.spread', 'Độ tỏa (độ)', 5, 'gd'], ['shotgun.knock', 'Đẩy lùi mỗi viên bi (unit)', 0.15, 'gd']]],
  ['SMG và Rifle (Town 2, 3; chỉ có ở Thử một đêm)', [['smg.dmg', 'SMG: sát thương', 12, 'gdd'], ['smg.rate', 'SMG: phát/giây', 10, 'gdd'], ['smg.mag', 'SMG: băng đạn', 30, 'gdd'], ['smg.reload', 'SMG: nạp đạn (giây)', 1.8, 'gdd'],
    ['rifle.dmg', 'Rifle: sát thương', 60, 'gdd'], ['rifle.rate', 'Rifle: phát/giây', 0.8, 'gdd'], ['rifle.mag', 'Rifle: băng đạn', 5, 'gdd'], ['rifle.reload', 'Rifle: nạp đạn (giây)', 2.5, 'gdd'], ['rifle.pierce', 'Rifle: số mục tiêu xuyên', 2, 'gdd']]],
  ['Cận chiến', [['knife.dmg', 'Dao: sát thương', 20, 'gdd'], ['knife.rate', 'Dao: đòn/giây', 2, 'gdd'], ['axe.dmg', 'Rìu: sát thương', 40, 'gdd'], ['axe.rate', 'Rìu: đòn/giây', 1, 'gdd'], ['melee.range', 'Tầm đánh (unit)', 1.5, 'gd']]],
  ['Walker', [['W.hp', 'Máu', 60, 'gdd'], ['W.speed', 'Tốc độ', 1, 'gdd'], ['W.hit', 'Mỗi đòn lên player', 10, 'gdd'], ['W.wall', 'Lên wall mỗi giây', 5, 'gdd']]],
  ['Runner', [['R.hp', 'Máu', 35, 'gdd'], ['R.speed', 'Tốc độ', 3.5, 'gdd'], ['R.hit', 'Mỗi đòn lên player', 6, 'gdd'], ['R.wall', 'Lên wall mỗi giây', 3, 'gdd']]],
  ['Tank', [['T.hp', 'Máu', 400, 'gdd'], ['T.speed', 'Tốc độ', 0.8, 'gdd'], ['T.hit', 'Mỗi đòn lên player', 30, 'gdd'], ['T.wall', 'Lên wall mỗi giây', 20, 'gdd']]],
  ['Spitter', [['S.hp', 'Máu', 50, 'gdd'], ['S.speed', 'Tốc độ', .8, 'chot'], ['phun.xa', 'Dừng cách wall ngoài (unit)', 8, 'chot'], ['phun.moi', 'Phun mỗi (giây)', 4.5, 'chot'], ['phun.gio', 'Axit bay (giây)', 1.2, 'chot'], ['phun.dmg', 'Axit trúng người', 5, 'chot'], ['phun.r', 'Axit trúng trong bán kính (unit)', 1, 'chot'],
    ['vung.t', 'Vũng axit tồn tại (giây)', 5, 'chot'], ['vung.dps', 'Vũng axit: máu mỗi giây', 8, 'chot'], ['vung.r', 'Vũng axit: bán kính (unit)', 1.2, 'chot'], ['S.hit', 'Mỗi đòn khi lao vào', 8, 'chot']]],
  ['Boss Đồ tể', [['B.hp', 'Máu', 1500, 'gdd'], ['B.speed', 'Tốc độ', 1, 'chot'], ['B.hit', 'Mỗi đòn lên player', 25, 'chot'], ['B.wall', 'Lên wall mỗi giây', 8, 'chot'], ['B.pha2', 'Sang pha 2 khi còn (phần máu)', .7, 'chot'], ['B.pha3', 'Sang pha 3 khi còn (phần máu)', .25, 'chot'],
    ['huc.lui', 'Húc: lùi lấy đà (unit)', 5, 'chot'], ['huc.toc', 'Húc: tốc độ', 7, 'chot'], ['huc.wall', 'Húc: sát thương lên wall', 25, 'chot'], ['huc.choang', 'Húc xong choáng (giây)', 4, 'chot'], ['huc.them', 'Lúc choáng: sát thương nhân', 1.5, 'chot']]],
  ['Survivor', [['sv.hp', 'Máu', 80, 'chot'], ['sv.ban', 'Tốc độ bắn (phần của súng)', .5, 'chot'], ['sv.gap', 'Tỉ lệ gặp mỗi chuyến loot (0–1)', .2, 'chot'], ['sv.toida', 'Số người tối đa', 2, 'gdd'], ['sv.nhat', 'Ăn đủ: mang về đạn 9mm mỗi sáng', 10, 'chot'], ['sv.hoi', 'Ăn đủ: hồi máu mỗi sáng', 15, 'chot'],
    ['sv.doi.mau', 'Thiếu ăn: mất máu', 20, 'chot'], ['sv.doi.di', 'Đói mấy ngày thì bỏ đi', 2, 'chot'], ['sv.tam', 'Cầm shotgun: bắn trong tầm (unit)', 7, 'chot']]],
  ['Đêm nổ máy', [['keo.gio', 'Kéo rào xong sau (giây)', 150, 'chot'], ['keo.boss', 'Boss còn sống thì dừng ở (%)', 90, 'chot']]],
  ['Luật ban đêm', [['z.interval', 'Giãn cách đòn đánh player (giây)', 1, 'gd'], ['z.reach', 'Tầm đánh của zombie (unit)', 0.8, 'gd'],
    ['night.spawn', 'Spawn cách wall ngoài (unit)', 14, 'gdd'], ['night.sight', 'Bắn trúng được trong tầm (unit)', 12, 'gdd'], ['night.gap', 'Khoảng cách zombie cùng đợt (unit)', 1, 'gd'],
    ['night.dusk', 'Hoàng hôn (giây)', 10, 'gdd'], ['rush.count', 'Chống kẹt khi còn từ (con)', 3, 'gdd'], ['rush.speed', 'Chống kẹt: tốc độ nhân', 1.5, 'gdd'], ['rush.pass', 'Chống kẹt: bỏ qua wall (1 = có)', 1, 'gdd'], ['rush.idle', 'Tự chết sau (giây)', 20, 'gdd'],
    ['reward.a9', 'Thưởng đêm: đạn 9mm', 12, 'gdd'], ['reward.wood', 'Thưởng đêm: gỗ', 3, 'gdd']]],
  ['Công trình', [['wall.hp', 'Máu wall gỗ', 200, 'gdd'], ['wall.ap', 'Xây wall: AP', 2, 'gdd'], ['wall.wood', 'Xây wall: gỗ', 5, 'gdd'], ['wall.nail', 'Xây wall: đinh', 2, 'gdd'],
    ['fix.hp', 'Sửa wall: máu mỗi AP', 100, 'gdd'], ['fix.wood', 'Sửa wall: gỗ', 2, 'gdd'], ['fix.metal', 'Sửa wall: hoặc kim loại', 1, 'gdd'],
    ['spike.wood', 'Spike: gỗ', 3, 'gdd'], ['spike.nail', 'Spike: đinh', 2, 'gdd'], ['spike.uses', 'Spike: số lần dùng', 10, 'gdd'], ['spike.dmg', 'Spike: sát thương', 20, 'gd'], ['spike.slow', 'Spike: tốc độ còn lại (0–1)', 0.5, 'gd'], ['spike.time', 'Spike: làm chậm (giây)', 2, 'gd'],
    ['bear.metal', 'Bear trap: kim loại', 2, 'gdd'], ['bear.time', 'Bear trap: giữ chân (giây)', 3, 'gdd']]],
  ['Ban ngày và loot', [['day.ap', 'AP mỗi ngày', 12, 'gdd'], ['slot.1', 'AP slot 1', 2, 'gdd'], ['slot.2', 'AP slot 2', 3, 'gdd'], ['slot.3', 'AP slot 3', 4, 'gdd'], ['slot.4', 'AP slot 4', 5, 'gdd'], ['rest.heal', 'Nghỉ ngơi: hồi % máu', 25, 'gdd'],
    ['late.hp', 'Trễ giờ: mất % máu', 30, 'gdd'], ['noise.gun', 'Tiếng súng: bán kính (unit)', 10, 'gd'], ['wake.near', 'Zombie ngủ dậy khi lại gần (unit)', 1.2, 'gd'], ['see.near', 'Zombie thức nhìn thấy (unit)', 5, 'gd'],
    ['loot.ammo', 'Lượng đạn loot nhân', 1, 'gd'], ['loot.mat', 'Lượng vật liệu loot nhân', 1, 'gd'], ['loot.regen', 'Container hồi mỗi ngày', 2, 'gd']]],
];
// Cu phap: "giay: nhom" cach nhau bang |, "moi N: nhom" la rai deu het dem. song = dem song sot (giay).
export const DEM = [
  { song: 0, w: '0: 3W | 14: 5W' }, { song: 0, w: '0: 4W | 14: 9W' }, { song: 90, w: 'moi 12: 1W | 38: 4R 7W | 72: 3R' },
  { song: 0, w: '0: 5W | 16: 6R | 26: 10W | 50: 3R' }, { song: 0, w: '0: 4R 4W | 18: 8W | 40: 1T | 45: 5W' },
  { song: 120, w: 'moi 9: 1W | 25: 5R | 55: 1T | 60: 5W | 92: 5R 2W' }, { song: 0, w: '0: 4R 5W | 20: 1T | 25: 7W | 52: 8R | 64: 10W' },
  { song: 0, w: '0: 6R 5W | 22: 1T | 27: 7W | 56: 8R | 72: 1T | 77: 6W' }, { song: 0, w: '0: 6R 6W | 24: 1T | 29: 7W | 58: 8R 4W | 86: 1T | 91: 7W | 118: 6R' },
  { song: 0, w: '0: 6R 6W | 24: 1T | 29: 8W | 60: 8R 4W | 88: 1T | 93: 7W | 124: 1T | 129: 4R 4W' }];
// Bang muc tieu trong GDD: tong HP, dan 9mm tuong duong, wall mat (nguoi choi trung binh, nguoi choi kha)
export const MUC_TIEU = [[480, 24, 0, 0], [780, 39, 8, 0], [1145, 57, 7, 0], [1215, 61, 24, 0], [1560, 78, 35, 0], [2010, 100, 73, 20], [2140, 107, 141, 34], [2370, 118, 184, 45], [2940, 147, 222, 60], [3570, 178, 400, 102]];

export const ITEM = {
  a9: ['Đạn 9mm', 24, '#e8b84a'], shell: ['Đạn shotgun', 12, '#d9583f'], wood: ['Gỗ', 5, '#b07a45'], nail: ['Đinh', 10, '#aab4c0'], metal: ['Kim loại', 3, '#7f93a8'],
  food: ['Thức ăn', 3, '#8fbf5a'], bandage: ['Băng gạc', 3, '#f0ece0'], medkit: ['Medkit', 2, '#e0554f'],
  shotgun: ['Shotgun', 1, '#c98d4e'], axe: ['Rìu', 1, '#c5ccd4'], backpack: ['Ba lô lớn', 1, '#5f8f6b'],
  qpin: ['Pin (quest)', 1, '#ffd84d'], qxang: ['Can xăng (quest)', 1, '#ffd84d'], qradio: ['Radio (quest)', 1, '#ffd84d'],
  nguoi: ['Survivor', 1, '#7fc4ef'] };
export const VK = { knife: ['Dao', null], pistol: ['Pistol', 'a9'], shotgun: ['Shotgun', 'shell'], axe: ['Rìu', null], smg: ['SMG', 'a9'], rifle: ['Rifle', 'r556'] };
export const ZTEN = { W: 'Walker', R: 'Runner', T: 'Tank', S: 'Spitter', B: 'Boss' };

// Dia diem: thoi gian va rui ro theo GDD; so container, so zombie, bang loot la gia dinh. loot: [vat pham, trong so, it nhat, nhieu nhat]
export const DIA_DIEM = {
  sieuthi: { ten: 'Supermarket', giay: 60, rui: 'Thấp', rong: 26, tang: 1, hop: 8, zom: [2, 3], mau: '#3f7f6d', loot: [['food', 5, 1, 2], ['bandage', 3, 1, 1], ['a9', 2, 3, 6]], hiem: ['backpack', 'medkit', 1] },
  nhatho: { ten: 'Church', giay: 60, rui: 'Thấp', rong: 26, tang: 1, hop: 8, zom: [2, 3], mau: '#75688f', loot: [['wood', 5, 2, 4], ['bandage', 2, 1, 1], ['medkit', 1, 1, 1], ['nail', 1, 1, 3]], hiem: [null, 'medkit', 1] },
  dungcu: { ten: 'Hardware Store', giay: 60, rui: 'Thấp', rong: 26, tang: 1, hop: 9, zom: [2, 3], mau: '#b0713a', loot: [['wood', 5, 2, 4], ['nail', 4, 2, 4], ['metal', 3, 1, 2]], hiem: ['axe', 'metal', 3] },
  xang: { ten: 'Gas Station', giay: 90, rui: 'Vừa', rong: 30, tang: 1, hop: 10, zom: [4, 5], mau: '#b8483f', loot: [['food', 4, 1, 2], ['a9', 3, 5, 9], ['metal', 2, 1, 2], ['bandage', 1, 1, 1]], hiem: [null, 'a9', 18] },
  sung: { ten: 'Gun Store', giay: 120, rui: 'Cao', rong: 20, tang: 2, hop: 12, zom: [6, 8], mau: '#56606e', loot: [['a9', 6, 6, 10], ['shell', 4, 1, 3]], hiem: ['shotgun', 'shell', 8] },
  benhvien: { ten: 'Hospital', giay: 120, rui: 'Cao', rong: 22, tang: 2, hop: 13, zom: [6, 8], mau: '#6f9fb0', loot: [['bandage', 5, 1, 2], ['medkit', 3, 1, 1], ['a9', 1, 4, 8]], hiem: [null, 'medkit', 2] },
  canhsat: { ten: 'Police Station', giay: 120, rui: 'Rất cao', rong: 24, tang: 2, hop: 13, zom: [9, 11], mau: '#3d5a8f', loot: [['a9', 6, 7, 12], ['shell', 3, 2, 4], ['bandage', 1, 1, 1]], hiem: ['shotgun', 'a9', 30] } };
export const QUEST = [['qpin', 'sieuthi', 1, 'Tìm pin ở Supermarket'], ['qxang', 'xang', 3, 'Gom 3 can xăng ở Gas Station'], ['qradio', 'canhsat', 1, 'Tìm radio ở Police Station']];

export const macDinh = () => Object.fromEntries(NHOM.flatMap(([, r]) => r.map(([k, , v]) => [k, v])));
export function docDot(s, song, loai = 'WRT') { // loai: cac chu cai zombie duoc dung (de-xuat.js them S, B)
  const out = [], mot = new RegExp(`(\\d+)\\s*([${loai}])`, 'g'), ca = new RegExp(`^(moi\\s+)?(\\d+(?:\\.\\d+)?)\\s*:\\s*((?:\\d+\\s*[${loai}]\\s*)+)$`, 'i');
  for (const p of s.split('|').map(x => x.trim()).filter(Boolean)) {
    const m = p.match(ca);
    if (!m || (m[1] && (!song || +m[2] <= 0))) throw new Error('Không đọc được đoạn "' + p + '"');
    const g = [...m[3].toUpperCase().matchAll(mot)].map(x => [x[2], +x[1]]);
    if (g.some(x => x[1] > 200)) throw new Error('Một đợt tối đa 200 con');
    if (m[1]) for (let t = 0; t < song; t += Math.max(+m[2], .5)) out.push([t, g]); else out.push([+m[2], g]);
  }
  if (!out.length) throw new Error('Đêm này chưa có đợt nào');
  return out.sort((a, b) => a[0] - b[0]);
}
