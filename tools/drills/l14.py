"""Level 14 - Delegate, lambda, LINQ: t14a (Func/Action/lambda), t14b (LINQ co ban), t14c (GroupBy, thuc thi tre)"""
from lib import T
from collections import OrderedDict

def fmt(x):
    if float(x).is_integer(): return str(int(x))
    return repr(float(x))

def ints(s): return [int(x) for x in s.split(",")]

# Du lieu doi tuong: class {{C}} { string Ten; string {{K}}; int {{V}} }
DATA = [
    # what, C, K(nhom), V(so), Klabel, Vlabel, items "ten:nhom:so;..."
    ("sản phẩm", "SanPham", "DanhMuc", "Gia", "danh muc", "gia", "Ban phim:PhuKien:890;Chuot:PhuKien:350;Man hinh:ManHinh:4590;Tai nghe:PhuKien:1290;Laptop:MayTinh:15490;Man 4K:ManHinh:8990"),
    ("học viên", "HocVien", "Lop", "Diem", "lop", "diem", "Mai:CS01:85;Tuan:CS02:72;Lan:CS01:91;Hung:CS02:64;Vy:CS03:88;Khoa:CS01:79"),
    ("nhân viên", "NhanVien", "PhongBan", "Luong", "phong ban", "luong", "Hung:KyThuat:25;Thao:NhanSu:18;Son:KyThuat:30;Ngoc:KeToan:20;Phuc:KyThuat:22;Lan:NhanSu:19"),
    ("đơn hàng", "DonHang", "ThanhPho", "TongTien", "thanh pho", "tong tien", "DH01:HaNoi:450;DH02:TPHCM:1200;DH03:DaNang:300;DH04:TPHCM:780;DH05:HaNoi:150;DH06:TPHCM:990"),
    ("bài hát", "BaiHat", "TheLoai", "LuotNghe", "the loai", "luot nghe", "Bai A:Pop:1200;Bai B:Rock:560;Bai C:Pop:8900;Bai D:Jazz:430;Bai E:Rock:2100;Bai F:Pop:3300"),
    ("chuyến bay", "ChuyenBay", "HangBay", "GiaVe", "hang bay", "gia ve", "VN123:Vietnam:1890;VJ456:Vietjet:990;QH789:Bamboo:1450;VN321:Vietnam:2200;VJ654:Vietjet:1150;QH987:Bamboo:1300"),
    ("cầu thủ", "CauThu", "Doi", "BanThang", "doi", "ban thang", "Hai:HaNoi:7;Linh:BinhDuong:11;Toan:HAGL:9;Hung:HaNoi:4;Phuong:HAGL:6;Duc:BinhDuong:3"),
    ("phòng khách sạn", "Phong", "LoaiPhong", "GiaDem", "loai phong", "gia dem", "P101:Don:500;P102:Doi:750;P201:Don:550;P202:Suite:2000;P301:Doi:800;P302:Suite:2400"),
]

def parse(items): return [(a, b, int(c)) for a, b, c in (x.split(":") for x in items.split(";"))]

def drow(d):
    w, C, K, V, kl, vl, it = d
    L = parse(it)
    return dict(what=w, C=C, K=K, V=V, kl=kl, vl=vl, items=it,
                listC=", ".join(f'new {C} {{ Ten = "{a}", {K} = "{b}", {V} = {c} }}' for a, b, c in L),
                table=" / ".join(f"{a} ({b}, {c})" for a, b, c in L))
DR = [drow(d) for d in DATA]
CLASS = 'class {{C}}\n{\n    public string Ten { get; set; } = "";\n    public string {{K}} { get; set; } = "";\n    public int {{V}} { get; set; }\n}'
HEAD = 'var ds = new List<{{C}}>\n{\n    {{listC}}\n};\n'

# ============ t14a ============
T("r14a.1", "code", "t14a", "Lưu hàm vào biến: {{what}}", 1,
  task="Tạo 3 biến `Func<int, int>` bằng lambda: `{{n1}}` ({{d1}}), `{{n2}}` ({{d2}}), `{{n3}}` ({{d3}}). Gọi cả ba với giá trị `{{x}}`.",
  expect="{{n1}}({{x}}) = {{r1}}\n{{n2}}({{x}}) = {{r2}}\n{{n3}}({{x}}) = {{r3}}",
  hints=["`Func<int, int> {{n1}} = x => {{e1}};`"],
  sol='Func<int, int> {{n1}} = x => {{e1}};\nFunc<int, int> {{n2}} = x => {{e2}};\nFunc<int, int> {{n3}} = x => {{e3}};\nConsole.WriteLine($"{{n1}}({{x}}) = {{{n1}}({{x}})}");\nConsole.WriteLine($"{{n2}}({{x}}) = {{{n2}}({{x}})}");\nConsole.WriteLine($"{{n3}}({{x}}) = {{{n3}}({{x}})}");',
  derive=lambda r: {f"r{i}": eval(r[f"e{i}"].replace("/", "//"), {}, dict(x=int(r["x"]))) for i in (1, 2, 3)},
  rows=[dict(what=w, x=x, n1=n1, d1=d1, e1=e1, n2=n2, d2=d2, e2=e2, n3=n3, d3=d3, e3=e3) for w, x, n1, d1, e1, n2, d2, e2, n3, d3, e3 in [
    ("tính giá", "200000", "congVat", "cộng 10%", "x + x / 10", "giam", "giảm 50000", "x - 50000", "nhanDoi", "nhân 2", "x * 2"),
    ("đổi thời gian", "150", "raGio", "phút ra giờ", "x / 60", "phutLe", "phút lẻ", "x % 60", "raGiay", "phút ra giây", "x * 60"),
    ("tính điểm", "7", "nhanHeSo", "nhân hệ số 3", "x * 3", "congThuong", "cộng 2", "x + 2", "binhPhuong", "bình phương", "x * x"),
    ("chữ số", "4827", "soCuoi", "chữ số cuối", "x % 10", "boSoCuoi", "bỏ chữ số cuối", "x / 10", "soDau", "chữ số đầu", "x / 1000"),
    ("đổi tiền", "35", "raVnd", "USD ra nghìn VND", "x * 25", "phiDoi", "phí 1 USD", "x - 1", "raXu", "USD ra cent", "x * 100"),
    ("nhiệt độ", "30", "raF", "C ra F", "x * 9 / 5 + 32", "tang5", "tăng 5 độ", "x + 5", "giam10", "giảm 10 độ", "x - 10"),
    ("chia nhóm", "47", "soNhom", "số nhóm 5 người", "x / 5", "conDu", "người dư", "x % 5", "soCap", "số cặp", "x / 2"),
    ("tiết kiệm", "12", "tienNam", "tháng ra năm (×12 triệu)", "x * 12", "tienQuy", "1 quý", "x * 3", "tienTuan", "1 tuần (÷4)", "x / 4")]])

