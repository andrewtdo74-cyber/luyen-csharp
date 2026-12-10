"""Level 12 - OOP nang cao: t12a (ke thua, virtual/override, da hinh), t12b (abstract class, interface)"""
from lib import T

# Bo 3: lop cha + 2 lop con, moi lop con mot "hanh vi" rieng
FAM = [
    # what, Base, baseMsg, D1, msg1, D2, msg2, n1, n2, verb
    ("động vật", "DongVat", "...", "Cho", "Gau gau!", "Meo", "Meo meo!", "Lu", "Mun", "Keu"),
    ("phương tiện", "PhuongTien", "Di chuyen", "XeDap", "Dap pedal", "OTo", "Chay bang xang", "Xe cua Lan", "Xe cua Minh", "DiChuyen"),
    ("nhân viên", "NhanVien", "Lam viec", "LapTrinhVien", "Viet code", "ThietKe", "Ve giao dien", "Tuan", "Vy", "LamViec"),
    ("nhạc cụ", "NhacCu", "Phat am", "Guitar", "Tung tung", "Trong", "Bum bum", "Guitar go", "Trong jazz", "Choi"),
    ("thông báo", "ThongBao", "Gui thong bao", "Email", "Gui qua email", "Sms", "Gui tin nhan", "TB1", "TB2", "Gui"),
    ("nhân vật game", "NhanVat", "Tan cong", "HiepSi", "Chem kiem", "PhapSu", "Phong cau lua", "Arthur", "Merlin", "TanCong"),
    ("thiết bị", "ThietBi", "Bat", "Den", "Sang len", "Quat", "Quay canh", "Den ban", "Quat tran", "Bat"),
    ("món ăn", "MonAn", "Nau", "Pho", "Ham xuong 8 tieng", "BanhMi", "Nuong vo gion", "Pho bo", "Banh mi thit", "CheBien"),
]
def famrow(f):
    w, B, bm, D1, m1, D2, m2, n1, n2, v = f
    return dict(what=w, B=B, bm=bm, D1=D1, m1=m1, D2=D2, m2=m2, n1=n1, n2=n2, v=v)
FR = [famrow(f) for f in FAM]

BASE = ('class {{B}}\n{\n    public string Ten { get; }\n    public {{B}}(string ten) { Ten = ten; }\n    public virtual void {{v}}() => Console.WriteLine($"{Ten}: {{bm}}");\n}\n\n'
        'class {{D1}} : {{B}}\n{\n    public {{D1}}(string ten) : base(ten) { }\n    public override void {{v}}() => Console.WriteLine($"{Ten}: {{m1}}");\n}\n\n'
        'class {{D2}} : {{B}}\n{\n    public {{D2}}(string ten) : base(ten) { }\n    public override void {{v}}() => Console.WriteLine($"{Ten}: {{m2}}");\n}')

# ============ t12a ============
T("r12a.1", "code", "t12a", "Kế thừa và đa hình: {{what}}", 2,
  task=("Viết `class {{B}}` có property `Ten` (gán qua constructor) và `public virtual void {{v}}()` in `<Ten>: {{bm}}`. "
        "Hai class con `{{D1}}`, `{{D2}}` gọi `base(ten)` và `override` để in `{{m1}}` / `{{m2}}`. "
        "Tạo mảng `{{B}}[]` gồm `{{D1}}(\"{{n1}}\")`, `{{D2}}(\"{{n2}}\")`, `{{B}}(\"Khac\")` rồi gọi `{{v}}()` cho từng phần tử."),
  expect="{{n1}}: {{m1}}\n{{n2}}: {{m2}}\nKhac: {{bm}}",
  hints=["Constructor con: `public {{D1}}(string ten) : base(ten) { }`", "Cùng lời gọi `x.{{v}}()` nhưng mỗi đối tượng chạy phiên bản của class thật của nó."],
  sol='{{B}}[] ds = { new {{D1}}("{{n1}}"), new {{D2}}("{{n2}}"), new {{B}}("Khac") };\nforeach ({{B}} x in ds) x.{{v}}();\n\n' + BASE,
  rows=FR)

T("r12a.2", "code", "t12a", "Gọi lại phương thức cha bằng base: {{what}}", 2,
  task=("`class {{B}}` có `Ten` và `public virtual string MoTa() => $\"{{B}} {Ten}\";`. Class con `{{D1}}` có thêm property `{{P}}` (int, gán qua constructor) và "
        "`override MoTa()` trả về **mô tả của cha** cộng thêm ` - {{pl}}: <{{P}}>` (dùng `base.MoTa()`). In mô tả của một `{{B}}(\"{{n2}}\")` và một `{{D1}}(\"{{n1}}\", {{pv}})`."),
  expect="{{B}} {{n2}}\n{{B}} {{n1}} - {{pl}}: {{pv}}",
  hints=["`public override string MoTa() => base.MoTa() + $\" - {{pl}}: {{{P}}}\";`"],
  sol=('Console.WriteLine(new {{B}}("{{n2}}").MoTa());\nConsole.WriteLine(new {{D1}}("{{n1}}", {{pv}}).MoTa());\n\nclass {{B}}\n{\n    public string Ten { get; }\n    public {{B}}(string ten) { Ten = ten; }\n    public virtual string MoTa() => $"{{B}} {Ten}";\n}\n\n'
       'class {{D1}} : {{B}}\n{\n    public int {{P}} { get; }\n    public {{D1}}(string ten, int {{p}}) : base(ten) { {{P}} = {{p}}; }\n    public override string MoTa() => base.MoTa() + $" - {{pl}}: {{{P}}}";\n}'),
  derive=lambda r: dict(p=r["P"][0].lower() + r["P"][1:]),
  rows=[dict(r, P=P, pl=pl, pv=pv) for r, (P, pl, pv) in zip(FR, [("SoChan", "so chan", "4"), ("SoBanh", "so banh", "2"), ("NamKinhNghiem", "kinh nghiem", "5"), ("SoDay", "so day", "6"),
                                                               ("DoUuTien", "uu tien", "1"), ("CapDo", "cap do", "30"), ("CongSuat", "cong suat", "60")])])

