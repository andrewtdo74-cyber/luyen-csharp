"""Level 9 - Phuong thuc: t9a (khai bao, goi, tham so mac dinh, overload), t9b (ref, out, de quy)"""
from lib import T

def fmt(x):
    if float(x).is_integer(): return str(int(x))
    return repr(float(x))

# ============ t9a ============
T("r9a.1", "code", "t9a", "Hàm trả về giá trị: {{what}}", 1,
  task="Viết hàm `static int {{fn}}(int {{p1}}, int {{p2}})` trả về `{{p1}} * {{p2}} + {{fee}}` ({{why}}). Gọi hàm cho 3 bộ giá trị và in kết quả.",
  expect="{{fn}}({{a1}}, {{b1}}) = {{r1}}\n{{fn}}({{a2}}, {{b2}}) = {{r2}}\n{{fn}}({{a3}}, {{b3}}) = {{r3}}",
  hints=["Hàm viết bên dưới phần code chính: `static int {{fn}}(int {{p1}}, int {{p2}}) { return {{p1}} * {{p2}} + {{fee}}; }`"],
  sol=('Console.WriteLine($"{{fn}}({{a1}}, {{b1}}) = {{{fn}}({{a1}}, {{b1}})}");\nConsole.WriteLine($"{{fn}}({{a2}}, {{b2}}) = {{{fn}}({{a2}}, {{b2}})}");\nConsole.WriteLine($"{{fn}}({{a3}}, {{b3}}) = {{{fn}}({{a3}}, {{b3}})}");\n\n'
       'static int {{fn}}(int {{p1}}, int {{p2}})\n{\n    return {{p1}} * {{p2}} + {{fee}};\n}'),
  derive=lambda r: {f"r{i}": int(r[f"a{i}"]) * int(r[f"b{i}"]) + int(r["fee"]) for i in (1, 2, 3)},
  rows=[dict(what=w, fn=f, p1=p1, p2=p2, fee=fe, why=y, a1=a1, b1=b1, a2=a2, b2=b2, a3=a3, b3=b3) for w, f, p1, p2, fe, y, a1, b1, a2, b2, a3, b3 in [
    ("tiền taxi", "TienTaxi", "soKm", "giaKm", "12000", "cộng phí mở cửa", "5", "15000", "12", "15000", "3", "16000"),
    ("tiền phòng", "TienPhong", "soDem", "giaDem", "50000", "cộng phí dọn phòng", "2", "500000", "3", "450000", "1", "800000"),
    ("tiền gửi xe", "TienGuiXe", "soGio", "giaGio", "5000", "cộng phí vé", "3", "10000", "8", "8000", "1", "15000"),
    ("tiền điện thoại", "TienCuoc", "soPhut", "giaPhut", "49000", "cộng phí thuê bao", "120", "800", "45", "900", "300", "700"),
    ("tiền học thêm", "HocPhi", "soBuoi", "giaBuoi", "100000", "cộng tiền tài liệu", "8", "150000", "12", "120000", "4", "200000"),
    ("tiền giao hàng", "PhiShip", "soKg", "giaKg", "15000", "cộng phí cơ bản", "2", "8000", "5", "7000", "10", "6000"),
    ("tiền thuê xe đạp", "TienThue", "soGio", "giaGio", "10000", "cộng tiền cọc", "2", "20000", "4", "18000", "6", "15000"),
    ("tiền nước", "TienNuoc", "soKhoi", "giaKhoi", "20000", "cộng phí bảo trì", "12", "8000", "20", "9500", "7", "7500")]])

