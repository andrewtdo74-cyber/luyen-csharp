"""Level 11 - OOP co ban: t11a (class, object, constructor), t11b (property, dong goi, static)"""
from lib import T

# Boi canh chung: mot doi tuong co 1 thuoc tinh chu (ten) + 1 thuoc tinh so
OBJ = [
    # what, Class, sField, sLabel, nField, nLabel, unit, (s1,n1), (s2,n2), (s3,n3)
    ("sách", "Sach", "tenSach", "Sach", "soTrang", "so trang", "trang", ("Sapiens", 512), ("Deep Work", 296), ("Nha Gia Kim", 228)),
    ("học viên", "HocVien", "hoTen", "Hoc vien", "diem", "diem", "diem", ("Mai", 85), ("Tuan", 72), ("Lan", 91)),
    ("sản phẩm", "SanPham", "ten", "San pham", "tonKho", "ton kho", "cai", ("Ban phim", 12), ("Chuot", 30), ("Tai nghe", 7)),
    ("phòng khách sạn", "Phong", "maPhong", "Phong", "soGiuong", "so giuong", "giuong", ("P101", 1), ("P205", 2), ("P310", 3)),
    ("nhân viên", "NhanVien", "ten", "Nhan vien", "soNgayPhep", "ngay phep", "ngay", ("Hung", 12), ("Thao", 8), ("Son", 15)),
    ("xe", "Xe", "bienSo", "Xe", "soKm", "so km", "km", ("59X1-23456", 15200), ("51G-88888", 4300), ("30A-12345", 98000)),
    ("thú cưng", "ThuCung", "ten", "Thu cung", "tuoi", "tuoi", "tuoi", ("Mochi", 2), ("Lu", 5), ("Mun", 1)),
    ("bài hát", "BaiHat", "tenBai", "Bai", "luotNghe", "luot nghe", "luot", ("Bai A", 1200), ("Bai B", 560), ("Bai C", 8900)),
]

def objrow(o):
    w, C, sf, sl, nf, nl, u, a, b, c = o
    return dict(what=w, C=C, sf=sf, sl=sl, nf=nf, nl=nl, u=u, s1=a[0], n1=a[1], s2=b[0], n2=b[1], s3=c[0], n3=c[1])

ROWS = [objrow(o) for o in OBJ]

# ============ t11a ============
T("r11a.1", "code", "t11a", "Class đầu tiên: {{what}}", 1,
  task=("Viết `class {{C}}` có 2 field `private`: `string {{sf}}` và `int {{nf}}`, một constructor nhận 2 tham số, và phương thức `public void GioiThieu()` in `{{sl}}: <{{sf}}> - <{{nf}}> {{u}}`.\n"
        "Tạo 2 đối tượng (`{{s1}}`/`{{n1}}`, `{{s2}}`/`{{n2}}`) và gọi `GioiThieu()`."),
  expect="{{sl}}: {{s1}} - {{n1}} {{u}}\n{{sl}}: {{s2}} - {{n2}} {{u}}",
  hints=["Trong constructor: `this.{{sf}} = {{sf}};` — `this` là đối tượng đang được tạo.", "Class viết **bên dưới** phần code chính trong `Program.cs`."],
  sol=('var a = new {{C}}("{{s1}}", {{n1}});\nvar b = new {{C}}("{{s2}}", {{n2}});\na.GioiThieu();\nb.GioiThieu();\n\nclass {{C}}\n{\n    private string {{sf}};\n    private int {{nf}};\n\n'
       '    public {{C}}(string {{sf}}, int {{nf}})\n    {\n        this.{{sf}} = {{sf}};\n        this.{{nf}} = {{nf}};\n    }\n\n    public void GioiThieu()\n    {\n        Console.WriteLine($"{{sl}}: {{{sf}}} - {{{nf}}} {{u}}");\n    }\n}'),
  rows=ROWS)