def salary(r):
    b = int(r["base"]); x = int(r["bonus"]); h = int(r["hours"]); k = int(r["rate"])
    return dict(s1=b, s2=b + x, s3=h * k, tot=b + b + x + h * k)

T("r12a.3", "code", "t12a", "Tính lương đa hình: {{what}}", 3,
  task=("`class NhanVien` có `Ten`, `virtual int TinhLuong()` trả `{{base}}`. `class {{D1}}` override: lương cơ bản (`base.TinhLuong()`) + thưởng `{{bonus}}`. "
        "`class {{D2}}` override: `{{hours}}` giờ × `{{rate}}`. Tạo `List<NhanVien>` gồm một người mỗi loại ({{n0}}, {{n1}}, {{n2}}), in lương từng người và tổng."),
  expect="{{n0}}: {{s1}}\n{{n1}}: {{s2}}\n{{n2}}: {{s3}}\nTong: {{tot}}",
  hints=["`foreach (NhanVien nv in ds) { int l = nv.TinhLuong(); ... }`"],
  sol=('var ds = new List<NhanVien> { new NhanVien("{{n0}}"), new {{D1}}("{{n1}}"), new {{D2}}("{{n2}}") };\nint tong = 0;\nforeach (NhanVien nv in ds)\n{\n    int l = nv.TinhLuong();\n    Console.WriteLine($"{nv.Ten}: {l}");\n    tong += l;\n}\nConsole.WriteLine($"Tong: {tong}");\n\n'
       'class NhanVien\n{\n    public string Ten { get; }\n    public NhanVien(string ten) { Ten = ten; }\n    public virtual int TinhLuong() => {{base}};\n}\n\nclass {{D1}} : NhanVien\n{\n    public {{D1}}(string ten) : base(ten) { }\n    public override int TinhLuong() => base.TinhLuong() + {{bonus}};\n}\n\n'
       'class {{D2}} : NhanVien\n{\n    public {{D2}}(string ten) : base(ten) { }\n    public override int TinhLuong() => {{hours}} * {{rate}};\n}'),
  derive=salary,
  rows=[dict(what=w, D1=a, D2=b, base=bs, bonus=bo, hours=h, rate=r, n0=n0, n1=n1, n2=n2) for w, a, b, bs, bo, h, r, n0, n1, n2 in [
    ("công ty phần mềm", "QuanLy", "ThucTapSinh", "15000000", "5000000", "120", "40000", "Hung", "Thao", "Khoa"),
    ("nhà hàng", "BepTruong", "PhucVuTheoGio", "9000000", "4000000", "160", "25000", "Lan", "Son", "Vy"),
    ("cửa hàng", "TruongCa", "BanThoiGian", "8000000", "2000000", "90", "30000", "Minh", "Hoa", "Tuan"),
    ("trường học", "ToTruong", "GiaoVienThinhGiang", "12000000", "3000000", "48", "200000", "Co Thu", "Thay Nam", "Co Mai"),
    ("xưởng may", "ToTruong", "CongNhanTheoGio", "7500000", "1500000", "200", "28000", "Chi Ba", "Anh Bay", "Em Tam"),
    ("bệnh viện", "TruongKhoa", "BacSiTrucTheoGio", "20000000", "10000000", "60", "300000", "BS An", "BS Binh", "BS Chi"),
    ("studio", "GiamDocSangTao", "Freelancer", "18000000", "6000000", "75", "150000", "Duc", "Linh", "Phat")]])

T("r12a.4", "fix", "t12a", "Sửa lỗi quên override: {{what}}", 2,
  task="Chương trình {{what}} chạy được nhưng mọi đối tượng đều in câu của **lớp cha**, vì class con viết phương thức mới mà không ghi đè. Sửa để in đúng (đa hình).",
  starter=('{{B}}[] ds = { new {{D1}}("{{n1}}"), new {{D2}}("{{n2}}") };\nforeach ({{B}} x in ds) x.{{v}}();\n\nclass {{B}}\n{\n    public string Ten { get; }\n    public {{B}}(string ten) { Ten = ten; }\n    public virtual void {{v}}() => Console.WriteLine($"{Ten}: {{bm}}");\n}\n\n'
           'class {{D1}} : {{B}}\n{\n    public {{D1}}(string ten) : base(ten) { }\n    public new void {{v}}() => Console.WriteLine($"{Ten}: {{m1}}");\n}\n\n'
           'class {{D2}} : {{B}}\n{\n    public {{D2}}(string ten) : base(ten) { }\n    public new void {{v}}() => Console.WriteLine($"{Ten}: {{m2}}");\n}'),
  expect="{{n1}}: {{m1}}\n{{n2}}: {{m2}}",
  hints=["`new` chỉ **che** phương thức cha; gọi qua biến kiểu `{{B}}` vẫn chạy bản của cha. Cần từ khóa nào để ghi đè?"],
  sol='{{B}}[] ds = { new {{D1}}("{{n1}}"), new {{D2}}("{{n2}}") };\nforeach ({{B}} x in ds) x.{{v}}();\n\n' + BASE,
  rows=FR[:7])

