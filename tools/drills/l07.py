"""Level 7 - Mang: t7a (mang mot chieu, foreach, Array.Sort/Reverse/IndexOf), t7b (mang hai chieu)"""
from lib import T

def fmt(x):
    if float(x).is_integer(): return str(int(x))
    return repr(float(x))

def ints(s): return [int(x) for x in s.split(",")]

# ============ t7a ============
T("r7a.1", "code", "t7a", "Thống kê mảng: {{what}}", 1,
  task="Cho mảng {{what}}: `int[] a = { {{arr}} };`. Dùng `foreach` tính tổng, tìm lớn nhất và nhỏ nhất; trung bình = tổng / `a.Length` (số thực).",
  expect="Tong: {{s}}\nTrung binh: {{avg}}\nLon nhat: {{mx}}\nNho nhat: {{mn}}",
  hints=["Khởi tạo `max = a[0]`, `min = a[0]` rồi so từng phần tử.", "Trung bình: `(double)tong / a.Length`."],
  sol=('int[] a = { {{arr}} };\nint tong = 0, max = a[0], min = a[0];\nforeach (int x in a)\n{\n    tong += x;\n    if (x > max) max = x;\n    if (x < min) min = x;\n}\n'
       'Console.WriteLine($"Tong: {tong}");\nConsole.WriteLine($"Trung binh: {(double)tong / a.Length}");\nConsole.WriteLine($"Lon nhat: {max}");\nConsole.WriteLine($"Nho nhat: {min}");'),
  derive=lambda r: (lambda a: dict(s=sum(a), avg=fmt(sum(a) / len(a)), mx=max(a), mn=min(a)))(ints(r["arr"])),
  rows=[dict(what=w, arr=a) for w, a in [
    ("điểm 6 bài kiểm tra", "7, 9, 6, 8, 10, 8"), ("số khách 7 ngày", "120, 95, 143, 110, 87, 160, 152"), ("nhiệt độ 5 ngày", "31, 33, 29, 35, 32"),
    ("số bước 8 ngày", "8200, 10500, 6300, 12000, 9100, 7400, 11800, 5600"), ("doanh số 4 quý", "320, 410, 285, 505"), ("lượt xem 6 video", "1500, 3200, 980, 2750, 4100, 1220"),
    ("cân nặng 5 kiện hàng", "12, 7, 25, 18, 9"), ("giờ ngủ 7 đêm", "6, 7, 5, 8, 7, 9, 6")]])

T("r7a.2", "code", "t7a", "Đếm theo điều kiện: {{what}}", 1,
  task="Cho mảng {{what}}: `int[] a = { {{arr}} };`. Dùng `foreach` đếm có bao nhiêu phần tử **≥ {{t}}** và in các phần tử đó trên một dòng.",
  expect="{{list}}\nCo {{c}}/{{n}} {{label}}",
  hints=["`if (x >= {{t}}) { dem++; Console.Write(x + \" \"); }` rồi `Console.WriteLine();`"],
  sol='int[] a = { {{arr}} };\nint dem = 0;\nforeach (int x in a)\n{\n    if (x >= {{t}})\n    {\n        dem++;\n        Console.Write(x + " ");\n    }\n}\nConsole.WriteLine();\nConsole.WriteLine($"Co {dem}/{a.Length} {{label}}");',
  derive=lambda r: (lambda a: dict(list=" ".join(str(x) for x in a if x >= int(r["t"])), c=sum(1 for x in a if x >= int(r["t"])), n=len(a)))(ints(r["arr"])),
  rows=[dict(what=w, arr=a, t=t, label=l) for w, a, t, l in [
    ("điểm thi", "45, 78, 92, 50, 33, 67, 88", "50", "bai dat"), ("số bước", "9500, 12000, 7800, 10000, 15300", "10000", "ngay dat muc tieu"),
    ("tốc độ xe (km/h)", "55, 62, 48, 71, 60, 66", "60", "xe vi pham"), ("tuổi khách", "15, 22, 17, 30, 18, 12, 45", "18", "nguoi du tuoi"),
    ("giá sản phẩm (nghìn)", "120, 350, 99, 480, 250, 610", "300", "san pham cao cap"), ("số giờ học", "1, 3, 2, 4, 0, 2, 5", "2", "ngay hoc du"),
    ("pin còn (%)", "15, 80, 45, 9, 100, 62", "50", "thiet bi on")]])