T("r11a.2", "code", "t11a", "Phương thức tính toán: {{what}}", 1,
  task=("`class {{C}}` có field `string ten`, `int soLuong`, `int donGia` (constructor nhận đủ 3). Thêm `public int ThanhTien()` trả về `soLuong * donGia`. "
        "Tạo 3 đối tượng {{what}} rồi in thành tiền từng cái."),
  expect="{{a}}: {{ta}}\n{{b}}: {{tb}}\n{{c}}: {{tc}}",
  hints=["Phương thức dùng trực tiếp field của chính đối tượng: `return soLuong * donGia;`"],
  sol=('var x1 = new {{C}}("{{a}}", {{qa}}, {{pa}});\nvar x2 = new {{C}}("{{b}}", {{qb}}, {{pb}});\nvar x3 = new {{C}}("{{c}}", {{qc}}, {{pc}});\n'
       'Console.WriteLine($"{{a}}: {x1.ThanhTien()}");\nConsole.WriteLine($"{{b}}: {x2.ThanhTien()}");\nConsole.WriteLine($"{{c}}: {x3.ThanhTien()}");\n\n'
       'class {{C}}\n{\n    private string ten;\n    private int soLuong;\n    private int donGia;\n\n    public {{C}}(string ten, int soLuong, int donGia)\n    {\n        this.ten = ten;\n        this.soLuong = soLuong;\n        this.donGia = donGia;\n    }\n\n    public int ThanhTien()\n    {\n        return soLuong * donGia;\n    }\n}'),
  derive=lambda r: dict(ta=int(r["qa"]) * int(r["pa"]), tb=int(r["qb"]) * int(r["pb"]), tc=int(r["qc"]) * int(r["pc"])),
  rows=[dict(what=w, C=C, a=a, qa=qa, pa=pa, b=b, qb=qb, pb=pb, c=c, qc=qc, pc=pc) for w, C, a, qa, pa, b, qb, pb, c, qc, pc in [
    ("món trong hóa đơn", "MonAn", "Pho", "2", "55000", "Tra da", "3", "5000", "Nem", "1", "45000"), ("dòng đơn hàng", "DongDon", "Ao", "3", "149000", "Quan", "1", "299000", "Mu", "2", "89000"),
    ("vé", "LoaiVe", "Thuong", "4", "95000", "VIP", "2", "150000", "Doi", "1", "180000"), ("vật tư", "VatTu", "Xi mang", "20", "92000", "Gach", "500", "1500", "Cat", "3", "350000"),
    ("khóa học", "KhoaHoc", "C#", "2", "1500000", "SQL", "1", "990000", "Git", "3", "300000"), ("phòng đặt", "DatPhong", "Phong don", "2", "500000", "Phong doi", "3", "750000", "Suite", "1", "2000000"),
    ("linh kiện", "LinhKien", "RAM", "2", "850000", "SSD", "1", "1290000", "Quat", "4", "120000")]])

T("r11a.3", "code", "t11a", "Đối tượng có trạng thái: {{what}}", 2,
  task=("`class {{C}}` có field `private int {{f}}` (khởi tạo qua constructor), phương thức `{{inc}}(int x)` cộng thêm, và `{{dec}}(int x)` trừ đi — "
        "nhưng nếu không đủ thì in `{{fail}}` và không trừ. Phương thức `In()` in `{{label}}: <giá trị>`.\n"
        "Chạy: tạo với `{{s}}`, `{{inc}}({{a}})`, `{{dec}}({{b}})`, `{{dec}}({{c}})`, rồi `In()`."),
  expect="{{m3}}{{label}}: {{final}}",
  hints=["`if (x > {{f}}) Console.WriteLine(\"{{fail}}\"); else {{f}} -= x;`"],
  sol=('var o = new {{C}}({{s}});\no.{{inc}}({{a}});\no.{{dec}}({{b}});\no.{{dec}}({{c}});\no.In();\n\nclass {{C}}\n{\n    private int {{f}};\n\n    public {{C}}(int {{f}})\n    {\n        this.{{f}} = {{f}};\n    }\n\n'
       '    public void {{inc}}(int x)\n    {\n        {{f}} += x;\n    }\n\n    public void {{dec}}(int x)\n    {\n        if (x > {{f}})\n            Console.WriteLine("{{fail}}");\n        else\n            {{f}} -= x;\n    }\n\n    public void In()\n    {\n        Console.WriteLine($"{{label}}: {{{f}}}");\n    }\n}'),
  derive=None, rows=[])

T("r11a.4", "fix", "t11a", "Sửa lỗi quên this: {{what}}", 2,
  task="Chương trình tạo {{what}} chạy được nhưng in ra **giá trị rỗng / 0**: constructor đang gán tham số cho chính nó. Sửa constructor.",
  starter=('var x = new {{C}}("{{s1}}", {{n1}});\nx.GioiThieu();\n\nclass {{C}}\n{\n    private string {{sf}};\n    private int {{nf}};\n\n    public {{C}}(string {{sf}}, int {{nf}})\n    {\n        {{sf}} = {{sf}};\n        {{nf}} = {{nf}};\n    }\n\n'
           '    public void GioiThieu()\n    {\n        Console.WriteLine($"{{sl}}: {{{sf}}} - {{{nf}}} {{u}}");\n    }\n}'),
  expect="{{sl}}: {{s1}} - {{n1}} {{u}}",
  hints=["Tham số trùng tên field: `{{sf}} = {{sf}};` gán tham số cho chính tham số. Dùng `this.{{sf}}` để chỉ field."],
  sol=('var x = new {{C}}("{{s1}}", {{n1}});\nx.GioiThieu();\n\nclass {{C}}\n{\n    private string {{sf}};\n    private int {{nf}};\n\n    public {{C}}(string {{sf}}, int {{nf}})\n    {\n        this.{{sf}} = {{sf}};\n        this.{{nf}} = {{nf}};\n    }\n\n'
       '    public void GioiThieu()\n    {\n        Console.WriteLine($"{{sl}}: {{{sf}}} - {{{nf}}} {{u}}");\n    }\n}'),
  rows=ROWS[:7])