T("r12a.5", "code", "t12a", "Kế thừa nhiều tầng: {{what}}", 2,
  task=("Ba tầng kế thừa {{what}}: `{{A}}` → `{{Bc}}` → `{{Cc}}`. Mỗi class có `virtual`/`override string MoTa()`: `{{A}}` trả `\"{{a}}\"`, "
        "`{{Bc}}` trả `base.MoTa() + \" > {{b}}\"`, `{{Cc}}` trả `base.MoTa() + \" > {{c}}\"`. In `MoTa()` của một đối tượng mỗi loại."),
  expect="{{a}}\n{{a}} > {{b}}\n{{a}} > {{b}} > {{c}}",
  hints=["Class `{{Cc}}` gọi `base.MoTa()` sẽ chạy bản của `{{Bc}}`, và bản đó lại gọi bản của `{{A}}`."],
  sol=('Console.WriteLine(new {{A}}().MoTa());\nConsole.WriteLine(new {{Bc}}().MoTa());\nConsole.WriteLine(new {{Cc}}().MoTa());\n\nclass {{A}}\n{\n    public virtual string MoTa() => "{{a}}";\n}\n\n'
       'class {{Bc}} : {{A}}\n{\n    public override string MoTa() => base.MoTa() + " > {{b}}";\n}\n\nclass {{Cc}} : {{Bc}}\n{\n    public override string MoTa() => base.MoTa() + " > {{c}}";\n}'),
  rows=[dict(what=w, A=A, Bc=B, Cc=C, a=a, b=b, c=c) for w, A, B, C, a, b, c in [
    ("phương tiện", "PhuongTien", "OTo", "OToDien", "Phuong tien", "O to", "O to dien"), ("động vật", "DongVat", "ThuCung", "Meo", "Dong vat", "Thu cung", "Meo"),
    ("tài khoản", "TaiKhoan", "TaiKhoanTietKiem", "TietKiemCoKyHan", "Tai khoan", "Tiet kiem", "Co ky han"), ("thiết bị", "ThietBi", "DienThoai", "DienThoaiGap", "Thiet bi", "Dien thoai", "Man hinh gap"),
    ("tài liệu", "TaiLieu", "BaoCao", "BaoCaoTaiChinh", "Tai lieu", "Bao cao", "Tai chinh"), ("nhân sự", "Nguoi", "NhanVien", "TruongPhong", "Nguoi", "Nhan vien", "Truong phong"),
    ("đồ uống", "DoUong", "CaPhe", "CaPheSua", "Do uong", "Ca phe", "Ca phe sua")]])

T("r12a.6", "code", "t12a", "Field protected: {{what}}", 2,
  task=("`class {{B}}` có field `protected int {{f}} = {{s}};` và phương thức `public void In() => Console.WriteLine($\"{{label}}: {{{f}}}\");`. "
        "Class con `{{D1}}` có phương thức `{{m}}()` sửa trực tiếp `{{f}}` ({{desc}}). Tạo `{{D1}}`, gọi `In()`, gọi `{{m}}()` hai lần, gọi `In()`."),
  expect="{{label}}: {{s}}\n{{label}}: {{e}}",
  hints=["`protected` cho phép class con dùng field của cha, nhưng code bên ngoài thì không."],
  sol='var o = new {{D1}}();\no.In();\no.{{m}}();\no.{{m}}();\no.In();\n\nclass {{B}}\n{\n    protected int {{f}} = {{s}};\n    public void In() => Console.WriteLine($"{{label}}: {{{f}}}");\n}\n\nclass {{D1}} : {{B}}\n{\n    public void {{m}}() { {{body}} }\n}',
  derive=lambda r: (lambda f: dict(e=f(f(int(r["s"])))))(lambda x: eval(r["py"], {}, dict(x=x))),
  rows=[dict(what=w, B=B, D1=D, f=f, s=s, label=l, m=m, desc=d, body=b, py=p) for w, B, D, f, s, l, m, d, b, p in [
    ("nhân vật game", "NhanVat", "ChienBinh", "mau", "100", "Mau", "UongThuoc", "cộng 25", "mau += 25;", "x + 25"),
    ("tài khoản", "TaiKhoan", "TaiKhoanVip", "diem", "500", "Diem", "NhanThuong", "nhân đôi", "diem *= 2;", "x * 2"),
    ("xe", "Xe", "XeTai", "taiTrong", "1000", "Tai trong (kg)", "ChatHang", "cộng 750", "taiTrong += 750;", "x + 750"),
    ("pin", "Pin", "PinNhanh", "phanTram", "20", "Pin (%)", "SacNhanh", "cộng 35", "phanTram += 35;", "x + 35"),
    ("cửa hàng", "CuaHang", "CuaHangKhuyenMai", "gia", "200000", "Gia", "GiamGia", "giảm 10% (chia nguyên)", "gia = gia * 90 / 100;", "x * 90 // 100"),
    ("cây trồng", "Cay", "CayCam", "chieuCao", "30", "Chieu cao (cm)", "Bon", "cộng 12", "chieuCao += 12;", "x + 12"),
    ("lớp học", "LopHoc", "LopOnline", "siSo", "25", "Si so", "MoThem", "cộng 15", "siSo += 15;", "x + 15")]])