T("r14a.2", "code", "t14a", "Action in lời chào: {{what}}", 1,
  task="Tạo `Action<string> {{n}} = ten => ...` in `{{tpl_t}}`. Gọi `{{n}}` cho 3 tên trong mảng `{ {{namesC}} }` bằng `foreach`.",
  expect="{{l1}}\n{{l2}}\n{{l3}}",
  hints=["`Action` là hàm không trả về: thân lambda là một lệnh `Console.WriteLine(...)`."],
  sol='Action<string> {{n}} = ten => Console.WriteLine($"{{tpl}}");\nstring[] ds = { {{namesC}} };\nforeach (string t in ds) {{n}}(t);',
  derive=lambda r: (lambda N: dict(namesC=", ".join(f'"{x}"' for x in N), tpl_t=r["tpl"].replace("{ten}", "<ten>"), **{f"l{i + 1}": r["tpl"].replace("{ten}", x) for i, x in enumerate(N)}))(r["names"].split(", ")),
  rows=[dict(what=w, n=n, tpl=t, names=s) for w, n, t, s in [
    ("chào khách", "chao", "Xin chao {ten}!", "Lan, Minh, Hoa"), ("gọi tên vào phòng", "goiTen", "Moi {ten} vao phong kham", "Ba Nam, Co Thu, Anh Duc"),
    ("chúc mừng", "chucMung", "Chuc mung {ten} da hoan thanh!", "Tuan, Vy, Khoa"), ("nhắc nộp bài", "nhac", "{ten} oi, nho nop bai nhe", "An, Binh, Chi"),
    ("thông báo trúng thưởng", "trungThuong", "*** {ten} trung thuong ***", "Hung, Ngoc, Son"), ("điểm danh", "diemDanh", "{ten}: co mat", "Mai, Phuc, Quan"),
    ("tạm biệt", "tamBiet", "Tam biet {ten}, hen gap lai", "Oanh, Phat, Quy")]])

T("r14a.3", "code", "t14a", "Truyền hàm vào hàm: {{what}}", 2,
  task="Viết `static int TinhToan(Func<int, int, int> f, int a, int b) => f(a, b);`. Gọi với 3 lambda khác nhau cho cặp `{{a}}`, `{{b}}`: {{d1}}, {{d2}}, {{d3}}.",
  expect="{{k1}}: {{r1}}\n{{k2}}: {{r2}}\n{{k3}}: {{r3}}",
  hints=["Lambda 2 tham số: `(x, y) => x + y`."],
  sol='Console.WriteLine($"{{k1}}: {TinhToan((x, y) => {{e1}}, {{a}}, {{b}})}");\nConsole.WriteLine($"{{k2}}: {TinhToan((x, y) => {{e2}}, {{a}}, {{b}})}");\nConsole.WriteLine($"{{k3}}: {TinhToan((x, y) => {{e3}}, {{a}}, {{b}})}");\n\nstatic int TinhToan(Func<int, int, int> f, int a, int b) => f(a, b);',
  derive=lambda r: {f"r{i}": eval(r[f"e{i}"].replace("/", "//").replace("Math.Max", "max").replace("Math.Min", "min"), {}, dict(x=int(r["a"]), y=int(r["b"]))) for i in (1, 2, 3)},
  rows=[dict(what=w, a=a, b=b, k1=k1, d1=d1, e1=e1, k2=k2, d2=d2, e2=e2, k3=k3, d3=d3, e3=e3) for w, a, b, k1, d1, e1, k2, d2, e2, k3, d3, e3 in [
    ("hai số", "17", "5", "Tong", "tổng", "x + y", "Tich", "tích", "x * y", "Du", "số dư", "x % y"),
    ("hai giá", "350", "420", "Lon hon", "giá lớn hơn", "Math.Max(x, y)", "Nho hon", "giá nhỏ hơn", "Math.Min(x, y)", "Chenh", "chênh lệch", "Math.Max(x, y) - Math.Min(x, y)"),
    ("số lượng và đơn giá", "3", "45000", "Thanh tien", "thành tiền", "x * y", "Them 1 mon", "thêm một phần", "(x + 1) * y", "Giam 10%", "giảm 10%", "x * y * 90 / 100"),
    ("giờ và phút", "2", "35", "Tong phut", "tổng phút", "x * 60 + y", "Con lai den 3 gio", "phút còn lại đến 3 giờ", "180 - (x * 60 + y)", "Gio tron", "giờ tròn", "x + y / 60"),
    ("dài và rộng", "12", "8", "Dien tich", "diện tích", "x * y", "Chu vi", "chu vi", "(x + y) * 2", "Canh lon", "cạnh lớn", "Math.Max(x, y)"),
    ("điểm hai hiệp", "45", "52", "Tong diem", "tổng", "x + y", "Hieu so", "hiệu", "y - x", "Trung binh", "trung bình (chia nguyên)", "(x + y) / 2"),
    ("tiền và mệnh giá", "950", "200", "So to", "số tờ", "x / y", "Tien le", "tiền lẻ", "x % y", "Can them", "cần thêm để đủ tờ tiếp", "y - x % y")]])