T("r11a.5", "code", "t11a", "Mảng đối tượng: {{what}}", 2,
  task=("Dùng `class {{C}}` (field `{{sf}}`, `{{nf}}`, constructor, và phương thức `public int Lay{{N}}() => {{nf}};`). Tạo **mảng** 3 đối tượng {{what}}, "
        "duyệt `foreach` để in từng cái và tính tổng {{nl}}."),
  expect="{{s1}}: {{n1}}\n{{s2}}: {{n2}}\n{{s3}}: {{n3}}\nTong {{nl}}: {{tot}}",
  hints=["`{{C}}[] ds = { new {{C}}(\"{{s1}}\", {{n1}}), ... };`", "Thêm phương thức `public void In() => Console.WriteLine($\"{{{sf}}}: {{{nf}}}\");`"],
  sol=('{{C}}[] ds = { new {{C}}("{{s1}}", {{n1}}), new {{C}}("{{s2}}", {{n2}}), new {{C}}("{{s3}}", {{n3}}) };\nint tong = 0;\nforeach ({{C}} x in ds)\n{\n    x.In();\n    tong += x.Lay{{N}}();\n}\nConsole.WriteLine($"Tong {{nl}}: {tong}");\n\n'
       'class {{C}}\n{\n    private string {{sf}};\n    private int {{nf}};\n\n    public {{C}}(string {{sf}}, int {{nf}})\n    {\n        this.{{sf}} = {{sf}};\n        this.{{nf}} = {{nf}};\n    }\n\n    public int Lay{{N}}() => {{nf}};\n\n    public void In() => Console.WriteLine($"{{{sf}}}: {{{nf}}}");\n}'),
  derive=lambda r: dict(N=r["nf"][0].upper() + r["nf"][1:], tot=int(r["n1"]) + int(r["n2"]) + int(r["n3"])),
  rows=ROWS[:7])

T("r11a.6", "code", "t11a", "Hai constructor: {{what}}", 2,
  task=("`class {{C}}` có field `string ten`, `int {{nf}}`. Viết **hai constructor**: một nhận cả 2 tham số, một chỉ nhận `ten` và gán `{{nf}} = {{d}}` (mặc định). "
        "Thêm `In()` in `<ten> ({{nl}}: <{{nf}}>)`. Tạo một đối tượng bằng mỗi constructor."),
  expect="{{s1}} ({{nl}}: {{n1}})\n{{s2}} ({{nl}}: {{d}})",
  hints=["Constructor ngắn có thể gọi constructor đầy đủ: `public {{C}}(string ten) : this(ten, {{d}}) { }`"],
  sol=('var a = new {{C}}("{{s1}}", {{n1}});\nvar b = new {{C}}("{{s2}}");\na.In();\nb.In();\n\nclass {{C}}\n{\n    private string ten;\n    private int {{nf}};\n\n    public {{C}}(string ten, int {{nf}})\n    {\n        this.ten = ten;\n        this.{{nf}} = {{nf}};\n    }\n\n'
       '    public {{C}}(string ten) : this(ten, {{d}}) { }\n\n    public void In() => Console.WriteLine($"{ten} ({{nl}}: {{{nf}}})");\n}'),
  derive=None, rows=[])

T("r11a.7", "fix", "t11a", "Sửa lỗi truy cập private: {{what}}", 1,
  task="Chương trình {{what}} không biên dịch được vì code bên ngoài đọc thẳng field `private`. **Giữ nguyên `private`**, sửa phần code chính để dùng phương thức có sẵn trong class.",
  starter=('var x = new {{C}}("{{s1}}", {{n1}});\nConsole.WriteLine($"{{sl}}: {x.{{sf}}} - {x.{{nf}}} {{u}}");\n\nclass {{C}}\n{\n    private string {{sf}};\n    private int {{nf}};\n\n    public {{C}}(string {{sf}}, int {{nf}})\n    {\n        this.{{sf}} = {{sf}};\n        this.{{nf}} = {{nf}};\n    }\n\n'
           '    public void GioiThieu()\n    {\n        Console.WriteLine($"{{sl}}: {{{sf}}} - {{{nf}}} {{u}}");\n    }\n}'),
  expect="{{sl}}: {{s1}} - {{n1}} {{u}}",
  hints=["Field `private` chỉ dùng được bên trong class. Class đã có sẵn phương thức in thông tin."],
  sol=('var x = new {{C}}("{{s1}}", {{n1}});\nx.GioiThieu();\n\nclass {{C}}\n{\n    private string {{sf}};\n    private int {{nf}};\n\n    public {{C}}(string {{sf}}, int {{nf}})\n    {\n        this.{{sf}} = {{sf}};\n        this.{{nf}} = {{nf}};\n    }\n\n'
       '    public void GioiThieu()\n    {\n        Console.WriteLine($"{{sl}}: {{{sf}}} - {{{nf}}} {{u}}");\n    }\n}'),
  rows=ROWS[1:8])