T("r12a.7", "code", "t12a", "Ghi đè ToString: {{what}}", 1,
  task="`class {{C}}` có 2 auto-property `{{P1}}` (string) và `{{P2}}` (int). **Override `ToString()`** trả về `{{fmt}}`. Tạo 2 đối tượng và in trực tiếp `Console.WriteLine(doiTuong)`.",
  expect="{{l1}}\n{{l2}}",
  hints=["`public override string ToString() => $\"...\";` — `Console.WriteLine(x)` tự gọi `x.ToString()`."],
  sol='var a = new {{C}} { {{P1}} = "{{s1}}", {{P2}} = {{n1}} };\nvar b = new {{C}} { {{P1}} = "{{s2}}", {{P2}} = {{n2}} };\nConsole.WriteLine(a);\nConsole.WriteLine(b);\n\nclass {{C}}\n{\n    public string {{P1}} { get; set; }\n    public int {{P2}} { get; set; }\n    public override string ToString() => $"{{tpl}}";\n}',
  derive=lambda r: dict(fmt=r["tpl"].replace("{" + r["P1"] + "}", "<" + r["P1"] + ">").replace("{" + r["P2"] + "}", "<" + r["P2"] + ">"),
                        l1=r["tpl"].replace("{" + r["P1"] + "}", r["s1"]).replace("{" + r["P2"] + "}", r["n1"]), l2=r["tpl"].replace("{" + r["P1"] + "}", r["s2"]).replace("{" + r["P2"] + "}", r["n2"])),
  rows=[dict(what=w, C=C, P1=a, P2=b, tpl=t, s1=s1, n1=n1, s2=s2, n2=n2) for w, C, a, b, t, s1, n1, s2, n2 in [
    ("sách", "Sach", "Ten", "SoTrang", "[Sach] {Ten} ({SoTrang} trang)", "Sapiens", "512", "Dune", "412"), ("phòng", "Phong", "Ma", "Tang", "Phong {Ma} - tang {Tang}", "A12", "3", "B07", "5"),
    ("cầu thủ", "CauThu", "Ten", "SoAo", "#{SoAo} {Ten}", "Quang Hai", "19", "Tien Linh", "22"), ("sản phẩm", "SanPham", "Ten", "Gia", "{Ten}: {Gia}d", "Tai nghe", "1290000", "Chuot", "350000"),
    ("chuyến bay", "ChuyenBay", "SoHieu", "SoGhe", "Chuyen {SoHieu} ({SoGhe} ghe)", "VN123", "180", "VJ456", "230"), ("học viên", "HocVien", "Ten", "Diem", "{Ten} - {Diem} diem", "Mai", "85", "Tuan", "72"),
    ("bài hát", "BaiHat", "Ten", "Giay", "{Ten} [{Giay}s]", "Bai A", "215", "Bai B", "188")]])

# ============ t12b ============
T("r12b.1", "code", "t12b", "Lớp trừu tượng: {{what}}", 2,
  task=("`abstract class {{A}}` có `public abstract double {{fn}}();` và phương thức thường `public void In() => Console.WriteLine($\"{GetType().Name}: {{{fn}}():F2}\");`. "
        "Hai class con: `{{C1}}` ({{d1}}) và `{{C2}}` ({{d2}}). Tạo mỗi loại một đối tượng và gọi `In()`."),
  expect="{{C1}}: {{r1}}\n{{C2}}: {{r2}}",
  hints=["Class con bắt buộc `public override double {{fn}}() => ...;`", "`GetType().Name` trả về tên class thật của đối tượng."],
  sol=('{{A}}[] ds = { new {{C1}}(), new {{C2}}() };\nforeach (var x in ds) x.In();\n\nabstract class {{A}}\n{\n    public abstract double {{fn}}();\n    public void In() => Console.WriteLine($"{GetType().Name}: {{{fn}}():F2}");\n}\n\n'
       'class {{C1}} : {{A}}\n{\n    public override double {{fn}}() => {{e1}};\n}\n\nclass {{C2}} : {{A}}\n{\n    public override double {{fn}}() => {{e2}};\n}'),
  derive=lambda r: dict(r1=f'{eval(r["e1"].replace("Math.PI", "math.pi"), {"math": __import__("math")}):.2f}', r2=f'{eval(r["e2"].replace("Math.PI", "math.pi"), {"math": __import__("math")}):.2f}'),
  rows=[dict(what=w, A=A, fn=f, C1=c1, d1=d1, e1=e1, C2=c2, d2=d2, e2=e2) for w, A, f, c1, d1, e1, c2, d2, e2 in [
    ("hình học", "Hinh", "DienTich", "HinhTron", "bán kính 3: π·r²", "Math.PI * 3 * 3", "HinhChuNhat", "4 × 2.5", "4 * 2.5"),
    ("phí vận chuyển", "VanChuyen", "TinhPhi", "GiaoNhanh", "12 km × 8.5", "12 * 8.5", "GiaoTietKiem", "12 km × 4.25 + 10", "12 * 4.25 + 10"),
    ("lương", "NhanVien", "Luong", "FullTime", "15.5 triệu", "15.5", "PartTime", "80 giờ × 0.07 triệu", "80 * 0.07"),
    ("thể tích", "Khoi", "TheTich", "KhoiCau", "bán kính 2: 4/3·π·r³", "4.0 / 3 * Math.PI * 2 * 2 * 2", "KhoiHop", "2 × 3 × 4.5", "2 * 3 * 4.5"),
    ("vé", "Ve", "GiaVe", "VeNguoiLon", "120", "120", "VeTreEm", "120 × 0.6", "120 * 0.6"),
    ("lãi suất", "SoTietKiem", "Lai", "KyHan6Thang", "100 × 0.055 / 2", "100 * 0.055 / 2", "KyHan12Thang", "100 × 0.065", "100 * 0.065"),
    ("chu vi", "Hinh", "ChuVi", "HinhVuong", "cạnh 7.5: 4·a", "4 * 7.5", "HinhTron", "bán kính 5: 2·π·r", "2 * Math.PI * 5"),
    ("điểm", "BaiThi", "Diem", "TracNghiem", "34 câu đúng × 0.25", "34 * 0.25", "TuLuan", "7.75", "7.75")]])

