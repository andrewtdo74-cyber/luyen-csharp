// So lieu ban choi thu Match-3 RPG. Tat ca la SO DE XUAT, chua co de bai cua thay.
// tools/match3/build.mjs doc file nay de viet bang so lieu o trang #u-match3, nen chi sua so o day.
export const DA = [
  { ma: 'kiem', ten: 'Kiếm', tac: 'gây sát thương cho quái' },
  { ma: 'khien', ten: 'Khiên', tac: 'cộng giáp, giáp đỡ đòn thay máu' },
  { ma: 'thuoc', ten: 'Thuốc', tac: 'hồi máu' },
  { ma: 'mana', ten: 'Mana', tac: 'nạp mana để dùng chiêu' },
  { ma: 'vang', ten: 'Vàng', tac: 'tiền nâng cấp giữa hai màn' },
];
export const QUAI = [
  { ma: 'nhot', ten: 'Nhớt xanh' },
  { ma: 'doi', ten: 'Dơi hang' },
  { ma: 'xuong', ten: 'Lính xương' },
  { ma: 'quy', ten: 'Quỷ rừng' },
  { ma: 'rong', ten: 'Rồng lửa' },
];
export const CHIEU = [
  { ma: 'chem', ten: 'Chém mạnh' },
  { ma: 'hoi', ten: 'Hồi phục' },
  { ma: 'no', ten: 'Nổ 3×3' },
];
const Q = [[50, 10, 3, 0], [75, 11, 2, 0], [120, 20, 3, 0], [180, 32, 4, 0], [250, 23, 3, 3]];
// [nhom, [[khoa, ten, gia tri], ...]]
export const NHOM = [
  ['Bàn cờ', [
    ['ban.co', 'Số hàng và số cột', 8],
    ['ban.them', 'Khớp từ mấy viên thì được thêm lượt', 4],
    ['ban.combo', 'Mỗi bậc combo cộng thêm (%)', 25],
  ]],
  ['Người chơi', [
    ['nc.hp', 'Máu tối đa', 60],
    ['kiem.moi', 'Sát thương mỗi viên Kiếm', 3],
    ['khien.moi', 'Giáp mỗi viên Khiên', 1],
    ['thuoc.moi', 'Máu hồi mỗi viên Thuốc', 1],
    ['mana.moi', 'Mana mỗi viên Mana', 1],
    ['vang.moi', 'Vàng mỗi viên Vàng', 1],
    ['giap.max', 'Giáp tối đa', 30],
    ['mana.max', 'Mana tối đa', 30],
  ]],
  ['Chiêu', [
    ['chem.mana', 'Chém mạnh: tốn mana', 10],
    ['chem.st', 'Chém mạnh: sát thương', 20],
    ['hoi.mana', 'Hồi phục: tốn mana', 10],
    ['hoi.hp', 'Hồi phục: máu hồi', 18],
    ['no.mana', 'Nổ 3×3: tốn mana', 12],
  ]],
  ['Quái', QUAI.flatMap((q, i) => [
    [`q${i}.hp`, `${q.ten}: máu`, Q[i][0]],
    [`q${i}.st`, `${q.ten}: sát thương mỗi đòn`, Q[i][1]],
    [`q${i}.moi`, `${q.ten}: mấy lượt đánh một đòn`, Q[i][2]],
    [`q${i}.manh`, `${q.ten}: đòn thứ mấy gây gấp đôi (0 là không có)`, Q[i][3]],
  ])],
  ['Giữa hai màn', [
    ['nghi.hoi', 'Hồi máu sau mỗi màn (% máu tối đa)', 30],
    ['cua.gia', 'Giá nâng cấp đầu tiên', 12],
    ['cua.tang', 'Mỗi lần mua, giá tăng thêm', 6],
    ['cua.kiem', 'Mài kiếm: thêm sát thương mỗi viên Kiếm', 1],
    ['cua.khien', 'Rèn khiên: thêm giáp mỗi viên Khiên', 1],
    ['cua.hp', 'Áo giáp: thêm máu tối đa', 15],
  ]],
];
export const macDinh = () => Object.fromEntries(NHOM.flatMap(([, r]) => r.map(([k, , v]) => [k, v])));