# ============ t11b ============
T("r11b.1", "code", "t11b", "Auto-property và khởi tạo nhanh: {{what}}", 1,
  task=("`class {{C}}` có 2 auto-property `public string {{P1}} { get; set; }` và `public int {{P2}} { get; set; }`. "
        "Tạo 2 đối tượng bằng **object initializer** (`new {{C}} { {{P1}} = ..., {{P2}} = ... }`), sau đó đổi `{{P2}}` của đối tượng thứ hai thành `{{nn}}` và in cả hai."),
  expect="{{s1}} - {{n1}}\n{{s2}} - {{nn}}",
  hints=["Đọc/ghi property như biến: `b.{{P2}} = {{nn}};`"],
  sol=('var a = new {{C}} { {{P1}} = "{{s1}}", {{P2}} = {{n1}} };\nvar b = new {{C}} { {{P1}} = "{{s2}}", {{P2}} = {{n2}} };\nb.{{P2}} = {{nn}};\nConsole.WriteLine($"{a.{{P1}}} - {a.{{P2}}}");\nConsole.WriteLine($"{b.{{P1}}} - {b.{{P2}}}");\n\n'
       'class {{C}}\n{\n    public string {{P1}} { get; set; }\n    public int {{P2}} { get; set; }\n}'),
  derive=lambda r: dict(P1=r["sf"][0].upper() + r["sf"][1:], P2=r["nf"][0].upper() + r["nf"][1:], nn=int(r["n2"]) + 1),
  rows=ROWS)

T("r11b.2", "code", "t11b", "Property có kiểm tra: {{what}}", 2,
  task=("`class {{C}}` có property `{{P}}` dùng field riêng `{{f}}`: trong `set`, nếu giá trị **nhỏ hơn {{lo}}** thì gán `{{lo}}`, **lớn hơn {{hi}}** thì gán `{{hi}}`, còn lại gán bình thường. "
        "Gán lần lượt `{{a}}`, `{{b}}`, `{{c}}` và in giá trị thực sự được lưu sau mỗi lần."),
  expect="{{P}} = {{ra}}\n{{P}} = {{rb}}\n{{P}} = {{rc}}",
  hints=["`set { if (value < {{lo}}) {{f}} = {{lo}}; else if (value > {{hi}}) {{f}} = {{hi}}; else {{f}} = value; }` — `value` là giá trị được gán."],
  sol=('var o = new {{C}}();\no.{{P}} = {{a}};\nConsole.WriteLine($"{{P}} = {o.{{P}}}");\no.{{P}} = {{b}};\nConsole.WriteLine($"{{P}} = {o.{{P}}}");\no.{{P}} = {{c}};\nConsole.WriteLine($"{{P}} = {o.{{P}}}");\n\n'
       'class {{C}}\n{\n    private int {{f}};\n    public int {{P}}\n    {\n        get => {{f}};\n        set\n        {\n            if (value < {{lo}}) {{f}} = {{lo}};\n            else if (value > {{hi}}) {{f}} = {{hi}};\n            else {{f}} = value;\n        }\n    }\n}'),
  derive=lambda r: {f"r{k}": max(int(r["lo"]), min(int(r["hi"]), int(r[k]))) for k in ("a", "b", "c")},
  rows=[dict(what=w, C=C, P=P, f=f, lo=lo, hi=hi, a=a, b=b, c=c) for w, C, P, f, lo, hi, a, b, c in [
    ("âm lượng loa", "Loa", "AmLuong", "amLuong", "0", "100", "50", "120", "-5"), ("điểm thi", "BaiThi", "Diem", "diem", "0", "10", "11", "7", "-2"),
    ("pin điện thoại", "DienThoai", "Pin", "pin", "0", "100", "85", "-10", "150"), ("nhiệt độ máy lạnh", "MayLanh", "NhietDo", "nhietDo", "16", "30", "10", "24", "35"),
    ("tốc độ quạt", "Quat", "TocDo", "tocDo", "1", "5", "3", "9", "0"), ("độ sáng màn hình", "ManHinh", "DoSang", "doSang", "10", "100", "5", "60", "200"),
    ("số sao đánh giá", "DanhGia", "SoSao", "soSao", "1", "5", "6", "0", "4")]])