T("r14a.4", "code", "t14a", "Hàm nhận điều kiện: {{what}}", 2,
  task="Viết `static int Dem(int[] a, Func<int, bool> dieuKien)` đếm phần tử thỏa điều kiện. Với mảng {{what}} `{ {{arr}} }`, gọi `Dem` 3 lần: {{d1}}; {{d2}}; {{d3}}.",
  expect="{{k1}}: {{r1}}\n{{k2}}: {{r2}}\n{{k3}}: {{r3}}",
  hints=["`foreach (int x in a) if (dieuKien(x)) dem++;`"],
  sol='int[] a = { {{arr}} };\nConsole.WriteLine($"{{k1}}: {Dem(a, x => {{c1}})}");\nConsole.WriteLine($"{{k2}}: {Dem(a, x => {{c2}})}");\nConsole.WriteLine($"{{k3}}: {Dem(a, x => {{c3}})}");\n\nstatic int Dem(int[] a, Func<int, bool> dieuKien)\n{\n    int dem = 0;\n    foreach (int x in a) if (dieuKien(x)) dem++;\n    return dem;\n}',
  derive=lambda r: {f"r{i}": sum(1 for x in ints(r["arr"]) if eval(r[f"c{i}"].replace("&&", " and ").replace("||", " or "), {}, dict(x=x))) for i in (1, 2, 3)},
  rows=[dict(what=w, arr=a, k1=k1, d1=d1, c1=c1, k2=k2, d2=d2, c2=c2, k3=k3, d3=d3, c3=c3) for w, a, k1, d1, c1, k2, d2, c2, k3, d3, c3 in [
    ("điểm", "45, 78, 92, 50, 33, 67, 88", "Dat", "≥ 50", "x >= 50", "Gioi", "≥ 85", "x >= 85", "Rot", "< 50", "x < 50"),
    ("nhiệt độ", "28, 35, 31, 37, 30, 36, 24", "Nong", "> 34", "x > 34", "De chiu", "từ 25 đến 32", "x >= 25 && x <= 32", "Mat", "< 25", "x < 25"),
    ("tuổi", "12, 18, 25, 16, 40, 17, 65", "Tre em", "< 16", "x < 16", "Lao dong", "16 đến 60", "x >= 16 && x <= 60", "Cao tuoi", "> 60", "x > 60"),
    ("số đơn", "15, 42, 8, 33, 50, 27, 0", "Chan", "chẵn", "x % 2 == 0", "Nhieu", "≥ 30", "x >= 30", "Khong co don", "= 0", "x == 0"),
    ("tốc độ", "55, 62, 48, 71, 60, 66, 80", "Vi pham", "> 60", "x > 60", "Nghiem trong", "> 75", "x > 75", "Dung luat", "≤ 60", "x <= 60"),
    ("số bước", "9500, 12000, 7800, 10000, 15300, 4000", "Dat muc tieu", "≥ 10000", "x >= 10000", "It", "< 5000", "x < 5000", "Trung binh", "5000 đến 9999", "x >= 5000 && x < 10000"),
    ("giá (nghìn)", "120, 350, 99, 480, 250, 610, 45", "Re", "< 100", "x < 100", "Vua", "100 đến 400", "x >= 100 && x <= 400", "Dat", "> 400", "x > 400")]])

T("r14a.5", "code", "t14a", "Chuỗi xử lý bằng danh sách hàm: {{what}}", 2,
  task="Tạo `List<Func<int, int>>` gồm 3 bước {{what}}: {{d1}} → {{d2}} → {{d3}}. Bắt đầu từ `{{x}}`, dùng `foreach` áp dụng lần lượt từng hàm và in giá trị sau mỗi bước.",
  expect="Buoc 1: {{r1}}\nBuoc 2: {{r2}}\nBuoc 3: {{r3}}",
  hints=["`int gt = {{x}}; foreach (var f in cacBuoc) { gt = f(gt); ... }`"],
  sol='var cacBuoc = new List<Func<int, int>> { x => {{e1}}, x => {{e2}}, x => {{e3}} };\nint gt = {{x}};\nint buoc = 1;\nforeach (var f in cacBuoc)\n{\n    gt = f(gt);\n    Console.WriteLine($"Buoc {buoc}: {gt}");\n    buoc++;\n}',
  derive=lambda r: (lambda f: (lambda a: (lambda b: dict(r1=a, r2=b, r3=f(r["e3"], b)))(f(r["e2"], a)))(f(r["e1"], int(r["x"]))))(lambda e, v: eval(e.replace("/", "//"), {}, dict(x=v))),
  rows=[dict(what=w, x=x, d1=d1, e1=e1, d2=d2, e2=e2, d3=d3, e3=e3) for w, x, d1, e1, d2, e2, d3, e3 in [
    ("tính giá bán", "100000", "nhân 2 số lượng", "x * 2", "giảm 10%", "x * 90 / 100", "cộng ship 30000", "x + 30000"),
    ("xử lý điểm", "6", "cộng 2", "x + 2", "nhân 10", "x * 10", "trừ phạt 5", "x - 5"),
    ("đổi đơn vị", "7200", "giây ra phút", "x / 60", "trừ 20 phút nghỉ", "x - 20", "phút ra giờ", "x / 60"),
    ("nấu ăn", "4", "nhân 3 khẩu phần", "x * 3", "cộng 2 phần dự phòng", "x + 2", "chia 2 nồi", "x / 2"),
    ("tăng trưởng", "1000", "tăng 50%", "x * 150 / 100", "tăng 20%", "x * 120 / 100", "trừ 300", "x - 300"),
    ("số bí mật", "13", "bình phương", "x * x", "lấy dư 100", "x % 100", "cộng 7", "x + 7"),
    ("ngân sách", "50000", "trừ tiền nhà 20000", "x - 20000", "để dành 30%", "x * 70 / 100", "chia 4 tuần", "x / 4")]])