T("r9a.2", "code", "t9a", "Hàm void in nhãn: {{what}}", 1,
  task="Viết hàm `static void {{fn}}(string ten, int so)` in một dòng `{{fmt}}`. Gọi hàm 3 lần cho {{what}}.",
  expect="{{l1}}\n{{l2}}\n{{l3}}",
  hints=["Hàm `void` không có `return` giá trị, chỉ thực hiện việc in."],
  sol='{{fn}}("{{n1}}", {{v1}});\n{{fn}}("{{n2}}", {{v2}});\n{{fn}}("{{n3}}", {{v3}});\n\nstatic void {{fn}}(string ten, int so)\n{\n    Console.WriteLine($"{{tpl}}");\n}',
  derive=lambda r: {f"l{i}": r["tpl"].replace("{ten}", r[f"n{i}"]).replace("{so}", r[f"v{i}"]) for i in (1, 2, 3)},
  rows=[dict(what=w, fn=f, fmt=t.replace("{ten}", "<ten>").replace("{so}", "<so>"), tpl=t, n1=a, v1=x, n2=b, v2=y, n3=c, v3=z) for w, f, t, a, x, b, y, c, z in [
    ("nhãn kệ hàng", "InNhan", "[{ten}] con {so} cai", "But bi", "120", "So tay", "45", "Thuoc ke", "8"),
    ("thẻ bàn", "InTheBan", "Ban {so} - Khach: {ten}", "Anh Minh", "5", "Chi Lan", "12", "Co Ba", "3"),
    ("bảng điểm", "InDiem", "{ten}: {so} diem", "An", "9", "Binh", "7", "Chi", "10"),
    ("phòng khách sạn", "InPhong", "Phong {so} da giao cho {ten}", "Ong Tam", "1208", "Ba Hoa", "305", "Gia dinh Tuan", "702"),
    ("lịch hẹn", "InLichHen", "{so}h: hen {ten}", "nha si", "9", "khach hang", "14", "ban cu", "19"),
    ("bảng xếp hạng", "InHang", "#{so} {ten}", "Viet Nam", "1", "Thai Lan", "2", "Malaysia", "3"),
    ("vé xe", "InVe", "Ghe {so} | {ten}", "Le Vy", "14", "Pham Duy", "15", "Tran Hai", "22")]])

T("r9a.3", "code", "t9a", "Hàm kiểm tra bool: {{what}}", 2,
  task="Viết hàm `static bool {{fn}}(int n)` (dạng `=>` một dòng) trả về `true` khi {{desc}}. Duyệt mảng `{ {{arr}} }`, in các số thỏa mãn trên một dòng.",
  expect="{{res}}",
  hints=["`static bool {{fn}}(int n) => {{cond}};`"],
  sol='int[] a = { {{arr}} };\nforeach (int x in a)\n{\n    if ({{fn}}(x)) Console.Write(x + " ");\n}\nConsole.WriteLine();\n\nstatic bool {{fn}}(int n) => {{cond}};',
  derive=lambda r: dict(res=" ".join(x for x in r["arr"].split(", ") if eval(r["cond"].replace("&&", " and ").replace("||", " or "), {}, dict(n=int(x))))),
  rows=[dict(what=w, fn=f, desc=d, cond=c, arr=a) for w, f, d, c, a in [
    ("số chẵn", "LaSoChan", "n chẵn", "n % 2 == 0", "3, 8, 11, 14, 20, 7"), ("bội của 5", "LaBoiCua5", "n chia hết cho 5", "n % 5 == 0", "12, 15, 40, 33, 55, 9"),
    ("điểm đạt", "LaDat", "n ≥ 50", "n >= 50", "45, 78, 50, 32, 91"), ("tuổi đi làm", "TuoiLaoDong", "15 ≤ n ≤ 60", "n >= 15 && n <= 60", "12, 18, 65, 40, 15, 61"),
    ("số có 2 chữ số", "HaiChuSo", "10 ≤ n ≤ 99", "n >= 10 && n <= 99", "5, 42, 100, 99, 10, 7"), ("năm thế kỷ", "NamTronTram", "n chia hết cho 100", "n % 100 == 0", "1900, 2026, 2000, 1999, 2100"),
    ("giờ cao điểm", "GioCaoDiem", "7 ≤ n ≤ 9 hoặc 17 ≤ n ≤ 19", "(n >= 7 && n <= 9) || (n >= 17 && n <= 19)", "6, 8, 12, 17, 20, 19")]])