T("r11b.3", "code", "t11b", "Property tính toán: {{what}}", 1,
  task="`class {{C}}` có auto-property `{{A}}` và `{{B}}` (int) và property chỉ đọc tính toán `public int {{R}} => {{expr}};`. Tạo đối tượng {{what}} với `{{A}} = {{a}}`, `{{B}} = {{b}}` rồi in `{{R}}`; đổi `{{B}}` thành `{{b2}}` và in lại.",
  expect="{{R}}: {{r1}}\n{{R}}: {{r2}}",
  hints=["Property `=>` tính lại mỗi lần được đọc, nên đổi `{{B}}` thì `{{R}}` đổi theo."],
  sol='var o = new {{C}} { {{A}} = {{a}}, {{B}} = {{b}} };\nConsole.WriteLine($"{{R}}: {o.{{R}}}");\no.{{B}} = {{b2}};\nConsole.WriteLine($"{{R}}: {o.{{R}}}");\n\nclass {{C}}\n{\n    public int {{A}} { get; set; }\n    public int {{B}} { get; set; }\n    public int {{R}} => {{expr}};\n}',
  derive=lambda r: dict(r1=eval(r["py"], {}, {r["A"]: int(r["a"]), r["B"]: int(r["b"])}), r2=eval(r["py"], {}, {r["A"]: int(r["a"]), r["B"]: int(r["b2"])})),
  rows=[dict(what=w, C=C, A=A, B=B, R=R, expr=e, py=p, a=a, b=b, b2=b2) for w, C, A, B, R, e, p, a, b, b2 in [
    ("hình chữ nhật", "HinhChuNhat", "Dai", "Rong", "DienTich", "Dai * Rong", "Dai * Rong", "8", "5", "7"),
    ("dòng hóa đơn", "DongHoaDon", "DonGia", "SoLuong", "ThanhTien", "DonGia * SoLuong", "DonGia * SoLuong", "45000", "2", "5"),
    ("tài khoản game", "NguoiChoi", "Thang", "Thua", "TongTran", "Thang + Thua", "Thang + Thua", "12", "4", "9"),
    ("thời gian", "ThoiGian", "Gio", "Phut", "TongPhut", "Gio * 60 + Phut", "Gio * 60 + Phut", "2", "15", "45"),
    ("kho", "Kho", "Nhap", "Xuat", "Ton", "Nhap - Xuat", "Nhap - Xuat", "500", "120", "380"),
    ("trận đấu", "TranDau", "BanThang", "BanThua", "HieuSo", "BanThang - BanThua", "BanThang - BanThua", "3", "1", "4"),
    ("lương", "BangLuong", "LuongCoBan", "Thuong", "TongLuong", "LuongCoBan + Thuong", "LuongCoBan + Thuong", "10000000", "1500000", "3000000")]])

T("r11b.4", "code", "t11b", "Mã tự tăng bằng static: {{what}}", 2,
  task=("`class {{C}}` có `private static int dem = {{start}};`, property chỉ đọc `public int Ma { get; }` và `public string Ten { get; }`. "
        "Constructor nhận `ten`, tăng `dem` rồi gán `Ma = dem`. Tạo 3 {{what}} và in `<Ma> - <Ten>`."),
  expect="{{m1}} - {{a}}\n{{m2}} - {{b}}\n{{m3}} - {{c}}",
  hints=["`dem` là `static` nên dùng chung cho mọi đối tượng: `dem++; Ma = dem;`"],
  sol=('var x1 = new {{C}}("{{a}}");\nvar x2 = new {{C}}("{{b}}");\nvar x3 = new {{C}}("{{c}}");\nConsole.WriteLine($"{x1.Ma} - {x1.Ten}");\nConsole.WriteLine($"{x2.Ma} - {x2.Ten}");\nConsole.WriteLine($"{x3.Ma} - {x3.Ten}");\n\n'
       'class {{C}}\n{\n    private static int dem = {{start}};\n    public int Ma { get; }\n    public string Ten { get; }\n\n    public {{C}}(string ten)\n    {\n        dem++;\n        Ma = dem;\n        Ten = ten;\n    }\n}'),
  derive=lambda r: dict(m1=int(r["start"]) + 1, m2=int(r["start"]) + 2, m3=int(r["start"]) + 3),
  rows=[dict(what=w, C=C, start=s, a=a, b=b, c=c) for w, C, s, a, b, c in [
    ("đơn hàng", "DonHang", "1000", "Ao thun", "Giay", "Balo"), ("vé xe", "Ve", "0", "Lan", "Minh", "Hoa"), ("thành viên", "ThanhVien", "2025000", "An", "Binh", "Chi"),
    ("hồ sơ", "HoSo", "500", "Ho so A", "Ho so B", "Ho so C"), ("phiếu khám", "PhieuKham", "20", "Ba Nam", "Co Thu", "Anh Duc"), ("ticket hỗ trợ", "Ticket", "9000", "Loi dang nhap", "Quen mat khau", "Doi email"),
    ("bài viết", "BaiViet", "41", "Gioi thieu C#", "Vong lap", "Mang")]])