T("r7a.3", "code", "t7a", "Sắp xếp: {{what}}", 1,
  task="Cho mảng {{what}}: `int[] a = { {{arr}} };`. Dùng `Array.Sort` in thứ tự tăng dần, rồi `Array.Reverse` in giảm dần (mỗi lần trên một dòng, dùng `string.Join(\", \", a)`).",
  expect="Tang: {{up}}\nGiam: {{down}}",
  hints=["`Console.WriteLine(\"Tang: \" + string.Join(\", \", a));`"],
  sol='int[] a = { {{arr}} };\nArray.Sort(a);\nConsole.WriteLine("Tang: " + string.Join(", ", a));\nArray.Reverse(a);\nConsole.WriteLine("Giam: " + string.Join(", ", a));',
  derive=lambda r: (lambda a: dict(up=", ".join(map(str, sorted(a))), down=", ".join(map(str, sorted(a, reverse=True)))))(ints(r["arr"])),
  rows=[dict(what=w, arr=a) for w, a in [
    ("giá vé (nghìn)", "95, 120, 75, 150, 80"), ("thời gian chạy (giây)", "312, 298, 305, 330, 287, 301"), ("số trang sách", "320, 180, 464, 250"),
    ("điểm vòng loại", "8, 6, 9, 7, 10, 5"), ("độ cao (m)", "1200, 850, 2100, 3143, 600"), ("mã phòng", "512, 108, 307, 221, 415"), ("tuổi thành viên", "34, 28, 41, 19, 25, 37")]])

T("r7a.4", "code", "t7a", "Tìm vị trí: {{what}}", 1,
  task="Cho mảng {{what}}: `string[] ds = { {{arr}} };`. Hỏi tên cần tìm, dùng `Array.IndexOf` để in vị trí (đếm từ 1) hoặc `Khong tim thay`.",
  expect="Tim: [[{{q}}]]\n{{res}}",
  hints=["`Array.IndexOf` trả về chỉ số bắt đầu từ 0, hoặc `-1` nếu không có."],
  sol='string[] ds = { {{arr}} };\nConsole.Write("Tim: ");\nstring q = Console.ReadLine();\nint idx = Array.IndexOf(ds, q);\nif (idx >= 0)\n    Console.WriteLine($"{q} o vi tri {idx + 1}");\nelse\n    Console.WriteLine("Khong tim thay");',
  derive=lambda r: (lambda a: dict(res=f'{r["q"]} o vi tri {a.index(r["q"]) + 1}' if r["q"] in a else "Khong tim thay"))([x.strip().strip('"') for x in r["arr"].split(",")]),
  rows=[dict(what=w, arr=a, q=q) for w, a, q in [
    ("hàng chờ khám", '"Lan", "Minh", "Hoa", "Tuan", "Vy"', "Tuan"), ("món trong menu", '"Pho", "Bun cha", "Com tam", "Banh xeo"', "Com tam"),
    ("thành phố", '"Ha Noi", "Hue", "Da Nang", "Can Tho"', "Vung Tau"), ("đội bóng", '"Ha Noi", "Viettel", "Nam Dinh", "Thanh Hoa", "HAGL"', "HAGL"),
    ("sách trên kệ", '"Sapiens", "Atomic Habits", "Deep Work"', "Sapiens"), ("nhân viên ca tối", '"Khoa", "Ngan", "Phuc", "Thao"', "thao"),
    ("ngôn ngữ lập trình", '"C#", "Python", "Java", "Go", "Rust"', "Go")]])