T("r12b.2", "code", "t12b", "Interface và danh sách: {{what}}", 2,
  task=("Interface `{{I}}` có `int {{fn}}();`. Hai class `{{C1}}` ({{d1}}) và `{{C2}}` ({{d2}}) cài đặt interface. "
        "Tạo `List<{{I}}>` gồm 2 `{{C1}}` và 1 `{{C2}}`, in từng giá trị và tổng."),
  expect="{{r1}}\n{{r1}}\n{{r2}}\nTong: {{tot}}",
  hints=["`class {{C1}} : {{I}} { public int {{fn}}() => ...; }`"],
  sol=('var ds = new List<{{I}}> { new {{C1}}(), new {{C1}}(), new {{C2}}() };\nint tong = 0;\nforeach ({{I}} x in ds)\n{\n    Console.WriteLine(x.{{fn}}());\n    tong += x.{{fn}}();\n}\nConsole.WriteLine($"Tong: {tong}");\n\n'
       'interface {{I}}\n{\n    int {{fn}}();\n}\n\nclass {{C1}} : {{I}}\n{\n    public int {{fn}}() => {{e1}};\n}\n\nclass {{C2}} : {{I}}\n{\n    public int {{fn}}() => {{e2}};\n}'),
  derive=lambda r: (lambda a, b: dict(r1=a, r2=b, tot=2 * a + b))(eval(r["e1"].replace("/", "//")), eval(r["e2"].replace("/", "//"))),
  rows=[dict(what=w, I=I, fn=f, C1=c1, d1=d1, e1=e1, C2=c2, d2=d2, e2=e2) for w, I, f, c1, d1, e1, c2, d2, e2 in [
    ("thanh toán", "IThanhToan", "SoTien", "VeXe", "7000", "7000", "VeThang", "200000", "200000"), ("tính calo", "ICalo", "Calo", "Trung", "70 calo", "70", "BanhMi", "250 calo", "250"),
    ("điểm thưởng", "IDiemThuong", "Diem", "DonNho", "đơn 150k → 150000 / 10000", "150000 / 10000", "DonLon", "đơn 2 triệu → 2000000 / 10000 * 2", "2000000 / 10000 * 2"),
    ("thời lượng", "IThoiLuong", "Phut", "VideoNgan", "3 phút", "3", "KhoaHoc", "12 bài × 15 phút", "12 * 15"), ("cân nặng", "ICanNang", "Gam", "QuaTao", "180 g", "180", "BaoGao", "5 kg", "5 * 1000"),
    ("phí", "IPhi", "Phi", "PhiGuiXe", "5000", "5000", "PhiQuanLy", "65 m2 × 7000", "65 * 7000"), ("dung lượng", "IDungLuong", "MB", "AnhChup", "4 MB", "4", "Video", "2 GB = 2 × 1024", "2 * 1024")]])

T("r12b.3", "code", "t12b", "Một class nhiều interface: {{what}}", 2,
  task=("Hai interface: `{{I1}}` có `{{t1}} {{f1}}();` và `{{I2}}` có `void {{f2}}();`. Class `{{C}}` cài đặt **cả hai**. "
        "Tạo một `{{C}}`, gán vào biến kiểu `{{I1}}` để gọi `{{f1}}()`, và vào biến kiểu `{{I2}}` để gọi `{{f2}}()`."),
  expect="{{f1}}: {{r1}}\n{{msg}}",
  hints=["`class {{C}} : {{I1}}, {{I2}} { ... }`"],
  sol=('var o = new {{C}}();\n{{I1}} a = o;\n{{I2}} b = o;\nConsole.WriteLine($"{{f1}}: {a.{{f1}}()}");\nb.{{f2}}();\n\ninterface {{I1}}\n{\n    {{t1}} {{f1}}();\n}\n\ninterface {{I2}}\n{\n    void {{f2}}();\n}\n\n'
       'class {{C}} : {{I1}}, {{I2}}\n{\n    public {{t1}} {{f1}}() => {{v1}};\n    public void {{f2}}() => Console.WriteLine("{{msg}}");\n}'),
  derive=lambda r: dict(r1=r["v1"].strip('"').replace("m", "") if r["t1"] == "decimal" else r["v1"].strip('"')),
  rows=[dict(what=w, I1=i1, t1=t1, f1=f1, I2=i2, f2=f2, C=C, v1=v1, msg=m) for w, i1, t1, f1, i2, f2, C, v1, m in [
    ("hóa đơn", "IThanhToan", "decimal", "SoTien", "IIn", "In", "HoaDon", "1250000m", "In hoa don so 42"),
    ("điện thoại", "IGoiDien", "string", "SoMay", "IChupAnh", "Chup", "DienThoai", "\"0903456789\"", "Tach! Da chup anh"),
    ("máy in đa năng", "IMayIn", "int", "SoTrangDaIn", "IMayScan", "Scan", "MayDaNang", "1532", "Dang scan tai lieu"),
    ("xe lội nước", "IChayDuongBo", "int", "TocDoBo", "IChayDuoiNuoc", "BoiQuaSong", "XeLoiNuoc", "90", "Dang qua song"),
    ("đồng hồ thông minh", "IDoBuocChan", "int", "SoBuoc", "IThongBao", "Rung", "DongHo", "8450", "Rung: co tin nhan moi"),
    ("nhân viên kiêm nhiệm", "IKeToan", "decimal", "TongChi", "IBaoCao", "GuiBaoCao", "NhanVienKiemNhiem", "35500000m", "Da gui bao cao thang"),
    ("loa", "IPhatNhac", "string", "BaiDangPhat", "IBluetooth", "KetNoi", "LoaThongMinh", "\"Lofi Chill\"", "Da ket noi Bluetooth")]])