T("r14a.6", "fix", "t14a", "Sửa sai kiểu Func: {{what}}", 1,
  task="Chương trình {{what}} không biên dịch: lambda trả về `bool` nhưng biến khai báo `Func<int, int>`. Sửa kiểu của biến.",
  starter='Func<int, int> {{n}} = x => {{cond}};\nint[] a = { {{arr}} };\nforeach (int x in a) Console.WriteLine($"{x}: {{{n}}(x)}");',
  expect="{{lines}}",
  hints=["`Func<vào, ra>`: kiểu cuối cùng là kiểu trả về."],
  sol='Func<int, bool> {{n}} = x => {{cond}};\nint[] a = { {{arr}} };\nforeach (int x in a) Console.WriteLine($"{x}: {{{n}}(x)}");',
  derive=None, rows=[])

T("r14a.7", "code", "t14a", "Action hai tham số: {{what}}", 1,
  task="Tạo `Action<string, int> inDong = (ten, so) => ...` in `{{tpl_t}}`. Dùng `for` gọi `inDong` cho 3 cặp từ hai mảng song song `{ {{namesC}} }` và `{ {{nums}} }`.",
  expect="{{l1}}\n{{l2}}\n{{l3}}",
  hints=["`for (int i = 0; i < ten.Length; i++) inDong(ten[i], so[i]);`"],
  sol='Action<string, int> inDong = (ten, so) => Console.WriteLine($"{{tpl}}");\nstring[] ten = { {{namesC}} };\nint[] so = { {{nums}} };\nfor (int i = 0; i < ten.Length; i++) inDong(ten[i], so[i]);',
  derive=lambda r: (lambda N, S: dict(namesC=", ".join(f'"{x}"' for x in N), tpl_t=r["tpl"].replace("{ten}", "<ten>").replace("{so}", "<so>"),
                                      **{f"l{i + 1}": r["tpl"].replace("{ten}", N[i]).replace("{so}", S[i]) for i in range(3)}))(r["names"].split(", "), r["nums"].split(", ")),
  rows=[dict(what=w, tpl=t, names=n, nums=s) for w, t, n, s in [
    ("bảng điểm", "{ten}: {so} diem", "Lan, Minh, Hoa", "9, 7, 10"), ("tồn kho", "[{ten}] con {so}", "But, Vo, Thuoc", "120, 45, 8"), ("bảng xếp hạng", "#{so} {ten}", "Viet Nam, Thai Lan, Malaysia", "1, 2, 3"),
    ("lịch hẹn", "{so}h - {ten}", "Nha si, Hop nhom, Gym", "9, 14, 18"), ("số áo", "{ten} mac ao so {so}", "Hai, Linh, Toan", "19, 22, 9"), ("số phòng", "{ten} o phong {so}", "Ong Tam, Ba Hoa, Chi Ly", "1208, 305, 702"),
    ("tuổi", "{ten} ({so} tuoi)", "Bo, Me, Em", "56, 53, 21")]])

# ============ t14b ============
T("r14b.1", "code", "t14b", "Lọc bằng Where: {{what}}", 1,
  task="Danh sách {{what}}: `new List<int> { {{arr}} }`. Dùng LINQ `Where` lấy các giá trị **{{cond_t}}**, `ToList()`, in danh sách và số lượng (`Count`).",
  expect="{{lst}}\nSo luong: {{n}}",
  hints=["`var kq = ds.Where(x => {{cond}}).ToList();`"],
  sol='var ds = new List<int> { {{arr}} };\nvar kq = ds.Where(x => {{cond}}).ToList();\nConsole.WriteLine(string.Join(", ", kq));\nConsole.WriteLine($"So luong: {kq.Count}");',
  derive=lambda r: (lambda k: dict(lst=", ".join(map(str, k)), n=len(k)))([x for x in ints(r["arr"]) if eval(r["cond"].replace("&&", " and ").replace("||", " or "), {}, dict(x=x))]),
  rows=[dict(what=w, arr=a, cond=c, cond_t=t) for w, a, c, t in [
    ("điểm", "7, 9, 4, 10, 6, 8, 3", "x >= 7", "≥ 7"), ("giá (nghìn)", "120, 350, 99, 480, 250, 45", "x < 200", "< 200"), ("số bước", "9500, 12000, 7800, 10000, 15300", "x >= 10000", "≥ 10000"),
    ("năm sinh", "1990, 2005, 1985, 2010, 1999, 2001", "x >= 2000", "từ 2000"), ("số đơn", "15, 42, 8, 33, 50, 27", "x % 2 == 1", "lẻ"), ("nhiệt độ", "28, 35, 31, 37, 30, 36", "x >= 30 && x <= 35", "từ 30 đến 35"),
    ("số trang", "320, 180, 464, 250, 96, 512", "x > 300", "> 300"), ("tuổi", "12, 18, 25, 16, 40, 17", "x < 18", "< 18")]])

T("r14b.2", "code", "t14b", "Biến đổi bằng Select: {{what}}", 1,
  task="Danh sách {{what}} `new List<int> { {{arr}} }`. Dùng `Select` để {{desc}} (`{{expr}}`), in danh sách mới bằng `string.Join(\" | \", ...)`.",
  expect="{{res}}",
  hints=["`ds.Select(x => {{expr}})`"],
  sol='var ds = new List<int> { {{arr}} };\nvar moi = ds.Select(x => {{expr}});\nConsole.WriteLine(string.Join(" | ", moi));',
  derive=lambda r: dict(res=" | ".join(str(eval(r["py"], {}, dict(x=x))) for x in ints(r["arr"]))),
  rows=[dict(what=w, arr=a, desc=d, expr=e, py=p) for w, a, d, e, p in [
    ("giá (nghìn)", "100, 250, 80, 1200", "cộng VAT 10%", "x + x / 10", "x + x // 10"), ("phút", "90, 45, 130, 60", "đổi ra chuỗi giờ:phút", "$\"{x / 60}h{x % 60}\"", 'f"{x // 60}h{x % 60}"'),
    ("điểm", "7, 9, 4, 10", "đổi ra chữ Dat/Truot (≥ 5)", "x >= 5 ? \"Dat\" : \"Truot\"", '"Dat" if x >= 5 else "Truot"'), ("số", "3, 7, 12, 5", "bình phương", "x * x", "x * x"),
    ("km", "5, 21, 42, 10", "đổi ra mét", "x * 1000", "x * 1000"), ("số tiền (nghìn)", "1500, 250, 99, 12000", "thêm chữ k", "$\"{x}k\"", 'f"{x}k"'),
    ("nhiệt độ C", "0, 25, 37, 100", "đổi ra F (chia nguyên)", "x * 9 / 5 + 32", "x * 9 // 5 + 32")]])