T("r7a.5", "code", "t7a", "Danh sách đánh số: {{what}}", 1,
  task="Tạo `string[]` gồm 4 {{what}}: {{a}}, {{b}}, {{c}}, {{d}}. Dùng `for` với chỉ số để in có số thứ tự, cuối cùng in tổng số phần tử bằng `.Length`.",
  expect="1. {{a}}\n2. {{b}}\n3. {{c}}\n4. {{d}}\nTong cong: 4",
  hints=["`Console.WriteLine($\"{i + 1}. {ds[i]}\");` — chỉ số mảng bắt đầu từ 0."],
  sol='string[] ds = { "{{a}}", "{{b}}", "{{c}}", "{{d}}" };\nfor (int i = 0; i < ds.Length; i++)\n{\n    Console.WriteLine($"{i + 1}. {ds[i]}");\n}\nConsole.WriteLine($"Tong cong: {ds.Length}");',
  rows=[dict(what=w, a=a, b=b, c=c, d=d) for w, a, b, c, d in [
    ("việc cần làm", "Tra loi email", "Hop nhom", "Viet bao cao", "Hoc C#"), ("món ăn sáng", "Pho", "Banh mi", "Xoi", "Bun bo"),
    ("đồ mang đi cắm trại", "Leu", "Den pin", "Tui ngu", "Nuoc"), ("ứng dụng hay dùng", "Rider", "Chrome", "Zalo", "Spotify"),
    ("người trong nhóm", "Andrew", "Mai", "Tuan", "Lan"), ("quốc gia muốn đến", "Nhat Ban", "Han Quoc", "Uc", "Phap"),
    ("bài học tuần này", "Mang", "Chuoi", "Phuong thuc", "List"), ("phim muốn xem", "Mat Biec", "Bo Gia", "Lat Mat", "Nha Ba Nu")]])

T("r7a.6", "fix", "t7a", "Sửa lỗi vượt chỉ số: {{what}}", 1,
  task="Chương trình cộng {{what}} bị dừng với lỗi `IndexOutOfRangeException`. Sửa điều kiện vòng lặp.",
  starter='int[] a = { {{arr}} };\nint tong = 0;\nfor (int i = 0; i <= a.Length; i++)\n{\n    tong += a[i];\n}\nConsole.WriteLine($"Tong: {tong}");',
  expect="Tong: {{s}}",
  hints=["Chỉ số hợp lệ từ 0 đến `Length - 1`."],
  sol='int[] a = { {{arr}} };\nint tong = 0;\nfor (int i = 0; i < a.Length; i++)\n{\n    tong += a[i];\n}\nConsole.WriteLine($"Tong: {tong}");',
  derive=lambda r: dict(s=sum(ints(r["arr"]))),
  rows=[dict(what=w, arr=a) for w, a in [
    ("tiền chi tiêu tuần", "45, 120, 60, 33, 210, 90, 15"), ("số khách các bàn", "4, 2, 6, 3, 5"), ("km mỗi chặng", "12, 35, 8, 41"),
    ("lượt tải mỗi ngày", "230, 415, 198, 302, 276"), ("số câu đúng", "8, 9, 7, 10, 6, 9"), ("phút học mỗi ngày", "30, 45, 20, 60, 15"), ("sản phẩm mỗi ca", "87, 64, 39")]])

T("r7a.7", "code", "t7a", "In ngược: {{what}}", 1,
  task="Cho {{what}}: `string[] a = { {{arr}} };`. Dùng `for` chạy **từ cuối về đầu** để in thứ tự ngược lại trên một dòng, cách nhau bởi ` <- `.",
  expect="{{rev}}",
  hints=["`for (int i = a.Length - 1; i >= 0; i--)`; phần tử cuối không có ` <- ` theo sau (kiểm tra `i > 0`)."],
  sol='string[] a = { {{arr}} };\nfor (int i = a.Length - 1; i >= 0; i--)\n{\n    Console.Write(a[i]);\n    if (i > 0) Console.Write(" <- ");\n}\nConsole.WriteLine();',
  derive=lambda r: dict(rev=" <- ".join(reversed([x.strip().strip('"') for x in r["arr"].split(",")]))),
  rows=[dict(what=w, arr=a) for w, a in [
    ("các trạm xe buýt", '"Ben Thanh", "Nha Tho", "Dinh Doc Lap", "Cho Lon"'), ("các bước", '"Mo may", "Dang nhap", "Mo Rider", "Viet code"'),
    ("lịch sử trình duyệt", '"Google", "YouTube", "GitHub"'), ("các ga tàu", '"Sai Gon", "Nha Trang", "Da Nang", "Hue", "Ha Noi"'),
    ("các tầng", '"Tang 1", "Tang 2", "Tang 3"'), ("các phiên bản", '"v1.0", "v1.1", "v2.0", "v2.1"'), ("các món đã gọi", '"Goi cuon", "Lau", "Che"')]])