T("r12b.4", "code", "t12b", "Phương thức mẫu trong lớp trừu tượng: {{what}}", 3,
  task=("`abstract class {{A}}` có `protected abstract string {{step}}();` và `public void ThucHien()` in 3 dòng: `{{pre}}`, kết quả `{{step}}()`, `{{post}}`. "
        "Hai class con `{{C1}}` và `{{C2}}` chỉ cài đặt `{{step}}` (trả `\"{{s1}}\"` / `\"{{s2}}\"`). Gọi `ThucHien()` cho mỗi loại."),
  expect="{{pre}}\n{{s1}}\n{{post}}\n{{pre}}\n{{s2}}\n{{post}}",
  hints=["Phần chung nằm ở lớp cha, phần khác nhau giao cho class con — `ThucHien()` gọi `{{step}}()` của class thật."],
  sol=('{{A}}[] ds = { new {{C1}}(), new {{C2}}() };\nforeach (var x in ds) x.ThucHien();\n\nabstract class {{A}}\n{\n    protected abstract string {{step}}();\n    public void ThucHien()\n    {\n        Console.WriteLine("{{pre}}");\n        Console.WriteLine({{step}}());\n        Console.WriteLine("{{post}}");\n    }\n}\n\n'
       'class {{C1}} : {{A}}\n{\n    protected override string {{step}}() => "{{s1}}";\n}\n\nclass {{C2}} : {{A}}\n{\n    protected override string {{step}}() => "{{s2}}";\n}'),
  rows=[dict(what=w, A=A, step=s, pre=p, post=q, C1=c1, s1=s1, C2=c2, s2=s2) for w, A, s, p, q, c1, s1, c2, s2 in [
    ("pha đồ uống", "DoUong", "PhaChinh", "Dun nuoc", "Rot ra ly", "CaPhe", "Cho ca phe vao phin", "Tra", "Ngam tui tra 3 phut"),
    ("thanh toán", "ThanhToan", "XacThuc", "Kiem tra gio hang", "In bien lai", "TheNganHang", "Nhap ma PIN", "ViDienTu", "Quet ma QR"),
    ("gửi báo cáo", "BaoCao", "TaoNoiDung", "Mo mau bao cao", "Gui cho sep", "BaoCaoNgay", "Tong hop viec trong ngay", "BaoCaoThang", "Tong hop so lieu thang"),
    ("nấu mì", "MonMi", "NauChinh", "Dun soi nuoc", "Bay ra to", "MiXao", "Xao voi rau cai", "MiNuoc", "Cho goi gia vi"),
    ("đăng nhập", "DangNhap", "KiemTra", "Mo man hinh dang nhap", "Vao trang chu", "MatKhau", "So khop mat khau", "VanTay", "Quet van tay"),
    ("giao hàng", "GiaoHang", "VanChuyen", "Dong goi", "Giao den khach", "XeMay", "Shipper cho bang xe may", "Drone", "Drone bay den"),
    ("tập luyện", "BuoiTap", "BaiChinh", "Khoi dong 10 phut", "Gian co", "Gym", "Nang ta 45 phut", "Yoga", "Tap cac tu the 40 phut")]])

T("r12b.5", "code", "t12b", "Interface có property: {{what}}", 2,
  task=("Interface `{{I}}` có property `string Ten { get; }` và `int {{P}} { get; }`. Hai class `{{C1}}`, `{{C2}}` cài đặt (giá trị cố định). "
        "Viết hàm `static void In({{I}} x)` in `<Ten>: <{{P}}> {{u}}` và gọi cho cả hai."),
  expect="{{n1}}: {{v1}} {{u}}\n{{n2}}: {{v2}} {{u}}",
  hints=["Cài đặt property chỉ đọc: `public string Ten => \"{{n1}}\";`"],
  sol=('In(new {{C1}}());\nIn(new {{C2}}());\n\nstatic void In({{I}} x) => Console.WriteLine($"{x.Ten}: {x.{{P}}} {{u}}");\n\ninterface {{I}}\n{\n    string Ten { get; }\n    int {{P}} { get; }\n}\n\n'
       'class {{C1}} : {{I}}\n{\n    public string Ten => "{{n1}}";\n    public int {{P}} => {{v1}};\n}\n\nclass {{C2}} : {{I}}\n{\n    public string Ten => "{{n2}}";\n    public int {{P}} => {{v2}};\n}'),
  rows=[dict(what=w, I=I, P=P, u=u, C1=c1, n1=n1, v1=v1, C2=c2, n2=n2, v2=v2) for w, I, P, u, c1, n1, v1, c2, n2, v2 in [
    ("gói cước", "IGoiCuoc", "SoGB", "GB", "GoiNgay", "Goi ngay", "2", "GoiThang", "Goi thang", "60"), ("phòng", "IPhong", "SucChua", "nguoi", "PhongHop", "Phong hop", "12", "HoiTruong", "Hoi truong", "300"),
    ("xe", "IXe", "SoCho", "cho", "XeMay", "Xe may", "2", "XeKhach", "Xe khach", "45"), ("khóa học", "IKhoaHoc", "SoBai", "bai", "CoBan", "C# co ban", "24", "NangCao", "C# nang cao", "40"),
    ("món ăn", "IMonAn", "Calo", "kcal", "Salad", "Salad ga", "320", "Burger", "Burger bo", "780"), ("thiết bị", "IThietBi", "CongSuat", "W", "DenLed", "Den LED", "9", "MayLanh", "May lanh", "1200"),
    ("đường chạy", "IDuongChay", "DoDai", "km", "ChayNgan", "Chay vui", "5", "Marathon", "Marathon", "42")]])