T("r14b.3", "code", "t14b", "Sắp xếp đối tượng: {{what}}", 2,
  task="Danh sách {{what}} (class `{{C}}` có `Ten`, `{{K}}`, `{{V}}`):\n```text\n{{table}}\n```\nIn tên theo thứ tự `{{V}}` **giảm dần**, cùng `{{V}}` thì theo `Ten` tăng dần (`OrderByDescending` + `ThenBy`).",
  expect="{{res}}",
  hints=["`ds.OrderByDescending(x => x.{{V}}).ThenBy(x => x.Ten)`"],
  sol=HEAD + 'foreach (var x in ds.OrderByDescending(x => x.{{V}}).ThenBy(x => x.Ten))\n{\n    Console.Write(x.Ten + "; ");\n}\nConsole.WriteLine();\n\n' + CLASS,
  derive=lambda r: dict(res="; ".join(a for a, b, c in sorted(parse(r["items"]), key=lambda t: (-t[2], t[1 - 1]))) + ";"),
  rows=DR)

T("r14b.4", "code", "t14b", "Thống kê: {{what}}", 1,
  task="Danh sách {{what}}:\n```text\n{{table}}\n```\nDùng LINQ in `Count`, `Sum`, `Average` (`:F1`), `Max`, `Min` của `{{V}}`.",
  expect="So luong: {{n}}\nTong: {{s}}\nTrung binh: {{avg}}\nLon nhat: {{mx}}\nNho nhat: {{mn}}",
  hints=["`ds.Sum(x => x.{{V}})`, `ds.Average(x => x.{{V}})`..."],
  sol=HEAD + 'Console.WriteLine($"So luong: {ds.Count()}");\nConsole.WriteLine($"Tong: {ds.Sum(x => x.{{V}})}");\nConsole.WriteLine($"Trung binh: {ds.Average(x => x.{{V}}):F1}");\nConsole.WriteLine($"Lon nhat: {ds.Max(x => x.{{V}})}");\nConsole.WriteLine($"Nho nhat: {ds.Min(x => x.{{V}})}");\n\n' + CLASS,
  derive=lambda r: (lambda v: dict(n=len(v), s=sum(v), avg=f"{sum(v) / len(v):.1f}", mx=max(v), mn=min(v)))([c for a, b, c in parse(r["items"])]),
  rows=DR[:7])

T("r14b.5", "code", "t14b", "Tìm với First và Any: {{what}}", 2,
  task="Danh sách {{what}}:\n```text\n{{table}}\n```\nIn: (1) tên của mục **đầu tiên** có `{{V}} > {{t}}` (`First`), (2) có mục nào `{{K}} == \"{{g}}\"` không (`Any`), (3) có mục nào `{{V}} > {{big}}` không (`Any`).",
  expect="Dau tien > {{t}}: {{first}}\nCo {{g}}: {{any1}}\nCo > {{big}}: {{any2}}",
  hints=["`ds.First(x => x.{{V}} > {{t}}).Ten`"],
  sol=HEAD + 'Console.WriteLine($"Dau tien > {{t}}: {ds.First(x => x.{{V}} > {{t}}).Ten}");\nConsole.WriteLine($"Co {{g}}: {ds.Any(x => x.{{K}} == "{{g}}")}");\nConsole.WriteLine($"Co > {{big}}: {ds.Any(x => x.{{V}} > {{big}})}");\n\n' + CLASS,
  derive=lambda r: (lambda L: dict(first=next(a for a, b, c in L if c > int(r["t"])), any1=str(any(b == r["g"] for a, b, c in L)), any2=str(any(c > int(r["big"]) for a, b, c in L))))(parse(r["items"])),
  rows=[dict(r, t=t, g=g, big=b) for r, (t, g, b) in zip(DR, [("1000", "ManHinh", "20000"), ("80", "CS04", "90"), ("20", "KeToan", "28"), ("500", "TPHCM", "1000"),
                                                             ("1000", "Jazz", "10000"), ("1500", "Bamboo", "2000"), ("5", "SLNA", "10")])])

T("r14b.6", "code", "t14b", "Chuỗi LINQ: {{what}}", 2,
  task="Danh sách {{what}}:\n```text\n{{table}}\n```\nViết **một chuỗi** LINQ: lọc `{{K}} == \"{{g}}\"`, sắp `{{V}}` giảm dần, `Select` ra chuỗi `\"<Ten> (<{{V}}>)\"`, rồi in bằng `string.Join(\", \", ...)`.",
  expect="{{res}}",
  hints=["`ds.Where(...).OrderByDescending(...).Select(x => $\"{x.Ten} ({x.{{V}}})\")`"],
  sol=HEAD + 'var kq = ds.Where(x => x.{{K}} == "{{g}}")\n           .OrderByDescending(x => x.{{V}})\n           .Select(x => $"{x.Ten} ({x.{{V}}})");\nConsole.WriteLine(string.Join(", ", kq));\n\n' + CLASS,
  derive=lambda r: dict(res=", ".join(f"{a} ({c})" for a, b, c in sorted([t for t in parse(r["items"]) if t[1] == r["g"]], key=lambda t: -t[2]))),
  rows=[dict(r, g=g) for r, g in zip(DR, ["PhuKien", "CS01", "KyThuat", "TPHCM", "Pop", "Vietnam", "HAGL", "Suite"])])