T("r11b.5", "code", "t11b", "Đếm đối tượng bằng static: {{what}}", 1,
  task="`class {{C}}` có `public static int TongSo = 0;` và constructor tăng `TongSo` lên 1. Tạo {{n}} {{what}} bằng vòng `for`, rồi in `{{C}}.TongSo`.",
  expect="Da tao {{n}} {{u}}\nTongSo = {{n}}",
  hints=["Truy cập thành phần `static` qua tên class: `{{C}}.TongSo`."],
  sol='for (int i = 0; i < {{n}}; i++)\n{\n    new {{C}}();\n}\nConsole.WriteLine($"Da tao {{{C}}.TongSo} {{u}}");\nConsole.WriteLine($"TongSo = {{{C}}.TongSo}");\n\nclass {{C}}\n{\n    public static int TongSo = 0;\n    public {{C}}() { TongSo++; }\n}',
  rows=[dict(what=w, C=C, n=n, u=u) for w, C, n, u in [("khách truy cập", "KhachTruyCap", "7", "khach"), ("viên đạn trong game", "VienDan", "12", "vien dan"), ("tin nhắn", "TinNhan", "5", "tin nhan"),
                                                       ("ô cửa sổ", "CuaSo", "3", "cua so"), ("con zombie", "Zombie", "20", "zombie"), ("kết nối", "KetNoi", "4", "ket noi"), ("hóa đơn", "HoaDon", "9", "hoa don")]])

T("r11b.6", "code", "t11b", "Phương thức static tiện ích: {{what}}", 1,
  task="Tạo `static class {{C}}` có `public const int {{K}} = {{kv}};` và phương thức `public static int {{fn}}(int x) => {{expr}};`. Gọi `{{C}}.{{fn}}` cho `{{a}}` và `{{b}}`.",
  expect="{{fn}}({{a}}) = {{ra}}\n{{fn}}({{b}}) = {{rb}}",
  hints=["Không cần `new`: gọi trực tiếp `{{C}}.{{fn}}({{a}})`."],
  sol='Console.WriteLine($"{{fn}}({{a}}) = {{{C}}.{{fn}}({{a}})}");\nConsole.WriteLine($"{{fn}}({{b}}) = {{{C}}.{{fn}}({{b}})}");\n\nstatic class {{C}}\n{\n    public const int {{K}} = {{kv}};\n    public static int {{fn}}(int x) => {{expr}};\n}',
  derive=lambda r: dict(ra=eval(r["expr"].replace(r["K"], r["kv"]).replace("/", "//"), {}, dict(x=int(r["a"]))), rb=eval(r["expr"].replace(r["K"], r["kv"]).replace("/", "//"), {}, dict(x=int(r["b"])))),
  rows=[dict(what=w, C=C, K=K, kv=kv, fn=f, expr=e, a=a, b=b) for w, C, K, kv, f, e, a, b in [
    ("đổi giờ", "ThoiGian", "PhutMoiGio", "60", "RaPhut", "x * PhutMoiGio", "3", "8"), ("tính thuế", "Thue", "PhanTram", "10", "TienThue", "x * PhanTram / 100", "250000", "1990000"),
    ("đổi tiền", "TyGia", "VndMoiUsd", "25400", "RaVnd", "x * VndMoiUsd", "20", "150"), ("tính điểm thưởng", "DiemThuong", "DiemMoiNghin", "2", "TinhDiem", "x / 1000 * DiemMoiNghin", "356000", "89000"),
    ("đổi tuần", "Lich", "NgayMoiTuan", "7", "RaNgay", "x * NgayMoiTuan", "4", "52"), ("phí ship", "VanChuyen", "PhiMoiKm", "5000", "TinhPhi", "x * PhiMoiKm + 15000", "3", "12"),
    ("đổi ra giây", "DongHo", "GiayMoiPhut", "60", "RaGiay", "x * GiayMoiPhut", "15", "90")]])

T("r11b.7", "fix", "t11b", "Sửa lỗi gán property chỉ đọc: {{what}}", 2,
  task="`{{C}}` có property chỉ đọc `{{P}}` (`{ get; }`), nhưng code chính lại gán `{{P}}` bằng object initializer nên không biên dịch. **Giữ property chỉ đọc**, thêm constructor nhận giá trị và sửa code tạo đối tượng.",
  starter='var x = new {{C}} { {{P}} = "{{v}}" };\nConsole.WriteLine($"{{label}}: {x.{{P}}}");\n\nclass {{C}}\n{\n    public string {{P}} { get; }\n}',
  expect="{{label}}: {{v}}",
  hints=["Property `{ get; }` chỉ gán được trong constructor."],
  sol='var x = new {{C}}("{{v}}");\nConsole.WriteLine($"{{label}}: {x.{{P}}}");\n\nclass {{C}}\n{\n    public string {{P}} { get; }\n\n    public {{C}}(string {{p}})\n    {\n        {{P}} = {{p}};\n    }\n}',
  derive=lambda r: dict(p=r["P"][0].lower() + r["P"][1:]),
  rows=[dict(what=w, C=C, P=P, v=v, label=l) for w, C, P, v, l in [("mã CCCD", "CongDan", "SoCccd", "079090001234", "CCCD"), ("số hiệu chuyến bay", "ChuyenBay", "SoHieu", "VN123", "Chuyen bay"),
                                                                ("mã sinh viên", "SinhVien", "Mssv", "22110345", "MSSV"), ("số serial", "ThietBi", "Serial", "SN-88421", "Serial"),
                                                                ("mã đơn", "DonHang", "MaDon", "DH2026-001", "Ma don"), ("biển số", "Xe", "BienSo", "59X1-23456", "Bien so"), ("ISBN", "Sach", "Isbn", "978-0062316097", "ISBN")]])