T("r9a.4", "code", "t9a", "Tham số mặc định: {{what}}", 2,
  task="Viết hàm `static int {{fn}}(int gia, int phanTram = {{d}})` trả về `gia + gia * phanTram / 100` ({{what}}). Gọi: chỉ truyền giá `{{g}}`, rồi truyền thêm bằng tên `phanTram: {{p}}`.",
  expect="Mac dinh: {{r1}}\nTuy chinh: {{r2}}",
  hints=["Gọi có tên tham số: `{{fn}}({{g}}, phanTram: {{p}})`."],
  sol='Console.WriteLine($"Mac dinh: {{{fn}}({{g}})}");\nConsole.WriteLine($"Tuy chinh: {{{fn}}({{g}}, phanTram: {{p}})}");\n\nstatic int {{fn}}(int gia, int phanTram = {{d}}) => gia + gia * phanTram / 100;',
  derive=lambda r: dict(r1=int(r["g"]) + int(r["g"]) * int(r["d"]) // 100, r2=int(r["g"]) + int(r["g"]) * int(r["p"]) // 100),
  rows=[dict(what=w, fn=f, d=d, g=g, p=p) for w, f, d, g, p in [
    ("giá sau thuế VAT", "GiaSauThue", "10", "250000", "8"), ("tiền boa nhà hàng", "TongTienBoa", "5", "800000", "15"), ("giá sau phụ thu cuối tuần", "GiaCuoiTuan", "20", "450000", "30"),
    ("lương sau tăng", "LuongMoi", "7", "12000000", "12"), ("giá vé lễ", "GiaVeLe", "25", "95000", "50"), ("giá ship đêm", "PhiShipDem", "30", "25000", "40"), ("học phí sau phụ phí", "HocPhiMoi", "3", "2500000", "6")]])

T("r9a.5", "code", "t9a", "Nạp chồng trong static class: {{what}}", 2,
  task="Tạo `static class {{cls}}` có hai phương thức cùng tên `{{fn}}`: một bản nhận 2 tham số `int`, một bản nhận 3 tham số `int`, đều trả về {{desc}}. Gọi cả hai.",
  expect="{{fn}}({{a}}, {{b}}) = {{r2}}\n{{fn}}({{a}}, {{b}}, {{c}}) = {{r3}}",
  hints=["`public static int {{fn}}(int a, int b) => ...;` và `public static int {{fn}}(int a, int b, int c) => ...;`", "Gọi qua tên class: `{{cls}}.{{fn}}(...)`."],
  sol=('Console.WriteLine($"{{fn}}({{a}}, {{b}}) = {{{cls}}.{{fn}}({{a}}, {{b}})}");\nConsole.WriteLine($"{{fn}}({{a}}, {{b}}, {{c}}) = {{{cls}}.{{fn}}({{a}}, {{b}}, {{c}})}");\n\n'
       'static class {{cls}}\n{\n    public static int {{fn}}(int a, int b) => {{e2}};\n    public static int {{fn}}(int a, int b, int c) => {{e3}};\n}'),
  derive=lambda r: dict(r2=eval(r["e2"].replace("/", "//").replace("Math.Max", "max").replace("Math.Min", "min"), {}, dict(a=int(r["a"]), b=int(r["b"]))),
                        r3=eval(r["e3"].replace("/", "//").replace("Math.Max", "max").replace("Math.Min", "min"), {}, dict(a=int(r["a"]), b=int(r["b"]), c=int(r["c"])))),
  rows=[dict(what=w, cls=k, fn=f, desc=d, e2=e2, e3=e3, a=a, b=b, c=c) for w, k, f, d, e2, e3, a, b, c in [
    ("tổng điểm", "Diem", "Tong", "tổng các tham số", "a + b", "a + b + c", "7", "8", "9"),
    ("giá cao nhất", "Gia", "CaoNhat", "giá trị lớn nhất", "Math.Max(a, b)", "Math.Max(Math.Max(a, b), c)", "350", "420", "390"),
    ("giá thấp nhất", "Gia", "ThapNhat", "giá trị nhỏ nhất", "Math.Min(a, b)", "Math.Min(Math.Min(a, b), c)", "350", "420", "290"),
    ("thể tích", "HinhHoc", "TheTich", "tích các tham số (diện tích hoặc thể tích)", "a * b", "a * b * c", "4", "5", "6"),
    ("tổng phút", "ThoiGian", "TongPhut", "tổng số phút (giờ×60 + phút [+ giây/60])", "a * 60 + b", "a * 60 + b + c / 60", "2", "35", "150"),
    ("chu vi", "HinhHoc", "ChuVi", "chu vi (chữ nhật: 2 cạnh; tam giác: 3 cạnh)", "(a + b) * 2", "a + b + c", "6", "4", "5"),
    ("điểm trung bình (chia nguyên)", "Diem", "TrungBinh", "trung bình chia nguyên", "(a + b) / 2", "(a + b + c) / 3", "7", "9", "8")]])

T("r9a.6", "fix", "t9a", "Sửa lỗi hàm thiếu return: {{what}}", 1,
  task="Hàm tính {{what}} báo lỗi \"not all code paths return a value\". Sửa hàm để chạy đúng.",
  starter='Console.WriteLine($"{{label}}: {{{fn}}({{a}}, {{b}})}");\n\nstatic int {{fn}}(int a, int b)\n{\n    int kq = {{expr}};\n}',
  expect="{{label}}: {{res}}",
  hints=["Hàm có kiểu trả về `int` phải kết thúc bằng `return ...;`."],
  sol='Console.WriteLine($"{{label}}: {{{fn}}({{a}}, {{b}})}");\n\nstatic int {{fn}}(int a, int b)\n{\n    int kq = {{expr}};\n    return kq;\n}',
  derive=lambda r: dict(res=eval(r["expr"].replace("/", "//"), {}, dict(a=int(r["a"]), b=int(r["b"])))),
  rows=[dict(what=w, label=l, fn=f, expr=e, a=a, b=b) for w, l, f, e, a, b in [
    ("tiền thối", "Tien thoi", "TienThoi", "a - b", "500000", "327000"), ("diện tích", "Dien tich", "DienTich", "a * b", "12", "8"), ("số nhóm", "So nhom", "SoNhom", "a / b", "37", "5"),
    ("số dư", "Con du", "ConDu", "a % b", "37", "5"), ("tổng tuổi", "Tong tuoi", "TongTuoi", "a + b", "34", "31"), ("chênh lệch", "Chenh lech", "ChenhLech", "a - b", "2026", "1990"),
    ("tổng giây", "Tong giay", "TongGiay", "a * 60 + b", "7", "45")]])

T("r9a.7", "code", "t9a", "Hàm đổi đơn vị: {{what}}", 1,
  task="Viết hàm `static double {{fn}}(double x) => {{expr}};` ({{what}}). Gọi cho các giá trị `{{v1}}`, `{{v2}}`, `{{v3}}` bằng vòng `foreach` trên mảng.",
  expect="{{v1}} {{u1}} = {{r1}} {{u2}}\n{{v2}} {{u1}} = {{r2}} {{u2}}\n{{v3}} {{u1}} = {{r3}} {{u2}}",
  hints=["`double[] ds = { {{v1}}, {{v2}}, {{v3}} };` rồi `foreach (double x in ds) Console.WriteLine($\"{x} {{u1}} = {{{fn}}(x)} {{u2}}\");`"],
  sol='double[] ds = { {{v1}}, {{v2}}, {{v3}} };\nforeach (double x in ds)\n{\n    Console.WriteLine($"{x} {{u1}} = {{{fn}}(x)} {{u2}}");\n}\n\nstatic double {{fn}}(double x) => {{expr}};',
  derive=lambda r: {f"r{i}": fmt(eval(r["expr"], {}, dict(x=float(r[f"v{i}"])))) for i in (1, 2, 3)},
  rows=[dict(what=w, fn=f, expr=e, u1=u1, u2=u2, v1=a, v2=b, v3=c) for w, f, e, u1, u2, a, b, c in [
    ("độ C sang độ F", "DoiF", "x * 9 / 5 + 32", "C", "F", "0", "25", "100"), ("km sang mét", "DoiMet", "x * 1000", "km", "m", "1.5", "42", "0.2"),
    ("giờ sang phút", "DoiPhut", "x * 60", "gio", "phut", "1.5", "2.25", "8"), ("kg sang gam", "DoiGam", "x * 1000", "kg", "g", "0.5", "2", "12.5"),
    ("m sang cm", "DoiCm", "x * 100", "m", "cm", "1.75", "0.3", "2"), ("phút sang giờ", "DoiGio", "x / 60", "phut", "gio", "90", "30", "150"),
    ("lít sang ml", "DoiMl", "x * 1000", "lit", "ml", "0.25", "1.5", "4")]])

def fibs(n):
    a = [1, 1]
    while len(a) < n: a.append(a[-1] + a[-2])
    return a[:n]

# ============ t9b ============
T("r9b.1", "code", "t9b", "Sửa biến gốc bằng ref: {{what}}", 2,
  task="Viết hàm `static void {{fn}}(ref int x)` {{desc}}. Tạo biến `{{v}} = {{s}}`, gọi hàm **2 lần** với `ref`, in giá trị sau mỗi lần.",
  expect="Lan 1: {{r1}}\nLan 2: {{r2}}",
  hints=["Cả lúc khai báo hàm và lúc gọi đều phải ghi `ref`: `{{fn}}(ref {{v}});`"],
  sol='int {{v}} = {{s}};\n{{fn}}(ref {{v}});\nConsole.WriteLine($"Lan 1: {{{v}}}");\n{{fn}}(ref {{v}});\nConsole.WriteLine($"Lan 2: {{{v}}}");\n\nstatic void {{fn}}(ref int x)\n{\n    {{body}}\n}',
  derive=lambda r: (lambda f: (lambda a: dict(r1=a, r2=f(a)))(f(int(r["s"]))))(lambda x: eval(r["py"], {}, dict(x=x))),
  rows=[dict(what=w, fn=f, desc=d, v=v, s=s, body=b, py=p) for w, f, d, v, s, b, p in [
    ("cộng điểm thưởng", "CongThuong", "cộng thêm 50 điểm", "diem", "120", "x += 50;", "x + 50"), ("giảm giá", "GiamGia", "giảm 10% (chia nguyên)", "gia", "200000", "x = x * 90 / 100;", "x * 90 // 100"),
    ("nhân đôi", "NhanDoi", "nhân đôi giá trị", "soLuong", "7", "x *= 2;", "x * 2"), ("trừ phí", "TruPhi", "trừ phí 3000", "soDu", "50000", "x -= 3000;", "x - 3000"),
    ("lên cấp", "LenCap", "tăng 1 cấp", "cap", "9", "x++;", "x + 1"), ("tăng lương", "TangLuong", "tăng 5% (chia nguyên)", "luong", "10000000", "x = x * 105 / 100;", "x * 105 // 100"),
    ("hết hạn dần", "TruNgay", "trừ đi 7 ngày", "conLai", "30", "x -= 7;", "x - 7")]])

T("r9b.2", "code", "t9b", "Trả nhiều kết quả bằng out: {{what}}", 2,
  task="Viết hàm `static void {{fn}}(int a, int b, out int {{o1}}, out int {{o2}})` trả về {{desc}}. Gọi với `{{a}}` và `{{b}}`.",
  expect="{{k1}}: {{r1}}\n{{k2}}: {{r2}}",
  hints=["Gọi: `{{fn}}({{a}}, {{b}}, out int {{o1}}, out int {{o2}});` — hàm bắt buộc gán cả hai biến `out`."],
  sol='{{fn}}({{a}}, {{b}}, out int {{o1}}, out int {{o2}});\nConsole.WriteLine($"{{k1}}: {{{o1}}}");\nConsole.WriteLine($"{{k2}}: {{{o2}}}");\n\nstatic void {{fn}}(int a, int b, out int {{o1}}, out int {{o2}})\n{\n    {{o1}} = {{e1}};\n    {{o2}} = {{e2}};\n}',
  derive=lambda r: dict(r1=eval(r["e1"].replace("/", "//").replace("Math.Max", "max").replace("Math.Min", "min"), {}, dict(a=int(r["a"]), b=int(r["b"]))),
                        r2=eval(r["e2"].replace("/", "//").replace("Math.Max", "max").replace("Math.Min", "min"), {}, dict(a=int(r["a"]), b=int(r["b"])))),
  rows=[dict(what=w, fn=f, desc=d, o1=o1, o2=o2, e1=e1, e2=e2, k1=k1, k2=k2, a=a, b=b) for w, f, d, o1, o2, e1, e2, k1, k2, a, b in [
    ("chia kẹo", "ChiaKeo", "số kẹo mỗi bé và số dư", "moiBe", "du", "a / b", "a % b", "Moi be", "Con du", "47", "6"),
    ("đổi phút", "DoiPhut", "số giờ và số phút còn lại", "gio", "phut", "a / b", "a % b", "Gio", "Phut", "135", "60"),
    ("so giá", "SoGia", "giá lớn hơn và nhỏ hơn", "lon", "nho", "Math.Max(a, b)", "Math.Min(a, b)", "Lon hon", "Nho hon", "450", "390"),
    ("tổng và hiệu", "TongHieu", "tổng và hiệu", "tong", "hieu", "a + b", "a - b", "Tong", "Hieu", "1200", "750"),
    ("hình chữ nhật", "HinhChuNhat", "diện tích và chu vi", "dienTich", "chuVi", "a * b", "(a + b) * 2", "Dien tich", "Chu vi", "12", "7"),
    ("xếp thùng", "XepThung", "số thùng đầy và số lon lẻ", "thung", "le", "a / b", "a % b", "Thung day", "Lon le", "250", "24"),
    ("đổi ngày", "DoiNgay", "số tuần và số ngày lẻ", "tuan", "ngay", "a / b", "a % b", "Tuan", "Ngay", "100", "7")]])

T("r9b.3", "code", "t9b", "Đệ quy cộng dồn: {{what}}", 2,
  task="{{what}}: viết hàm **đệ quy** `static int Tong(int n)` trả về `1 + 2 + ... + n` (dừng khi `n <= 0`). In `Tong({{n}})`.",
  expect="Tong({{n}}) = {{s}}",
  hints=["`if (n <= 0) return 0; return n + Tong(n - 1);`"],
  sol='Console.WriteLine($"Tong({{n}}) = {Tong({{n}})}");\n\nstatic int Tong(int n)\n{\n    if (n <= 0) return 0;\n    return n + Tong(n - 1);\n}',
  derive=lambda r: dict(s=int(r["n"]) * (int(r["n"]) + 1) // 2),
  rows=[dict(what=w, n=n) for w, n in [("Số ghế khán đài (hàng n có n ghế)", "30"), ("Số viên bi xếp tam giác", "12"), ("Tiền bỏ heo (ngày n bỏ n nghìn)", "100"),
                                       ("Số cái bắt tay tăng dần", "15"), ("Số lon xếp kim tự tháp", "9"), ("Số bước tập tăng dần", "50"), ("Số câu ôn tập", "20")]])

T("r9b.4", "code", "t9b", "Đệ quy lũy thừa: {{what}}", 2,
  task="{{what}}: viết hàm đệ quy `static long LuyThua(int a, int n)` = a^n (dừng khi `n == 0` trả về 1). In kết quả với `a = {{a}}`, `n = {{n}}`.",
  expect="{{a}}^{{n}} = {{p}}",
  hints=["`if (n == 0) return 1; return a * LuyThua(a, n - 1);`"],
  sol='Console.WriteLine($"{{a}}^{{n}} = {LuyThua({{a}}, {{n}})}");\n\nstatic long LuyThua(int a, int n)\n{\n    if (n == 0) return 1;\n    return a * LuyThua(a, n - 1);\n}',
  derive=lambda r: dict(p=int(r["a"]) ** int(r["n"])),
  rows=[dict(what=w, a=a, n=n) for w, a, n in [("Số vi khuẩn sau n lần nhân đôi", "2", "16"), ("Số mã PIN có thể", "10", "6"), ("Số cách chọn đáp án 4 lựa chọn", "4", "10"),
                                               ("Tin đồn lan 3 người mỗi lượt", "3", "8"), ("Số mật khẩu chữ cái", "26", "3"), ("Số hạt giống nhân 5", "5", "7"), ("Số ô lưới", "7", "4")]])

T("r9b.5", "code", "t9b", "Đệ quy tổng chữ số: {{what}}", 2,
  task="{{what}} là `{{n}}`. Viết hàm đệ quy `static int TongChuSo(int n)`: nếu `n < 10` trả về `n`, ngược lại trả về `n % 10 + TongChuSo(n / 10)`. In kết quả.",
  expect="Tong chu so cua {{n}}: {{s}}",
  hints=["Mỗi lần gọi bỏ chữ số cuối (`n / 10`) và cộng chữ số đó (`n % 10`)."],
  sol='Console.WriteLine($"Tong chu so cua {{n}}: {TongChuSo({{n}})}");\n\nstatic int TongChuSo(int n)\n{\n    if (n < 10) return n;\n    return n % 10 + TongChuSo(n / 10);\n}',
  derive=lambda r: dict(s=sum(int(c) for c in r["n"])),
  rows=[dict(what=w, n=n) for w, n in [("Mã vé", "582047"), ("Số tài khoản", "190283"), ("Năm sinh", "1990"), ("Mã OTP", "849216"), ("Số hóa đơn", "1000207"), ("Mã kiện", "77777"), ("Số điện thoại cuối", "456789")]])

T("r9b.6", "code", "t9b", "Đệ quy Fibonacci: {{what}}", 3,
  task="{{what}}: dãy Fibonacci F(1) = F(2) = 1, F(n) = F(n-1) + F(n-2). Viết hàm đệ quy `static int Fib(int n)` rồi dùng `for` in F(1) đến F({{n}}) trên một dòng.",
  expect="{{seq}}",
  hints=["`if (n <= 2) return 1; return Fib(n - 1) + Fib(n - 2);`"],
  sol='for (int i = 1; i <= {{n}}; i++)\n{\n    Console.Write(Fib(i) + " ");\n}\nConsole.WriteLine();\n\nstatic int Fib(int n)\n{\n    if (n <= 2) return 1;\n    return Fib(n - 1) + Fib(n - 2);\n}',
  derive=lambda r: dict(seq=" ".join(str(x) for x in fibs(int(r["n"])))),
  rows=[dict(what=w, n=n) for w, n in [("Đàn thỏ sinh sản", "10"), ("Số cách leo cầu thang", "12"), ("Xoắn ốc hoa hướng dương", "8"), ("Dãy số trong bài thi", "15"),
                                       ("Số nhánh cây", "9"), ("Số cặp ong", "11"), ("Mẫu xếp gạch", "14")]])

T("r9b.7", "fix", "t9b", "Sửa đệ quy không dừng: {{what}}", 2,
  task="Hàm đệ quy {{what}} bị lỗi `StackOverflowException` vì **thiếu điều kiện dừng**. Thêm điều kiện dừng để in đúng.",
  starter='Console.WriteLine($"{{label}}: {{{fn}}({{n}})}");\n\nstatic long {{fn}}(int n)\n{\n    return {{rec}};\n}',
  expect="{{label}}: {{res}}",
  hints=["Đệ quy luôn cần: nếu `n` đủ nhỏ thì trả kết quả ngay, không gọi tiếp.", "Gợi ý điều kiện: `if (n <= {{stop}}) return {{base}};`"],
  sol='Console.WriteLine($"{{label}}: {{{fn}}({{n}})}");\n\nstatic long {{fn}}(int n)\n{\n    if (n <= {{stop}}) return {{base}};\n    return {{rec}};\n}',
  derive=None, rows=[])

import math
for t in __import__("lib").TEMPLATES:
    if t["id"] == "r9b.7":
        t["derive"] = lambda r: dict(res=eval(r["py"], {"math": math}, dict(n=int(r["n"]))))
        t["rows"] = [dict(what=w, label=l, fn=f, rec=rc, stop=s, base=b, n=n, py=p) for w, l, f, rc, s, b, n, p in [
            ("tính giai thừa", "10!", "GiaiThua", "n * GiaiThua(n - 1)", "1", "1", "10", "math.factorial(n)"),
            ("tính tổng 1..n", "Tong 1..100", "Tong", "n + Tong(n - 1)", "0", "0", "100", "n*(n+1)//2"),
            ("đếm số chữ số", "So chu so cua 9876543", "DemChuSo", "1 + DemChuSo(n / 10)", "9", "1", "9876543", "len(str(n))"),
            ("tính 2 mũ n", "2^20", "HaiMu", "2 * HaiMu(n - 1)", "0", "1", "20", "2**n"),
            ("tính tổng số chẵn tới n", "Tong chan toi 50", "TongChan", "n + TongChan(n - 2)", "0", "0", "50", "sum(range(0,n+1,2))"),
            ("tính tích 1..n", "8!", "Tich", "n * Tich(n - 1)", "1", "1", "8", "math.factorial(n)"),
            ("tính 3 mũ n", "3^12", "BaMu", "3 * BaMu(n - 1)", "0", "1", "12", "3**n"),
            ("tính tổng bình phương", "1^2+...+10^2", "TongBP", "n * n + TongBP(n - 1)", "0", "0", "10", "sum(i*i for i in range(n+1))")]]

# ============ Tong hop Level 9 ============
T("r9x.1", "code", "t7a+t9a+t9b", "Tổng hợp L9 · Thống kê bằng hàm: {{what}}", 3,
  task=("{{what}}: `int[] a = { {{arr}} };`. Chia chương trình thành các hàm:\n"
        "- `static int Tong(int[] a)`\n- `static void MinMax(int[] a, out int min, out int max)`\n- `static string XepLoai(double tb)` trả `{{l1}}` nếu tb ≥ {{c1}}, `{{l2}}` nếu ≥ {{c2}}, còn lại `{{l3}}`\n"
        "Phần chính gọi các hàm và in 4 dòng như dưới (trung bình làm tròn 1 chữ số)."),
  expect="Tong: {{s}}\nTrung binh: {{avg}}\nThap nhat - cao nhat: {{mn}} - {{mx}}\nXep loai: {{rank}}",
  hints=["Trung bình: `Math.Round((double)Tong(a) / a.Length, 1)`."],
  sol=('int[] a = { {{arr}} };\nint tong = Tong(a);\ndouble tb = Math.Round((double)tong / a.Length, 1);\nMinMax(a, out int min, out int max);\nConsole.WriteLine($"Tong: {tong}");\nConsole.WriteLine($"Trung binh: {tb}");\n'
       'Console.WriteLine($"Thap nhat - cao nhat: {min} - {max}");\nConsole.WriteLine($"Xep loai: {XepLoai(tb)}");\n\nstatic int Tong(int[] a)\n{\n    int s = 0;\n    foreach (int x in a) s += x;\n    return s;\n}\n\n'
       'static void MinMax(int[] a, out int min, out int max)\n{\n    min = a[0];\n    max = a[0];\n    foreach (int x in a)\n    {\n        if (x < min) min = x;\n        if (x > max) max = x;\n    }\n}\n\n'
       'static string XepLoai(double tb)\n{\n    if (tb >= {{c1}}) return "{{l1}}";\n    if (tb >= {{c2}}) return "{{l2}}";\n    return "{{l3}}";\n}'),
  derive=lambda r: (lambda a: (lambda tb: dict(s=sum(a), avg=fmt(tb), mn=min(a), mx=max(a), rank=r["l1"] if tb >= float(r["c1"]) else r["l2"] if tb >= float(r["c2"]) else r["l3"]))(round(sum(a) / len(a), 1)))([int(x) for x in r["arr"].split(",")]),
  rows=[dict(what=w, arr=a, c1=c1, l1=l1, c2=c2, l2=l2, l3=l3) for w, a, c1, l1, c2, l2, l3 in [
    ("Điểm học kỳ", "7, 9, 8, 6, 10, 8", "8", "Gioi", "6.5", "Kha", "Trung binh"), ("Số bước 7 ngày", "8200, 10500, 6300, 12000, 9100, 7400, 11800", "10000", "Rat nang dong", "7000", "Nang dong", "It van dong"),
    ("Điểm đánh giá quán", "4, 5, 3, 4, 5, 5, 2", "4.5", "Xuat sac", "3.5", "Tot", "Can cai thien"), ("Giờ ngủ 7 đêm", "6, 7, 5, 8, 7, 6, 5", "7", "Du giac", "6", "Tam on", "Thieu ngu"),
    ("Doanh số 4 quý", "320, 410, 285, 505", "400", "Vuot ke hoach", "300", "Dat ke hoach", "Chua dat"), ("Điểm KPI 5 tháng", "78, 85, 92, 70, 88", "90", "Xuat sac", "80", "Tot", "Can co gang"),
    ("Tốc độ mạng 6 lần đo", "45, 52, 38, 61, 49, 55", "60", "Rat nhanh", "40", "On dinh", "Cham")]])