T("r14b.7", "fix", "t14b", "Sửa lỗi First không tìm thấy: {{what}}", 2,
  task="Chương trình tìm {{what}} đầu tiên thỏa `{{cond}}` bị crash (\"Sequence contains no matching element\") vì không có phần tử nào. Đổi sang `FirstOrDefault` (với `int` sẽ trả `0`) và in `Khong co` khi kết quả là 0.",
  starter='var ds = new List<int> { {{arr}} };\nint kq = ds.First(x => {{cond}});\nConsole.WriteLine($"Tim thay: {kq}");',
  expect="{{res}}",
  hints=["`int kq = ds.FirstOrDefault(x => {{cond}});` rồi `if (kq == 0) ... else ...`"],
  sol='var ds = new List<int> { {{arr}} };\nint kq = ds.FirstOrDefault(x => {{cond}});\nif (kq == 0)\n    Console.WriteLine("Khong co");\nelse\n    Console.WriteLine($"Tim thay: {kq}");',
  derive=lambda r: (lambda f: dict(res=f"Tim thay: {f}" if f else "Khong co"))(next((x for x in ints(r["arr"]) if eval(r["cond"].replace("&&", " and "), {}, dict(x=x))), 0)),
  rows=[dict(what=w, arr=a, cond=c) for w, a, c in [
    ("điểm tuyệt đối", "7, 9, 4, 8, 6", "x == 10"), ("giá dưới 50", "120, 350, 99, 480", "x < 50"), ("ngày vượt 15000 bước", "9500, 12000, 7800, 10000", "x > 15000"),
    ("đơn trên 1 triệu (nghìn)", "450, 780, 990, 150", "x > 1000"), ("số chia hết 7", "12, 15, 22, 30", "x % 7 == 0"), ("nhiệt độ âm", "18, 22, 15, 9", "x < 0"), ("tuổi trên 100", "56, 53, 21, 88", "x > 100")]])

# ============ t14c ============
T("r14c.1", "code", "t14c", "Gom nhóm theo chữ cái đầu: {{what}}", 2,
  task="Danh sách {{what}}: `{ {{wordsC}} }`. `GroupBy(w => w[0])`, sắp theo `Key`, in mỗi nhóm: `<chữ>: <số lượng> - <các từ nối bằng \", \">`.",
  expect="{{lines}}",
  hints=["`foreach (var g in ds.GroupBy(w => w[0]).OrderBy(g => g.Key)) Console.WriteLine($\"{g.Key}: {g.Count()} - {string.Join(\", \", g)}\");`"],
  sol='var ds = new List<string> { {{wordsC}} };\nforeach (var g in ds.GroupBy(w => w[0]).OrderBy(g => g.Key))\n{\n    Console.WriteLine($"{g.Key}: {g.Count()} - {string.Join(", ", g)}");\n}',
  derive=None, rows=[])

T("r14c.2", "code", "t14c", "Tổng theo nhóm: {{what}}", 2,
  task="Danh sách {{what}}:\n```text\n{{table}}\n```\n`GroupBy(x => x.{{K}})`, sắp theo `Key`, in mỗi nhóm `<Key>: <tổng {{V}}>` (dùng `g.Sum(...)`).",
  expect="{{lines}}",
  hints=["`foreach (var g in ds.GroupBy(x => x.{{K}}).OrderBy(g => g.Key)) Console.WriteLine($\"{g.Key}: {g.Sum(x => x.{{V}})}\");`"],
  sol=HEAD + 'foreach (var g in ds.GroupBy(x => x.{{K}}).OrderBy(g => g.Key))\n{\n    Console.WriteLine($"{g.Key}: {g.Sum(x => x.{{V}})}");\n}\n\n' + CLASS,
  derive=None, rows=[])

T("r14c.3", "code", "t14c", "Nhóm đông nhất: {{what}}", 2,
  task="Danh sách {{what}}:\n```text\n{{table}}\n```\n`GroupBy` theo `{{K}}`, sắp nhóm theo `Count()` **giảm dần** rồi theo `Key` tăng dần, in mỗi nhóm `<Key>: <số mục>`, cuối cùng in `Dong nhat: <Key>`.",
  expect="{{lines}}",
  hints=["`var nhom = ds.GroupBy(x => x.{{K}}).OrderByDescending(g => g.Count()).ThenBy(g => g.Key).ToList();`"],
  sol=HEAD + 'var nhom = ds.GroupBy(x => x.{{K}}).OrderByDescending(g => g.Count()).ThenBy(g => g.Key).ToList();\nforeach (var g in nhom) Console.WriteLine($"{g.Key}: {g.Count()}");\nConsole.WriteLine($"Dong nhat: {nhom[0].Key}");\n\n' + CLASS,
  derive=None, rows=[])

T("r14c.4", "code", "t14c", "Thực thi trễ: {{what}}", 2,
  task=("Với danh sách {{what}} `new List<int> { {{arr}} }`:\n1. Tạo `var truyVan = ds.Where(x => {{cond}});` và `var chup = ds.Where(x => {{cond}}).ToList();`\n"
        "2. Thêm `{{add}}` vào `ds`.\n3. In `truyVan.Count()` và `chup.Count`.\n\nĐoán trước hai số trước khi chạy."),
  expect="Truy van: {{n2}}\nBan chup: {{n1}}",
  hints=["`Where` chỉ là công thức, chạy lại mỗi lần duyệt; `ToList()` chụp kết quả ngay lúc gọi."],
  sol='var ds = new List<int> { {{arr}} };\nvar truyVan = ds.Where(x => {{cond}});\nvar chup = ds.Where(x => {{cond}}).ToList();\nds.Add({{add}});\nConsole.WriteLine($"Truy van: {truyVan.Count()}");\nConsole.WriteLine($"Ban chup: {chup.Count}");',
  derive=lambda r: (lambda a, f: dict(n1=sum(1 for x in a if f(x)), n2=sum(1 for x in a + [int(r["add"])] if f(x))))(ints(r["arr"]), lambda x: eval(r["cond"].replace("&&", " and "), {}, dict(x=x))),
  rows=[dict(what=w, arr=a, cond=c, add=d) for w, a, c, d in [
    ("điểm", "7, 9, 4, 10", "x >= 7", "8"), ("giá", "120, 350, 99", "x < 200", "50"), ("số bước", "9500, 12000, 7800", "x >= 10000", "15000"), ("tuổi", "12, 18, 25", "x >= 18", "16"),
    ("đơn hàng", "450, 1200, 300", "x > 400", "990"), ("nhiệt độ", "28, 35, 31", "x > 30", "36"), ("số trang", "320, 180, 464", "x > 300", "512")]])