T("r12b.6", "fix", "t12b", "Sửa lỗi thiếu cài đặt interface: {{what}}", 2,
  task="Class `{{C}}` khai báo cài đặt `{{I}}` nhưng **thiếu một phương thức** của interface nên không biên dịch. Thêm phương thức còn thiếu để in đúng.",
  starter=('{{I}} x = new {{C}}();\nx.{{f1}}();\nx.{{f2}}();\n\ninterface {{I}}\n{\n    void {{f1}}();\n    void {{f2}}();\n}\n\nclass {{C}} : {{I}}\n{\n    public void {{f1}}() => Console.WriteLine("{{m1}}");\n}'),
  expect="{{m1}}\n{{m2}}",
  hints=["Đọc lỗi Rider: nó ghi rõ thành phần nào của `{{I}}` chưa được cài đặt."],
  sol=('{{I}} x = new {{C}}();\nx.{{f1}}();\nx.{{f2}}();\n\ninterface {{I}}\n{\n    void {{f1}}();\n    void {{f2}}();\n}\n\nclass {{C}} : {{I}}\n{\n    public void {{f1}}() => Console.WriteLine("{{m1}}");\n    public void {{f2}}() => Console.WriteLine("{{m2}}");\n}'),
  rows=[dict(what=w, I=I, C=C, f1=f1, m1=m1, f2=f2, m2=m2) for w, I, C, f1, m1, f2, m2 in [
    ("máy phát nhạc", "IPhatNhac", "MayMp3", "Phat", "Dang phat", "Dung", "Da dung"), ("cửa tự động", "ICua", "CuaKinh", "Mo", "Cua mo", "Dong", "Cua dong"),
    ("đèn", "IDen", "DenNgu", "Bat", "Den sang", "Tat", "Den tat"), ("kết nối", "IKetNoi", "KetNoiWifi", "Mo", "Da ket noi", "Ngat", "Da ngat ket noi"),
    ("tài khoản", "ITaiKhoan", "TaiKhoanEmail", "DangNhap", "Dang nhap thanh cong", "DangXuat", "Da dang xuat"), ("máy giặt", "IMayGiat", "MayGiatCuaTruoc", "Giat", "Dang giat", "Vat", "Dang vat"),
    ("trò chơi", "ITroChoi", "CoVua", "BatDau", "Van moi bat dau", "KetThuc", "Van dau ket thuc")]])

T("r12b.7", "fix", "t12b", "Sửa lỗi tạo lớp trừu tượng: {{what}}", 2,
  task="Code chính cố `new {{A}}()` nhưng `{{A}}` là `abstract` nên không biên dịch. Viết thêm class con `{{C}}` cài đặt `{{fn}}()` trả `{{v}}`, và tạo đối tượng từ class con đó.",
  starter='{{A}} x = new {{A}}();\nConsole.WriteLine($"{{label}}: {x.{{fn}}()}");\n\nabstract class {{A}}\n{\n    public abstract int {{fn}}();\n}',
  expect="{{label}}: {{v}}",
  hints=["Lớp trừu tượng không `new` được; nhưng biến kiểu `{{A}}` vẫn chứa được đối tượng của class con."],
  sol='{{A}} x = new {{C}}();\nConsole.WriteLine($"{{label}}: {x.{{fn}}()}");\n\nabstract class {{A}}\n{\n    public abstract int {{fn}}();\n}\n\nclass {{C}} : {{A}}\n{\n    public override int {{fn}}() => {{v}};\n}',
  rows=[dict(what=w, A=A, C=C, fn=f, v=v, label=l) for w, A, C, f, v, l in [
    ("phương tiện", "PhuongTien", "XeBuyt", "SoCho", "40", "So cho"), ("hình", "Hinh", "TamGiac", "SoCanh", "3", "So canh"), ("sản phẩm", "SanPham", "Laptop", "BaoHanhThang", "24", "Bao hanh (thang)"),
    ("tài khoản", "TaiKhoan", "TaiKhoanThuong", "HanMuc", "5000000", "Han muc"), ("nhân viên", "NhanVien", "ThucTap", "SoNgayPhep", "6", "Ngay phep"), ("máy", "May", "MayIn", "TocDo", "30", "Trang/phut"),
    ("lớp học", "LopHoc", "LopToi", "SiSo", "25", "Si so")]])