# Boi canh rieng cho r11a.3 va r11a.6
import lib
for t in lib.TEMPLATES:
    if t["id"] == "r11a.3":
        def st(r):
            v = int(r["s"]) + int(r["a"]); msgs = []
            for d in (int(r["b"]), int(r["c"])):
                if d > v: msgs.append(r["fail"])
                else: v -= d
            return dict(m3="".join(m + "\n" for m in msgs), final=v)
        t["derive"] = st
        t["expect"] = "{{m1}}{{label}}: {{final}}"
        # khong cho phep \n trong gia tri -> tach thanh 2 bien dong co the rong
        def st2(r):
            v = int(r["s"]) + int(r["a"]); out = []
            for d in (int(r["b"]), int(r["c"])):
                if d > v: out.append(r["fail"])
                else: v -= d
            return dict(final=v, nfail=len(out))
        t["derive"] = st2
    if t["id"] == "r11a.6":
        t["rows"] = [dict(what=w, C=C, nf=nf, nl=nl, d=d, s1=a, n1=x, s2=b) for w, C, nf, nl, d, a, x, b in [
            ("phòng", "Phong", "soNguoi", "so nguoi", "2", "Phong 101", "4", "Phong 102"), ("đơn hàng", "Don", "soLuong", "so luong", "1", "Ao", "3", "Mu"),
            ("tài khoản", "TaiKhoan", "soDu", "so du", "0", "Lan", "500000", "Minh"), ("nhân vật game", "NhanVat", "mau", "mau", "100", "Hiep si", "250", "Phap su"),
            ("vé", "Ve", "soGhe", "so ghe", "1", "Ve doi", "2", "Ve le"), ("món ăn", "Mon", "doCay", "do cay", "0", "Lau Thai", "3", "Pho"),
            ("bài tập", "BaiTap", "doKho", "do kho", "1", "Vong lap long", "3", "In chu")]]

# r11a.3: so dong "khong du" thay doi -> chon boi canh de luon dung 1 lan that bai (lan rut thu 2)
lib.TEMPLATES[:] = [t for t in lib.TEMPLATES if t["id"] != "r11a.3"]
T("r11a.3", "code", "t11a", "Đối tượng có trạng thái: {{what}}", 2,
  task=("`class {{C}}` có field `private int {{f}}` (khởi tạo qua constructor), phương thức `{{inc}}(int x)` cộng thêm, và `{{dec}}(int x)` trừ đi — "
        "nhưng nếu không đủ thì in `{{fail}}` và không trừ. Phương thức `In()` in `{{label}}: <giá trị>`.\n"
        "Chạy: tạo với `{{s}}`, `{{inc}}({{a}})`, `{{dec}}({{b}})`, `{{dec}}({{c}})`, rồi `In()`."),
  expect="{{fail}}\n{{label}}: {{final}}",
  hints=["`if (x > {{f}}) Console.WriteLine(\"{{fail}}\"); else {{f}} -= x;`"],
  sol=('var o = new {{C}}({{s}});\no.{{inc}}({{a}});\no.{{dec}}({{b}});\no.{{dec}}({{c}});\no.In();\n\nclass {{C}}\n{\n    private int {{f}};\n\n    public {{C}}(int {{f}})\n    {\n        this.{{f}} = {{f}};\n    }\n\n'
       '    public void {{inc}}(int x)\n    {\n        {{f}} += x;\n    }\n\n    public void {{dec}}(int x)\n    {\n        if (x > {{f}})\n            Console.WriteLine("{{fail}}");\n        else\n            {{f}} -= x;\n    }\n\n    public void In()\n    {\n        Console.WriteLine($"{{label}}: {{{f}}}");\n    }\n}'),
  derive=lambda r: dict(final=int(r["s"]) + int(r["a"]) - int(r["b"])),  # lan tru thu 2 luon that bai
  rows=[dict(what=w, C=C, f=f, inc=i, dec=d, fail=fl, label=l, s=s, a=a, b=b, c=c) for w, C, f, i, d, fl, l, s, a, b, c in [
    ("tài khoản ngân hàng", "TaiKhoan", "soDu", "Gui", "Rut", "Khong du so du", "So du", "500", "300", "600", "400"),
    ("bình nước", "BinhNuoc", "luong", "Do", "Uong", "Khong du nuoc", "Con lai (ml)", "200", "300", "450", "100"),
    ("kho hàng", "Kho", "ton", "Nhap", "Xuat", "Khong du hang", "Ton kho", "40", "60", "70", "50"),
    ("ví điểm thưởng", "ViDiem", "diem", "Cong", "Doi", "Khong du diem", "Diem", "1200", "300", "1000", "800"),
    ("pin xe điện", "PinXe", "pin", "Sac", "ChayXe", "Khong du pin", "Pin (%)", "30", "50", "60", "40"),
    ("thẻ xe buýt", "TheXe", "soLuot", "NapLuot", "QuetThe", "Het luot", "So luot", "5", "10", "12", "5"),
    ("ngân sách dự án", "NganSach", "con", "BoSung", "Chi", "Vuot ngan sach", "Con lai", "100", "50", "130", "30")]])