T("r14c.5", "code", "t14c", "Gom theo khoảng: {{what}}", 2,
  task="Danh sách {{what}} `{ {{arr}} }`. Gom theo khoảng {{w}} đơn vị bằng `GroupBy(x => x / {{w}} * {{w}})`, sắp theo `Key`, in `<Key>-<Key + {{w1}}>: <các số>`.",
  expect="{{lines}}",
  hints=["Ví dụ với khoảng 10: 37 / 10 * 10 = 30 → nhóm 30-39."],
  sol='var ds = new List<int> { {{arr}} };\nforeach (var g in ds.GroupBy(x => x / {{w}} * {{w}}).OrderBy(g => g.Key))\n{\n    Console.WriteLine($"{g.Key}-{g.Key + {{w1}}}: {string.Join(", ", g)}");\n}',
  derive=None, rows=[])

T("r14c.6", "code", "t14c", "Trung bình theo nhóm: {{what}}", 2,
  task="Danh sách {{what}}:\n```text\n{{table}}\n```\n`GroupBy` theo `{{K}}`, in mỗi nhóm `<Key>: TB <Average({{V}}):F1>, cao nhat <tên có {{V}} lớn nhất>` (nhóm sắp theo `Key`).",
  expect="{{lines}}",
  hints=["Tên cao nhất trong nhóm: `g.OrderByDescending(x => x.{{V}}).First().Ten`."],
  sol=HEAD + 'foreach (var g in ds.GroupBy(x => x.{{K}}).OrderBy(g => g.Key))\n{\n    string top = g.OrderByDescending(x => x.{{V}}).First().Ten;\n    Console.WriteLine($"{g.Key}: TB {g.Average(x => x.{{V}}):F1}, cao nhat {top}");\n}\n\n' + CLASS,
  derive=None, rows=[])

T("r14c.7", "fix", "t14c", "Sửa lỗi cần chụp kết quả: {{what}}", 2,
  task="Chương trình muốn lưu danh sách {{what}} **tại thời điểm hiện tại**, rồi mới thêm dữ liệu mới. Nhưng kết quả in ra lại tính cả dữ liệu mới. Sửa một dòng để chụp kết quả ngay.",
  starter='var ds = new List<int> { {{arr}} };\nvar ketQua = ds.Where(x => {{cond}});\nds.Add({{add}});\nConsole.WriteLine($"So muc luc dau: {ketQua.Count()}");',
  expect="So muc luc dau: {{n1}}",
  hints=["Thêm `.ToList()` vào cuối truy vấn."],
  sol='var ds = new List<int> { {{arr}} };\nvar ketQua = ds.Where(x => {{cond}}).ToList();\nds.Add({{add}});\nConsole.WriteLine($"So muc luc dau: {ketQua.Count()}");',
  derive=lambda r: dict(n1=sum(1 for x in ints(r["arr"]) if eval(r["cond"], {}, dict(x=x)))),
  rows=[dict(what=w, arr=a, cond=c, add=d) for w, a, c, d in [
    ("điểm giỏi", "7, 9, 4, 10", "x >= 8", "9"), ("đơn lớn", "450, 1200, 300", "x > 400", "800"), ("ngày nóng", "28, 35, 31", "x > 30", "38"), ("sản phẩm rẻ", "120, 350, 99", "x < 200", "60"),
    ("người lớn", "12, 18, 25", "x >= 18", "40"), ("sách dày", "320, 180, 464", "x > 300", "700"), ("ngày đạt bước", "9500, 12000, 7800", "x >= 10000", "11000")]])

# Cac mau co so dong output thay doi theo boi canh
import lib

def groups_lines(L, key, fmt_):
    g = OrderedDict()
    for t in L: g.setdefault(key(t), []).append(t)
    return g