# ============ Tong hop Level 12 ============
T("r12x.1", "code", "t10a+t11b+t12a+t12b", "Tổng hợp L12 · Quản lý {{what}}", 3,
  task=("Hệ thống {{what}}:\n- `interface ICoGia { int Gia(); }`\n- `abstract class {{A}} : ICoGia` có `Ten` (gán qua constructor), `abstract int Gia()`, và `override ToString()` trả `<Ten> - <Gia()>`\n"
        "- `{{C1}}` giá = `{{e1t}}`; `{{C2}}` giá = `{{e2t}}` (mỗi class có thêm property số riêng nhận qua constructor)\n"
        "Tạo `List<{{A}}>` theo dữ liệu dưới, in từng mục (dùng `ToString`), tổng giá và mục đắt nhất.\n```text\n{{data_t}}\n```"),
  expect="{{l1}}\n{{l2}}\n{{l3}}\nTong: {{tot}}\nDat nhat: {{top}}",
  hints=["Mục đắt nhất: duyệt và giữ biến `{{A}} max`, so `x.Gia() > max.Gia()`."],
  sol=('var ds = new List<{{A}}> { {{news}} };\nint tong = 0;\n{{A}} max = ds[0];\nforeach (var x in ds)\n{\n    Console.WriteLine(x);\n    tong += x.Gia();\n    if (x.Gia() > max.Gia()) max = x;\n}\nConsole.WriteLine($"Tong: {tong}");\nConsole.WriteLine($"Dat nhat: {max.Ten}");\n\n'
       'interface ICoGia\n{\n    int Gia();\n}\n\nabstract class {{A}} : ICoGia\n{\n    public string Ten { get; }\n    protected {{A}}(string ten) { Ten = ten; }\n    public abstract int Gia();\n    public override string ToString() => $"{Ten} - {Gia()}";\n}\n\n'
       'class {{C1}} : {{A}}\n{\n    public int {{p1}} { get; }\n    public {{C1}}(string ten, int x) : base(ten) { {{p1}} = x; }\n    public override int Gia() => {{e1}};\n}\n\n'
       'class {{C2}} : {{A}}\n{\n    public int {{p2}} { get; }\n    public {{C2}}(string ten, int x) : base(ten) { {{p2}} = x; }\n    public override int Gia() => {{e2}};\n}'),
  derive=lambda r: (lambda items: (lambda prices: dict(
        news=", ".join(f'new {r["C1"] if k == 1 else r["C2"]}("{n}", {x})' for k, n, x in items),
        data_t=" / ".join(f'{r["C1"] if k == 1 else r["C2"]} "{n}" ({r["p1"] if k == 1 else r["p2"]} = {x})' for k, n, x in items),
        l1=f"{items[0][1]} - {prices[0]}", l2=f"{items[1][1]} - {prices[1]}", l3=f"{items[2][1]} - {prices[2]}", tot=sum(prices),
        top=items[max(range(3), key=lambda i: (prices[i], -i))][1]))(
        [eval((r["e1"] if k == 1 else r["e2"]).replace(r["p1"] if k == 1 else r["p2"], str(x)).replace("/", "//")) for k, n, x in items]))(
      [(int(a.split(":")[0]), a.split(":")[1], int(a.split(":")[2])) for a in r["items"].split(";")]),
  rows=[dict(what=w, A=A, C1=c1, p1=p1, e1=e1, e1t=t1, C2=c2, p2=p2, e2=e2, e2t=t2, items=it) for w, A, c1, p1, e1, t1, c2, p2, e2, t2, it in [
    ("vé sự kiện", "Ve", "VeThuong", "SoNguoi", "SoNguoi * 150000", "số người × 150000", "VeVip", "SoNguoi", "SoNguoi * 400000 + 100000", "số người × 400000 + 100000", "1:Ve gia dinh:4;2:Ve VIP cap:2;1:Ve le:1"),
    ("thuê xe", "ThueXe", "XeMay", "SoNgay", "SoNgay * 150000", "số ngày × 150000", "OTo", "SoNgay", "SoNgay * 900000", "số ngày × 900000", "1:Vision:3;2:Vios:2;1:Wave:7"),
    ("khóa học", "KhoaHoc", "Online", "SoBai", "SoBai * 30000", "số bài × 30000", "Offline", "SoBuoi", "SoBuoi * 200000", "số buổi × 200000", "1:C# online:40;2:C# tai lop:8;1:SQL online:25"),
    ("gửi hàng", "GoiHang", "GoiThuong", "SoKg", "SoKg * 18000", "số kg × 18000", "GoiHoaToc", "SoKg", "SoKg * 35000 + 20000", "số kg × 35000 + 20000", "1:Sach:5;2:Thuoc:1;1:Quan ao:3"),
    ("phòng nghỉ", "Phong", "PhongDon", "SoDem", "SoDem * 500000", "số đêm × 500000", "PhongSuite", "SoDem", "SoDem * 1800000", "số đêm × 1800000", "1:P101:3;2:S01:1;1:P102:4"),
    ("quảng cáo", "QuangCao", "Banner", "SoNgay", "SoNgay * 200000", "số ngày × 200000", "Video", "SoGiay", "SoGiay * 15000", "số giây × 15000", "1:Banner Tet:10;2:Clip 30s:30;1:Banner he:5"),
    ("thuê sân", "ThueSan", "SanCau", "SoGio", "SoGio * 80000", "số giờ × 80000", "SanBong", "SoGio", "SoGio * 350000", "số giờ × 350000", "1:San cau 1:3;2:San 5 nguoi:2;1:San cau 2:6")]])