T("r7a.8", "code", "t7a", "Tăng giá cả mảng: {{what}}", 2,
  task="Giá {{what}} (nghìn): `int[] gia = { {{arr}} };`. Dùng `for` tăng **mỗi phần tử** thêm `{{p}}`% (số nguyên: `gia[i] = gia[i] * {{p100}} / 100`), rồi in mảng mới bằng `string.Join`.",
  expect="Gia cu: {{old}}\nGia moi: {{new}}",
  hints=["Sửa phần tử phải dùng `for` có chỉ số; `foreach` chỉ đọc."],
  sol='int[] gia = { {{arr}} };\nConsole.WriteLine("Gia cu: " + string.Join(", ", gia));\nfor (int i = 0; i < gia.Length; i++)\n{\n    gia[i] = gia[i] * {{p100}} / 100;\n}\nConsole.WriteLine("Gia moi: " + string.Join(", ", gia));',
  derive=lambda r: (lambda a, k: dict(old=", ".join(map(str, a)), new=", ".join(str(x * k // 100) for x in a), p100=k))(ints(r["arr"]), 100 + int(r["p"])),
  rows=[dict(what=w, arr=a, p=p) for w, a, p in [
    ("đồ uống", "29, 35, 45, 52", "10"), ("vé tàu", "420, 650, 890", "15"), ("phòng khách sạn", "500, 750, 1200, 2000", "20"),
    ("sách", "89, 120, 150, 210, 99", "5"), ("điện thoại", "3990, 5490, 8990", "8"), ("rau củ", "15, 22, 30, 18", "25"), ("khóa học", "990, 1500, 2500", "12")]])

# ============ t7b ============
def m2(s): return [ints(row) for row in s.split(" | ")]
def m2c(s): return ", ".join("{ " + row.strip() + " }" for row in s.split(" | "))

T("r7b.1", "code", "t7b", "Tổng theo hàng: {{what}}", 2,
  task="{{what}}: mảng 2 chiều 3 hàng × 4 cột (mỗi hàng là một {{rowname}}):\n```text\n{{show}}\n```\nDùng hai vòng `for` với `GetLength` in tổng của từng hàng.",
  expect="{{rowname}} 1: {{s1}}\n{{rowname}} 2: {{s2}}\n{{rowname}} 3: {{s3}}",
  hints=["`for (int r = 0; r < m.GetLength(0); r++) { int tong = 0; for (int c = 0; c < m.GetLength(1); c++) tong += m[r, c]; ... }`"],
  sol='int[,] m = { {{code}} };\nfor (int r = 0; r < m.GetLength(0); r++)\n{\n    int tong = 0;\n    for (int c = 0; c < m.GetLength(1); c++)\n    {\n        tong += m[r, c];\n    }\n    Console.WriteLine($"{{rowname}} {r + 1}: {tong}");\n}',
  derive=lambda r: (lambda m: dict(code=m2c(r["mat"]), show=" / ".join(" ".join(map(str, row)) for row in m), s1=sum(m[0]), s2=sum(m[1]), s3=sum(m[2])))(m2(r["mat"])),
  rows=[dict(what=w, rowname=n, mat=m) for w, n, m in [
    ("Doanh số 3 chi nhánh trong 4 quý", "Chi nhanh", "120, 135, 98, 160 | 88, 92, 110, 105 | 140, 150, 155, 170"),
    ("Điểm 3 học viên qua 4 bài", "Hoc vien", "7, 8, 9, 6 | 10, 9, 8, 9 | 5, 6, 7, 8"),
    ("Số khách 3 tầng nhà hàng trong 4 khung giờ", "Tang", "12, 30, 45, 20 | 8, 25, 40, 15 | 0, 18, 35, 22"),
    ("Sản lượng 3 máy trong 4 ca", "May", "200, 210, 190, 205 | 180, 175, 185, 190 | 220, 230, 215, 225"),
    ("Số bước của 3 người trong 4 ngày", "Nguoi", "8000, 9500, 7000, 12000 | 5000, 6000, 6500, 7000 | 11000, 10500, 9800, 12500"),
    ("Lượt xem 3 kênh trong 4 tuần", "Kenh", "1200, 1500, 1350, 1800 | 400, 520, 610, 700 | 2500, 2300, 2700, 3100"),
    ("Tiền điện 3 phòng trong 4 tháng", "Phong", "250, 310, 290, 275 | 180, 195, 210, 200 | 420, 455, 390, 410")]])

T("r7b.2", "code", "t7b", "Tổng theo cột: {{what}}", 2,
  task="{{what}}: mảng 2 hàng × 4 cột:\n```text\n{{show}}\n```\nIn tổng của **từng cột** (vòng ngoài chạy theo cột).",
  expect="{{colname}} 1: {{c1}}\n{{colname}} 2: {{c2}}\n{{colname}} 3: {{c3}}\n{{colname}} 4: {{c4}}",
  hints=["Đổi vai hai vòng: `for (int c = 0; c < m.GetLength(1); c++) { ... for (int r = 0; r < m.GetLength(0); r++) ... }`"],
  sol='int[,] m = { {{code}} };\nfor (int c = 0; c < m.GetLength(1); c++)\n{\n    int tong = 0;\n    for (int r = 0; r < m.GetLength(0); r++)\n    {\n        tong += m[r, c];\n    }\n    Console.WriteLine($"{{colname}} {c + 1}: {tong}");\n}',
  derive=lambda r: (lambda m: dict(code=m2c(r["mat"]), show=" / ".join(" ".join(map(str, row)) for row in m), **{f"c{j + 1}": m[0][j] + m[1][j] for j in range(4)}))(m2(r["mat"])),
  rows=[dict(what=w, colname=n, mat=m) for w, n, m in [
    ("Vé bán 4 suất chiếu ở 2 rạp", "Suat", "120, 95, 140, 180 | 80, 70, 110, 150"), ("Điểm 4 môn của 2 kỳ", "Mon", "7, 8, 6, 9 | 8, 8, 7, 10"),
    ("Số đơn 4 ngày của 2 shop", "Ngay", "35, 42, 28, 50 | 20, 18, 33, 41"), ("Giờ làm 4 tuần của 2 ca", "Tuan", "40, 38, 42, 45 | 36, 40, 39, 41"),
    ("Lít nước 4 khu trong 2 tháng", "Khu", "1500, 2200, 1800, 900 | 1650, 2100, 1750, 1000"), ("Khách 4 quầy trong 2 buổi", "Quay", "60, 45, 80, 30 | 75, 50, 90, 40"),
    ("Bàn thắng 4 cầu thủ trong 2 mùa", "Cau thu", "12, 8, 5, 3 | 15, 6, 9, 4")]])

T("r7b.3", "code", "t7b", "Ô lớn nhất: {{what}}", 2,
  task="{{what}}: mảng 3 × 3:\n```text\n{{show}}\n```\nTìm ô có giá trị lớn nhất và vị trí (hàng, cột đếm từ 1).",
  expect="Lon nhat: {{mx}} o hang {{r}}, cot {{c}}",
  hints=["Lưu `max`, `hangMax`, `cotMax`; cập nhật khi gặp ô lớn hơn (dùng `>` để giữ ô xuất hiện trước khi bằng nhau)."],
  sol='int[,] m = { {{code}} };\nint max = m[0, 0], hangMax = 0, cotMax = 0;\nfor (int r = 0; r < m.GetLength(0); r++)\n{\n    for (int c = 0; c < m.GetLength(1); c++)\n    {\n        if (m[r, c] > max)\n        {\n            max = m[r, c];\n            hangMax = r;\n            cotMax = c;\n        }\n    }\n}\nConsole.WriteLine($"Lon nhat: {max} o hang {hangMax + 1}, cot {cotMax + 1}");',
  derive=lambda r: (lambda m: (lambda best: dict(code=m2c(r["mat"]), show=" / ".join(" ".join(map(str, row)) for row in m), mx=best[0], r=best[1] + 1, c=best[2] + 1))(
        max(((m[i][j], i, j) for i in range(3) for j in range(3)), key=lambda t: (t[0], -t[1] * 3 - t[2]))))(m2(r["mat"])),
  rows=[dict(what=w, mat=m) for w, m in [
    ("Độ cao các ô trên bản đồ", "120, 340, 210 | 560, 180, 90 | 300, 410, 220"), ("Số cá bắt được ở các ô lưới", "3, 7, 2 | 5, 1, 9 | 4, 6, 8"),
    ("Nhiệt độ các phòng", "26, 28, 27 | 31, 29, 25 | 24, 30, 26"), ("Lượt click các nút", "15, 42, 8 | 33, 19, 27 | 50, 12, 38"),
    ("Doanh thu các kệ", "900, 450, 780 | 620, 1100, 340 | 560, 870, 990"), ("Điểm các câu hỏi", "4, 9, 6 | 9, 2, 7 | 5, 8, 3"),
    ("Số người ở các khu", "40, 25, 33 | 18, 47, 29 | 52, 11, 36"), ("Số sao các ô game", "3, 1, 2 | 2, 3, 3 | 1, 2, 1")]])

T("r7b.4", "code", "t7b", "Sơ đồ ghế trống: {{what}}", 2,
  task="Sơ đồ {{what}} là mảng `char[,]` 3 × 5, `'X'` là đã đặt, `'O'` là trống:\n```text\n{{show}}\n```\nIn lại sơ đồ (mỗi hàng một dòng, các ghế cách nhau dấu cách) rồi đếm số ghế trống.",
  expect="{{l1}}\n{{l2}}\n{{l3}}\nCon trong: {{free}} ghe",
  hints=["Khai báo: `char[,] ghe = { { 'X', 'O', ... }, ... };`", "Đếm: `if (ghe[r, c] == 'O') trong++;`"],
  sol='char[,] ghe = { {{code}} };\nint trong = 0;\nfor (int r = 0; r < ghe.GetLength(0); r++)\n{\n    for (int c = 0; c < ghe.GetLength(1); c++)\n    {\n        Console.Write(ghe[r, c] + " ");\n        if (ghe[r, c] == \'O\') trong++;\n    }\n    Console.WriteLine();\n}\nConsole.WriteLine($"Con trong: {trong} ghe");',
  derive=lambda r: (lambda rows: dict(code=", ".join("{ " + ", ".join(f"'{ch}'" for ch in row) + " }" for row in rows), show=" / ".join(rows),
                                      l1=" ".join(rows[0]), l2=" ".join(rows[1]), l3=" ".join(rows[2]), free=sum(row.count("O") for row in rows)))(r["seats"].split()),
  rows=[dict(what=w, seats=s) for w, s in [("rạp phim", "XXOOX OXXXO OOOXX"), ("xe khách", "XXXXO XOXOX OOXXX"), ("lớp học", "OOXXO XXXXX OXOXO"), ("máy bay mini", "XOXOX XXOOO XXXXX"),
                                           ("phòng hội thảo", "OOOOO XOXOX XXOOO"), ("nhà hát", "XXXXX XXXXX XXXXO"), ("quán cà phê", "OXOXO OXOXO OXOXO")]])

T("r7b.5", "code", "t7b", "Đường chéo: {{what}}", 2,
  task="{{what}}: ma trận vuông 3 × 3:\n```text\n{{show}}\n```\nTính tổng đường chéo chính (`m[i, i]`) và đường chéo phụ (`m[i, 2 - i]`) bằng **một** vòng `for`.",
  expect="Cheo chinh: {{d1}}\nCheo phu: {{d2}}",
  hints=["`for (int i = 0; i < 3; i++) { chinh += m[i, i]; phu += m[i, 2 - i]; }`"],
  sol='int[,] m = { {{code}} };\nint chinh = 0, phu = 0;\nfor (int i = 0; i < 3; i++)\n{\n    chinh += m[i, i];\n    phu += m[i, 2 - i];\n}\nConsole.WriteLine($"Cheo chinh: {chinh}");\nConsole.WriteLine($"Cheo phu: {phu}");',
  derive=lambda r: (lambda m: dict(code=m2c(r["mat"]), show=" / ".join(" ".join(map(str, row)) for row in m), d1=sum(m[i][i] for i in range(3)), d2=sum(m[i][2 - i] for i in range(3))))(m2(r["mat"])),
  rows=[dict(what=w, mat=m) for w, m in [
    ("Ô vuông kỳ diệu", "2, 7, 6 | 9, 5, 1 | 4, 3, 8"), ("Bảng điểm cờ caro", "1, 0, 2 | 0, 1, 2 | 2, 0, 1"), ("Lưới số tầng", "10, 20, 30 | 40, 50, 60 | 70, 80, 90"),
    ("Bảng xu", "5, 1, 3 | 2, 8, 4 | 6, 7, 9"), ("Ma trận ảnh", "255, 0, 128 | 64, 32, 16 | 8, 4, 2"), ("Bảng khoảng cách", "0, 12, 30 | 12, 0, 18 | 30, 18, 0"),
    ("Bảng sudoku nhỏ", "1, 2, 3 | 3, 1, 2 | 2, 3, 1")]])

T("r7b.6", "fix", "t7b", "Sửa nhầm hàng cột: {{what}}", 2,
  task="Chương trình in {{what}} (2 hàng × 4 cột) bị lỗi `IndexOutOfRangeException` vì dùng nhầm `GetLength`. Sửa lại.",
  starter='int[,] m = { {{code}} };\nfor (int r = 0; r < m.GetLength(1); r++)\n{\n    for (int c = 0; c < m.GetLength(0); c++)\n    {\n        Console.Write(m[r, c] + " ");\n    }\n    Console.WriteLine();\n}',
  expect="{{l1}}\n{{l2}}",
  hints=["`GetLength(0)` là số **hàng**, `GetLength(1)` là số **cột**."],
  sol='int[,] m = { {{code}} };\nfor (int r = 0; r < m.GetLength(0); r++)\n{\n    for (int c = 0; c < m.GetLength(1); c++)\n    {\n        Console.Write(m[r, c] + " ");\n    }\n    Console.WriteLine();\n}',
  derive=lambda r: (lambda m: dict(code=m2c(r["mat"]), l1=" ".join(map(str, m[0])), l2=" ".join(map(str, m[1]))))(m2(r["mat"])),
  rows=[dict(what=w, mat=m) for w, m in [
    ("lịch trực (mã người)", "1, 2, 3, 1 | 2, 3, 1, 2"), ("số hàng 2 kệ", "12, 8, 15, 6 | 9, 11, 4, 20"), ("điểm 2 đội 4 hiệp", "25, 22, 18, 30 | 20, 27, 24, 19"),
    ("giá 2 shop 4 món", "35, 40, 29, 55 | 38, 36, 31, 50"), ("nhiệt độ sáng/chiều 4 ngày", "24, 25, 23, 26 | 33, 34, 31, 35"), ("số xe 2 làn 4 giờ", "120, 340, 410, 200 | 95, 280, 390, 150"),
    ("lượt mượn 2 thư viện 4 tháng", "300, 280, 350, 410 | 150, 175, 160, 190")]])

T("r7b.7", "code", "t7b", "Truy cập ô cụ thể: {{what}}", 1,
  task="{{what}}: `int[,] m = { {{code}} };` (2 hàng × 3 cột). In số hàng, số cột (dùng `GetLength`), giá trị ô hàng 2 cột 3, rồi **sửa** ô hàng 1 cột 2 thành `{{nv}}` và in ô đó.",
  expect="So hang: 2\nSo cot: 3\nO [2,3]: {{v23}}\nO [1,2] moi: {{nv}}",
  hints=["Hàng 2 cột 3 (đếm từ 1) là `m[1, 2]` (đếm từ 0)."],
  sol='int[,] m = { {{code}} };\nConsole.WriteLine($"So hang: {m.GetLength(0)}");\nConsole.WriteLine($"So cot: {m.GetLength(1)}");\nConsole.WriteLine($"O [2,3]: {m[1, 2]}");\nm[0, 1] = {{nv}};\nConsole.WriteLine($"O [1,2] moi: {m[0, 1]}");',
  derive=lambda r: (lambda m: dict(code=m2c(r["mat"]), v23=m[1][2]))(m2(r["mat"])),
  rows=[dict(what=w, mat=m, nv=n) for w, m, n in [
    ("Bảng giá vé 2 hạng × 3 tuyến", "450, 620, 900 | 800, 1100, 1500", "650"), ("Kho 2 dãy × 3 kệ", "30, 45, 12 | 8, 60, 25", "50"), ("Lịch phòng 2 tầng × 3 phòng", "1, 0, 1 | 0, 0, 1", "1"),
    ("Điểm 2 lớp × 3 môn", "7, 8, 6 | 9, 7, 8", "9"), ("Sản lượng 2 nhà máy × 3 tháng", "500, 520, 480 | 610, 590, 630", "540"), ("Bảng chấm công 2 người × 3 ngày", "8, 8, 7 | 6, 8, 8", "9"),
    ("Số khách 2 ngày × 3 ca", "40, 85, 60 | 55, 90, 70", "88")]])

# ============ Tong hop Level 7 ============
def report(r):
    names = [x.strip() for x in r["names"].split(",")]; sc = ints(r["scores"])
    best = max(range(len(sc)), key=lambda i: (sc[i], -i))
    passed = [n for n, s in zip(names, sc) if s >= int(r["t"])]
    return dict(namesC=", ".join(f'"{n}"' for n in names), avg=fmt(round(sum(sc) / len(sc), 2)), best=f"{names[best]} ({sc[best]})", passed=", ".join(passed), np=len(passed), n=len(sc))

T("r7x.1", "code", "t5a+t6a+t7a", "Tổng hợp L7 · Báo cáo {{what}}", 3,
  task=("{{what}}: hai mảng song song `string[] ten = { ... }` ({{names}}) và `int[] diem = { {{scores}} }`. In:\n"
        "- Trung bình (làm tròn 2 chữ số bằng `Math.Round`)\n- Người cao nhất và điểm (nếu bằng nhau lấy người đứng trước)\n"
        "- Danh sách người đạt (≥ {{t}}) nối bằng `string.Join`, và số người đạt / tổng"),
  expect="Trung binh: {{avg}}\nCao nhat: {{best}}\nDat: {{passed}}\nSo nguoi dat: {{np}}/{{n}}",
  hints=["Danh sách đạt: dùng mảng `string[] dat = new string[ten.Length];` và biến đếm, rồi `string.Join(\", \", dat, 0, soDat)`.", "Hoặc ghép chuỗi trong vòng lặp với dấu phẩy khi đã có phần tử trước."],
  sol=('string[] ten = { {{namesC}} };\nint[] diem = { {{scores}} };\nint tong = 0, iMax = 0, soDat = 0;\nstring[] dat = new string[ten.Length];\nfor (int i = 0; i < diem.Length; i++)\n{\n    tong += diem[i];\n'
       '    if (diem[i] > diem[iMax]) iMax = i;\n    if (diem[i] >= {{t}})\n    {\n        dat[soDat] = ten[i];\n        soDat++;\n    }\n}\n'
       'Console.WriteLine($"Trung binh: {Math.Round((double)tong / diem.Length, 2)}");\nConsole.WriteLine($"Cao nhat: {ten[iMax]} ({diem[iMax]})");\nConsole.WriteLine("Dat: " + string.Join(", ", dat, 0, soDat));\nConsole.WriteLine($"So nguoi dat: {soDat}/{diem.Length}");'),
  derive=report,
  rows=[dict(what=w, names=n, scores=s, t=t) for w, n, s, t in [
    ("điểm thi C#", "An, Binh, Chi, Dung, Hoa", "78, 92, 45, 88, 67", "70"), ("doanh số nhân viên", "Lan, Minh, Tuan, Vy", "120, 85, 140, 140", "100"),
    ("thành tích chạy (điểm)", "Khoa, Linh, Phuc, Quan, Thao, Uyen", "55, 72, 90, 48, 81, 66", "60"), ("điểm KPI", "Hung, Ngoc, Son", "88, 91, 79", "85"),
    ("điểm game", "Bao, Cuong, Dat, Giang, Hai", "1500, 2300, 980, 2300, 1750", "1600"), ("điểm rèn luyện", "Kim, Long, Mai, Nam", "92, 64, 77, 85", "80"),
    ("số sách đã đọc", "Oanh, Phat, Quy, Rin, Sang", "12, 5, 9, 15, 7", "8")]])