for t in lib.TEMPLATES:
    if t["id"] == "r14a.6":
        t["expect"] = "{{l1}}\n{{l2}}\n{{l3}}\n{{l4}}"
        t["derive"] = lambda r: {f"l{i + 1}": f'{x}: {str(eval(r["cond"].replace("&&", " and ").replace("||", " or "), {}, dict(x=x)))}' for i, x in enumerate(ints(r["arr"]))}
        t["rows"] = [dict(what=w, n=n, cond=c, arr=a) for w, n, c, a in [
            ("kiểm tra đạt", "laDat", "x >= 50", "45, 78, 50, 92"), ("kiểm tra chẵn", "laChan", "x % 2 == 0", "3, 8, 11, 14"), ("kiểm tra người lớn", "laNguoiLon", "x >= 18", "12, 18, 25, 16"),
            ("kiểm tra quá tốc độ", "quaToc", "x > 60", "55, 62, 48, 71"), ("kiểm tra nóng", "laNong", "x > 34", "28, 35, 31, 37"), ("kiểm tra số tròn chục", "tronChuc", "x % 10 == 0", "40, 45, 70, 99"),
            ("kiểm tra giờ hành chính", "gioHanhChinh", "x >= 8 && x <= 17", "7, 9, 17, 20")]]
    if t["id"] == "r14c.1":
        t["expect"] = "{{l1}}\n{{l2}}\n{{l3}}"
        def c1(r):
            W = [x.strip() for x in r["words"].split(",")]
            g = OrderedDict()
            for w_ in W: g.setdefault(w_[0], []).append(w_)
            ks = sorted(g)
            return dict(wordsC=", ".join(f'"{x}"' for x in W), **{f"l{i + 1}": f"{k}: {len(g[k])} - {', '.join(g[k])}" for i, k in enumerate(ks)})
        t["derive"] = c1
        t["rows"] = [dict(what=w, words=s) for w, s in [
            ("tên học viên", "binh, an, chi, bao, anh, cuong"), ("món ăn", "pho, bun, banh mi, bo kho, pha lau, chao"), ("thành phố", "hue, ha noi, da nang, hai phong, da lat"),
            ("ngôn ngữ", "csharp, java, cpp, javascript, go, golang"), ("màu", "do, den, xanh, xam, vang, do do"), ("con vật", "meo, cho, ca, chim, ech"),
            ("đồ dùng", "but, ban, sach, so tay, but chi, thuoc"), ("trái cây", "cam, chuoi, xoai, buoi, chanh, mit")]]
        # dam bao dung 3 nhom
        t["rows"] = [r for r in t["rows"] if len({x.strip()[0] for x in r["words"].split(",")}) == 3]
    if t["id"] == "r14c.2":
        def c2(r):
            g = OrderedDict()
            for a, b, c in parse(r["items"]): g[b] = g.get(b, 0) + c
            return {f"l{i + 1}": f"{k}: {g[k]}" for i, k in enumerate(sorted(g))}
        t["derive"] = c2
        t["expect"] = "{{l1}}\n{{l2}}\n{{l3}}"
        t["rows"] = [r for r in DR if len({b for a, b, c in parse(r["items"])}) == 3]
    if t["id"] == "r14c.3":
        def c3(r):
            g = OrderedDict()
            for a, b, c in parse(r["items"]): g[b] = g.get(b, 0) + 1
            order = sorted(g, key=lambda k: (-g[k], k))
            return dict(**{f"l{i + 1}": f"{k}: {g[k]}" for i, k in enumerate(order)}, top=order[0])
        t["derive"] = c3
        t["expect"] = "{{l1}}\n{{l2}}\n{{l3}}\nDong nhat: {{top}}"
        t["rows"] = [r for r in DR if len({b for a, b, c in parse(r["items"])}) == 3]
    if t["id"] == "r14c.5":
        t["expect"] = "{{l1}}\n{{l2}}\n{{l3}}"
        def c5(r):
            w_ = int(r["w"]); g = OrderedDict()
            for x in ints(r["arr"]): g.setdefault(x // w_ * w_, []).append(x)
            return dict(w1=w_ - 1, **{f"l{i + 1}": f"{k}-{k + w_ - 1}: {', '.join(map(str, g[k]))}" for i, k in enumerate(sorted(g))})
        t["derive"] = c5
        t["rows"] = [dict(what=w, arr=a, w=s) for w, a, s in [
            ("điểm (thang 100)", "72, 85, 78, 91, 88, 70", "10"), ("tuổi", "23, 35, 28, 41, 30, 47", "10"), ("giá (nghìn)", "120, 450, 180, 620, 99, 410", "200"),
            ("số phút gọi", "5, 12, 18, 7, 25, 14", "10"), ("chiều cao (cm)", "158, 172, 165, 179, 169, 176", "10"), ("cân nặng (kg)", "45, 62, 58, 66, 49, 53", "10"),
            ("số trang", "120, 260, 310, 180, 240, 330", "100")]]
    if t["id"] == "r14c.6":
        def c6(r):
            g = OrderedDict()
            for a, b, c in parse(r["items"]): g.setdefault(b, []).append((a, c))
            return {f"l{i + 1}": f"{k}: TB {sum(c for _, c in g[k]) / len(g[k]):.1f}, cao nhat {max(g[k], key=lambda t: t[1])[0]}" for i, k in enumerate(sorted(g))}
        t["derive"] = c6
        t["expect"] = "{{l1}}\n{{l2}}\n{{l3}}"
        t["rows"] = [r for r in DR if len({b for a, b, c in parse(r["items"])}) == 3]

# ============ Tong hop Level 14 ============
T("r14x.1", "code", "t13c+t14a+t14b+t14c", "Tổng hợp L14 · Báo cáo {{what}}", 3,
  task=("Báo cáo {{what}}:\n```text\n{{table}}\n```\nViết hàm `static void InNhom(IEnumerable<{{C}}> ds, Func<{{C}}, bool> dieuKien, string tieuDe)` in tiêu đề và tên các mục thỏa điều kiện (nối `, `).\n"
        "Gọi 2 lần: mục có `{{V}} ≥ {{t}}` (tiêu đề `Cao`) và mục có `{{V}} < {{t}}` (tiêu đề `Thap`). Sau đó in `Nhom lon nhat: <Key>` là nhóm `{{K}}` có tổng `{{V}}` lớn nhất."),
  expect="Cao: {{hi}}\nThap: {{lo}}\nNhom lon nhat: {{topg}}",
  hints=["Nhóm lớn nhất: `ds.GroupBy(x => x.{{K}}).OrderByDescending(g => g.Sum(x => x.{{V}})).First().Key`"],
  sol=(HEAD + 'InNhom(ds, x => x.{{V}} >= {{t}}, "Cao");\nInNhom(ds, x => x.{{V}} < {{t}}, "Thap");\nstring top = ds.GroupBy(x => x.{{K}}).OrderByDescending(g => g.Sum(x => x.{{V}})).First().Key;\nConsole.WriteLine($"Nhom lon nhat: {top}");\n\n'
       'static void InNhom(IEnumerable<{{C}}> ds, Func<{{C}}, bool> dieuKien, string tieuDe)\n{\n    var ten = ds.Where(dieuKien).Select(x => x.Ten);\n    Console.WriteLine($"{tieuDe}: {string.Join(", ", ten)}");\n}\n\n' + CLASS),
  derive=lambda r: (lambda L: (lambda g: dict(hi=", ".join(a for a, b, c in L if c >= int(r["t"])), lo=", ".join(a for a, b, c in L if c < int(r["t"])), topg=max(g, key=lambda k: g[k])))(
        (lambda d: [d.__setitem__(b, d.get(b, 0) + c) for a, b, c in L] and d)(OrderedDict())))(parse(r["items"])),
  rows=[dict(r, t=t) for r, t in zip(DR[:7], ["1000", "80", "22", "700", "2000", "1400", "7"])])