# ============ Tong hop Level 11 ============
T("r11x.1", "code", "t10a+t11a+t11b", "Tổng hợp L11 · Giỏ hàng {{shop}}", 3,
  task=("Giỏ hàng {{shop}}:\n- `class MatHang` có `Ten`, `DonGia`, `SoLuong` (auto-property) và property tính `ThanhTien => DonGia * SoLuong`.\n"
        "- `class GioHang` có `List<MatHang>` riêng, phương thức `Them(MatHang m)`, property `Tong` (cộng ThanhTien) và `static int SoGioDaTao` tăng trong constructor.\n"
        "Thêm 3 món: {{items_t}}. In từng dòng `<Ten> x<SoLuong> = <ThanhTien>` (`:N0`), dòng tổng và số giỏ đã tạo (tạo thêm một giỏ trống để thấy con số 2)."),
  expect="{{l1}}\n{{l2}}\n{{l3}}\nTong: {{tot}}\nSo gio da tao: 2",
  hints=["`foreach (var m in gio.DanhSach)` — cho `GioHang` một property `public List<MatHang> DanhSach { get; } = new();`"],
  sol=('var gio = new GioHang();\n{{adds}}\nforeach (var m in gio.DanhSach)\n{\n    Console.WriteLine($"{m.Ten} x{m.SoLuong} = {m.ThanhTien:N0}");\n}\nConsole.WriteLine($"Tong: {gio.Tong:N0}");\nvar gioTrong = new GioHang();\nConsole.WriteLine($"So gio da tao: {GioHang.SoGioDaTao}");\n\n'
       'class MatHang\n{\n    public string Ten { get; set; }\n    public int DonGia { get; set; }\n    public int SoLuong { get; set; }\n    public int ThanhTien => DonGia * SoLuong;\n}\n\n'
       'class GioHang\n{\n    public static int SoGioDaTao = 0;\n    public List<MatHang> DanhSach { get; } = new List<MatHang>();\n\n    public GioHang() { SoGioDaTao++; }\n\n    public void Them(MatHang m) => DanhSach.Add(m);\n\n'
       '    public int Tong\n    {\n        get\n        {\n            int s = 0;\n            foreach (var m in DanhSach) s += m.ThanhTien;\n            return s;\n        }\n    }\n}'),
  derive=lambda r: (lambda items: dict(items_t=", ".join(f"{n} ({p} x {q})" for n, p, q in items),
                                       adds=" ".join(f'gio.Them(new MatHang {{ Ten = "{n}", DonGia = {p}, SoLuong = {q} }});' for n, p, q in items),
                                       l1=f"{items[0][0]} x{items[0][2]} = {items[0][1] * items[0][2]:,}", l2=f"{items[1][0]} x{items[1][2]} = {items[1][1] * items[1][2]:,}",
                                       l3=f"{items[2][0]} x{items[2][2]} = {items[2][1] * items[2][2]:,}", tot=f"{sum(p * q for _, p, q in items):,}"))(
      [(x.split(":")[0], int(x.split(":")[1]), int(x.split(":")[2])) for x in r["items"].split(";")]),
  rows=[dict(shop=s, items=i) for s, i in [
    ("nhà sách", "Sach C#:150000:1;So tay:35000:3;But:10000:5"), ("tạp hóa", "Gao:80000:2;Trung:35000:1;Sua:32000:4"), ("điện máy", "Quat:450000:2;Den:89000:3;O cam:145000:1"),
    ("quán cà phê", "Bac xiu:29000:3;Tra dao:35000:2;Banh:25000:2"), ("thời trang", "Ao:149000:2;Quan:299000:1;Mu:89000:1"), ("văn phòng", "Giay A4:75000:4;Ghim:12000:2;Kep:25000:3"),
    ("trái cây", "Xoai:45000:2;Nho:120000:1;Cam:32000:3")]])
