"""Level 15 - Kieu du lieu nang cao: t15a (enum, struct), t15b (record, generics), t15c (pattern matching, null an toan)"""
from lib import T

# ============ t15a ============
ENUMS = [
    # what, E, values
    ("trạng thái đơn hàng", "TrangThaiDon", ["ChoXuLy", "DangGiao", "DaGiao", "DaHuy"]),
    ("mức ưu tiên", "MucUuTien", ["Thap", "TrungBinh", "Cao", "KhanCap"]),
    ("ngày trong tuần", "Thu", ["ThuHai", "ThuBa", "ThuTu", "ThuNam"]),
    ("mùa", "Mua", ["Xuan", "Ha", "Thu", "Dong"]),
    ("hạng thành viên", "HangThe", ["Thuong", "Bac", "Vang", "KimCuong"]),
    ("hướng", "Huong", ["Bac", "Dong", "Nam", "Tay"]),
    ("đèn giao thông", "Den", ["Do", "Vang", "Xanh", "Tat"]),
    ("cấp độ game", "CapDo", ["De", "Vua", "Kho", "AcMong"]),
]
def erow(e, pick):
    w, E, V = e
    return dict(what=w, E=E, vals=", ".join(V), v0=V[0], v1=V[1], v2=V[2], v3=V[3], pick=V[pick], ipick=pick)
ER = [erow(e, i % 4) for i, e in enumerate(ENUMS)]
EDECL = "enum {{E}} { {{vals}} }"

T("r15a.1", "code", "t15a", "Liệt kê enum: {{what}}", 1,
  task="Khai báo `enum {{E}} { {{vals}} }`. In giá trị `{{E}}.{{pick}}` và số nguyên bên dưới (`(int)`), rồi dùng `Enum.GetValues<{{E}}>()` in mọi giá trị dạng `<số>: <tên>`.",
  expect="{{pick}} = {{ipick}}\n0: {{v0}}\n1: {{v1}}\n2: {{v2}}\n3: {{v3}}",
  hints=["`foreach (var v in Enum.GetValues<{{E}}>()) Console.WriteLine($\"{(int)v}: {v}\");`"],
  sol='var x = {{E}}.{{pick}};\nConsole.WriteLine($"{x} = {(int)x}");\nforeach (var v in Enum.GetValues<{{E}}>())\n{\n    Console.WriteLine($"{(int)v}: {v}");\n}\n\n' + EDECL,
  rows=ER)

T("r15a.2", "code", "t15a", "Enum trong switch: {{what}}", 1,
  task="Với `enum {{E}} { {{vals}} }`, viết hàm `static string MoTa({{E}} x)` dùng switch expression trả `{{d0}}` / `{{d1}}` / `{{d2}}` / `{{d3}}`. Duyệt `Enum.GetValues` và in `<tên>: <mô tả>`.",
  expect="{{v0}}: {{d0}}\n{{v1}}: {{d1}}\n{{v2}}: {{d2}}\n{{v3}}: {{d3}}",
  hints=["`x switch { {{E}}.{{v0}} => \"{{d0}}\", ..., _ => \"?\" }`"],
  sol=('foreach (var v in Enum.GetValues<{{E}}>())\n{\n    Console.WriteLine($"{v}: {MoTa(v)}");\n}\n\nstatic string MoTa({{E}} x) => x switch\n{\n    {{E}}.{{v0}} => "{{d0}}",\n    {{E}}.{{v1}} => "{{d1}}",\n    {{E}}.{{v2}} => "{{d2}}",\n    {{E}}.{{v3}} => "{{d3}}",\n    _ => "?"\n};\n\n' + EDECL),
  rows=[dict(r, d0=a, d1=b, d2=c, d3=d) for r, (a, b, c, d) in zip(ER, [
    ("Dang cho xac nhan", "Shipper dang giao", "Khach da nhan", "Don da huy"), ("Lam khi ranh", "Lam trong tuan", "Lam trong ngay", "Lam ngay lap tuc"),
    ("Hop dau tuan", "Hoc C#", "Gym", "Bao cao"), ("Hoa no", "Nang nong", "La vang", "Lanh gia"), ("Giam 0%", "Giam 5%", "Giam 10%", "Giam 20%"),
    ("Len", "Phai", "Xuong", "Trai"), ("Dung lai", "Cham lai", "Duoc di", "Tu quan sat")])])

T("r15a.3", "code", "t15a", "Đổi số sang enum: {{what}}", 2,
  task="Với `enum {{E}} { {{vals}} }`, hỏi một số. Nếu `Enum.IsDefined(typeof({{E}}), n)` thì ép `({{E}})n` và in tên, ngược lại in `Khong hop le`.",
  expect="Nhap so: [[{{n}}]]\n{{res}}",
  hints=["`Enum.IsDefined(typeof({{E}}), n)` trả `true` nếu số đó có tên trong enum."],
  sol='Console.Write("Nhap so: ");\nint n = int.Parse(Console.ReadLine());\nif (Enum.IsDefined(typeof({{E}}), n))\n    Console.WriteLine(({{E}})n);\nelse\n    Console.WriteLine("Khong hop le");\n\n' + EDECL,
  derive=lambda r: dict(res=r["vals"].split(", ")[int(r["n"])] if 0 <= int(r["n"]) < 4 else "Khong hop le"),
  rows=[dict(r, n=n) for r, n in zip(ER, ["1", "3", "7", "2", "0", "-1", "2"])])

T("r15a.4", "code", "t15a", "struct sao chép, class dùng chung: {{what}}", 2,
  task=("Khai báo `struct {{S}} {{{{ public int {{f}}; }}}}` và `class {{C}} {{{{ public int {{f}}; }}}}`. Với mỗi loại: tạo `a` có `{{f}} = {{x}}`, gán `b = a`, sửa `b.{{f}} = {{y}}`, rồi in `a.{{f}}`.\n"
        "Đoán trước hai con số."),
  expect="struct: a.{{f}} = {{x}}\nclass: a.{{f}} = {{y}}",
  hints=["struct là kiểu giá trị (gán là sao chép); class là kiểu tham chiếu (hai biến cùng trỏ một đối tượng)."],
  sol=('var s1 = new {{S}} { {{f}} = {{x}} };\nvar s2 = s1;\ns2.{{f}} = {{y}};\nConsole.WriteLine($"struct: a.{{f}} = {s1.{{f}}}");\nvar c1 = new {{C}} { {{f}} = {{x}} };\nvar c2 = c1;\nc2.{{f}} = {{y}};\nConsole.WriteLine($"class: a.{{f}} = {c1.{{f}}}");\n\n'
       'struct {{S}}\n{\n    public int {{f}};\n}\n\nclass {{C}}\n{\n    public int {{f}};\n}'),
  rows=[dict(what=w, S=s, C=c, f=f, x=x, y=y) for w, s, c, f, x, y in [
    ("tọa độ", "DiemS", "DiemC", "X", "1", "9"), ("màu", "MauS", "MauC", "Do", "255", "0"), ("điểm số", "DiemThiS", "DiemThiC", "Diem", "7", "10"), ("kích thước", "KichThuocS", "KichThuocC", "Rong", "1920", "1280"),
    ("nhiệt độ", "NhietS", "NhietC", "Do", "25", "40"), ("tiền", "TienS", "TienC", "SoTien", "500", "0"), ("số lượng", "SoLuongS", "SoLuongC", "Con", "12", "3")]])
for t in __import__("lib").TEMPLATES:
    if t["id"] == "r15a.4": t["task"] = t["task"].replace("{{{{", "{ ").replace("}}}}", " }").replace("{  ", "{ ").replace("  }", " }")

T("r15a.5", "code", "t15a", "Mảng struct: {{what}}", 2,
  task="Khai báo `struct {{S}}` có 2 field `int {{a}}, {{b}}` và phương thức `public int {{m}}() => {{expr}};`. Tạo mảng 3 phần tử `{ {{data_t}} }`, in `{{m}}()` của từng cái và tổng.",
  expect="{{l1}}\n{{l2}}\n{{l3}}\nTong: {{tot}}",
  hints=["Khởi tạo: `new {{S}} { {{a}} = 3, {{b}} = 4 }`."],
  sol='{{S}}[] ds = { {{newsC}} };\nint tong = 0;\nforeach (var x in ds)\n{\n    Console.WriteLine($"{{label}}: {x.{{m}}()}");\n    tong += x.{{m}}();\n}\nConsole.WriteLine($"Tong: {tong}");\n\nstruct {{S}}\n{\n    public int {{a}};\n    public int {{b}};\n    public int {{m}}() => {{expr}};\n}',
  derive=lambda r: (lambda P: (lambda vals: dict(newsC=", ".join(f'new {r["S"]} {{ {r["a"]} = {p}, {r["b"]} = {q} }}' for p, q in P), data_t=", ".join(f"({p}, {q})" for p, q in P),
        **{f"l{i + 1}": f'{r["label"]}: {v}' for i, v in enumerate(vals)}, tot=sum(vals)))([eval(r["expr"].replace(r["a"], str(p)).replace(r["b"], str(q))) for p, q in P]))(
      [tuple(int(v) for v in x.split("x")) for x in r["data"].split()]),
  rows=[dict(what=w, S=s, a=a, b=b, m=m, expr=e, label=l, data=d) for w, s, a, b, m, e, l, d in [
    ("hình chữ nhật", "HCN", "Dai", "Rong", "DienTich", "Dai * Rong", "Dien tich", "3x4 5x2 6x6"), ("dòng hóa đơn", "Dong", "SoLuong", "DonGia", "ThanhTien", "SoLuong * DonGia", "Thanh tien", "2x45 3x20 1x150"),
    ("thời gian", "ThoiGian", "Gio", "Phut", "TongPhut", "Gio * 60 + Phut", "Phut", "1x30 2x15 0x45"), ("trận đấu", "Tran", "Thang", "Hoa", "Diem", "Thang * 3 + Hoa", "Diem", "5x2 3x4 7x0"),
    ("vector", "Vec", "X", "Y", "BinhPhuongDoDai", "X * X + Y * Y", "Do dai^2", "3x4 1x1 6x8"), ("kho", "O", "Nhap", "Xuat", "Ton", "Nhap - Xuat", "Ton", "50x20 30x30 80x15"),
    ("lương", "Luong", "SoGio", "GiaGio", "Tong", "SoGio * GiaGio", "Luong", "40x50 35x60 20x45")]])

T("r15a.6", "code", "t15a", "Đếm theo enum: {{what}}", 2,
  task="`enum {{E}} { {{vals}} }`. Danh sách `List<{{E}}>` gồm `{{seq}}`. Duyệt `Enum.GetValues` và với mỗi giá trị đếm số lần xuất hiện (LINQ `Count(x => x == v)`), in `<tên>: <số>`.",
  expect="{{v0}}: {{c0}}\n{{v1}}: {{c1}}\n{{v2}}: {{c2}}\n{{v3}}: {{c3}}",
  hints=["`ds.Count(x => x == v)`"],
  sol='var ds = new List<{{E}}> { {{seqC}} };\nforeach (var v in Enum.GetValues<{{E}}>())\n{\n    Console.WriteLine($"{v}: {ds.Count(x => x == v)}");\n}\n\n' + EDECL,
  derive=lambda r: (lambda S: dict(seqC=", ".join(f'{r["E"]}.{x}' for x in S), **{f"c{i}": S.count(v) for i, v in enumerate(r["vals"].split(", "))}))(r["seq"].split(", ")),
  rows=[dict(r, seq=s) for r, s in zip(ER, [
    "DaGiao, DangGiao, DaGiao, ChoXuLy, DaGiao, DaHuy", "Cao, Thap, Cao, KhanCap, TrungBinh, Cao", "ThuHai, ThuBa, ThuHai, ThuNam, ThuHai", "Ha, Ha, Dong, Xuan, Ha, Thu",
    "Vang, Thuong, Thuong, Bac, KimCuong, Thuong", "Bac, Nam, Bac, Tay, Dong, Bac, Nam", "Do, Xanh, Vang, Do, Xanh, Xanh, Tat"])])

T("r15a.7", "fix", "t15a", "Sửa lỗi gõ sai tên enum: {{what}}", 1,
  task="Chương trình dùng `enum {{E}}` nhưng gõ sai tên giá trị nên không biên dịch (đây là ưu điểm của enum so với chuỗi: sai là biết ngay). Sửa tên cho đúng.",
  starter='var x = {{E}}.{{typo}};\nConsole.WriteLine($"Hien tai: {x}");\n\n' + EDECL,
  expect="Hien tai: {{pick}}",
  hints=["Đối chiếu với danh sách trong khai báo `enum`."],
  sol='var x = {{E}}.{{pick}};\nConsole.WriteLine($"Hien tai: {x}");\n\n' + EDECL,
  derive=lambda r: dict(typo=r["pick"][:-2] + r["pick"][-1] + r["pick"][-2] if len(r["pick"]) > 2 else r["pick"] + "x"),
  rows=ER[:7])

# ============ t15b ============
RECS = [
    ("sản phẩm", "SanPham", "string Ten, int Gia", "Ten", "Gia", "But", "5000", "6000"),
    ("điểm tọa độ", "Diem", "int X, int Y", "X", "Y", "3", "4", "10"),
    ("học viên", "HocVien", "string Ten, int Diem", "Ten", "Diem", "Mai", "85", "90"),
    ("vé", "Ve", "string Phim, int Ghe", "Phim", "Ghe", "Dune", "12", "14"),
    ("phòng", "Phong", "string Ma, int Tang", "Ma", "Tang", "P101", "1", "3"),
    ("sách", "Sach", "string Ten, int Nam", "Ten", "Nam", "Sapiens", "2011", "2015"),
    ("thời tiết", "ThoiTiet", "string ThanhPho, int NhietDo", "ThanhPho", "NhietDo", "Hue", "27", "31"),
    ("tài khoản", "TaiKhoan", "string Ten, int SoDu", "Ten", "SoDu", "Lan", "500", "800"),
]
def rrow(x):
    w, R, params, p1, p2, a, b, b2 = x
    t1 = params.split(", ")[0].split()[0]
    la = f'"{a}"' if t1 == "string" else a
    return dict(what=w, R=R, params=params, p1=p1, p2=p2, a=a, b=b, b2=b2, la=la)
RR = [rrow(x) for x in RECS]

T("r15b.1", "code", "t15b", "Record so sánh bằng giá trị: {{what}}", 1,
  task="Khai báo `record {{R}}({{params}});`. Tạo `x` và `y` cùng dữ liệu `({{a}}, {{b}})`, và `z` với `{{p2}} = {{b2}}`. In `x == y`, `x == z` và `x` (ToString tự động).",
  expect="x == y: True\nx == z: False\n{{R}} { {{p1}} = {{a}}, {{p2}} = {{b}} }",
  hints=["Record so sánh **dữ liệu**, không so sánh \"có phải cùng một đối tượng\"."],
  sol='var x = new {{R}}({{la}}, {{b}});\nvar y = new {{R}}({{la}}, {{b}});\nvar z = new {{R}}({{la}}, {{b2}});\nConsole.WriteLine($"x == y: {x == y}");\nConsole.WriteLine($"x == z: {x == z}");\nConsole.WriteLine(x);\n\nrecord {{R}}({{params}});',
  rows=RR)

T("r15b.2", "code", "t15b", "Sao chép có sửa bằng with: {{what}}", 1,
  task="`record {{R}}({{params}});` Tạo `goc = ({{a}}, {{b}})`, rồi `moi = goc with { {{p2}} = {{b2}} }`. In cả hai và `goc == moi`.",
  expect="{{R}} { {{p1}} = {{a}}, {{p2}} = {{b}} }\n{{R}} { {{p1}} = {{a}}, {{p2}} = {{b2}} }\nBang nhau: False",
  hints=["`with` tạo bản sao mới, bản gốc giữ nguyên."],
  sol='var goc = new {{R}}({{la}}, {{b}});\nvar moi = goc with { {{p2}} = {{b2}} };\nConsole.WriteLine(goc);\nConsole.WriteLine(moi);\nConsole.WriteLine($"Bang nhau: {goc == moi}");\n\nrecord {{R}}({{params}});',
  rows=RR[:7])

T("r15b.3", "code", "t15b", "Hàm generic: {{what}}", 2,
  task="Viết `static T {{fn}}<T>(T[] ds) => {{body}};` ({{desc}}). Gọi cho mảng `int[] { {{ints}} }` và `string[] { {{strsC}} }`.",
  expect="{{r1}}\n{{r2}}",
  hints=["`<T>` cho phép cùng một hàm dùng với mọi kiểu phần tử."],
  sol='Console.WriteLine({{fn}}(new int[] { {{ints}} }));\nConsole.WriteLine({{fn}}(new string[] { {{strsC}} }));\n\nstatic T {{fn}}<T>(T[] ds) => {{body}};',
  derive=lambda r: (lambda I, S: dict(strsC=", ".join(f'"{x}"' for x in S), r1=eval(r["py"], {}, dict(ds=I)), r2=eval(r["py"], {}, dict(ds=S))))([int(x) for x in r["ints"].split(", ")], r["strs"].split(", ")),
  rows=[dict(what=w, fn=f, body=b, py=p, desc=d, ints=i, strs=s) for w, f, b, p, d, i, s in [
    ("phần tử đầu", "Dau", "ds[0]", "ds[0]", "lấy phần tử đầu", "5, 8, 2", "An, Binh, Chi"), ("phần tử cuối", "Cuoi", "ds[ds.Length - 1]", "ds[-1]", "lấy phần tử cuối", "5, 8, 2", "Pho, Bun, Com"),
    ("phần tử giữa", "Giua", "ds[ds.Length / 2]", "ds[len(ds) // 2]", "lấy phần tử giữa", "1, 2, 3, 4, 5", "T2, T3, T4"), ("phần tử thứ hai", "ThuHai", "ds[1]", "ds[1]", "lấy phần tử thứ hai", "10, 20, 30", "Hue, Hoi An, Da Lat"),
    ("phần tử đầu (khác mẫu)", "LayDau", "ds[0]", "ds[0]", "lấy phần tử đầu", "2026, 1990", "csharp, java"), ("phần tử áp chót", "ApChot", "ds[ds.Length - 2]", "ds[-2]", "lấy phần tử áp chót", "7, 9, 4, 10", "Xuan, Ha, Thu, Dong"),
    ("phần tử cuối (mã)", "MaCuoi", "ds[^1]", "ds[-1]", "lấy phần tử cuối bằng `^1`", "101, 205, 310", "DH01, DH02")]])

T("r15b.4", "code", "t15b", "Generic có ràng buộc: {{what}}", 3,
  task="Viết `static T {{fn}}<T>(T[] ds) where T : IComparable<T>` tìm phần tử {{desc}} (dùng `CompareTo`). Gọi cho `int[] { {{ints}} }` và `string[] { {{strsC}} }` (chuỗi so theo thứ tự chữ cái).",
  expect="{{r1}}\n{{r2}}",
  hints=["`if (x.CompareTo(kq) {{op}} 0) kq = x;`"],
  sol='Console.WriteLine({{fn}}(new int[] { {{ints}} }));\nConsole.WriteLine({{fn}}(new string[] { {{strsC}} }));\n\nstatic T {{fn}}<T>(T[] ds) where T : IComparable<T>\n{\n    T kq = ds[0];\n    foreach (T x in ds)\n    {\n        if (x.CompareTo(kq) {{op}} 0) kq = x;\n    }\n    return kq;\n}',
  derive=lambda r: (lambda I, S: dict(strsC=", ".join(f'"{x}"' for x in S), r1=(max if r["op"] == ">" else min)(I), r2=(max if r["op"] == ">" else min)(S)))([int(x) for x in r["ints"].split(", ")], r["strs"].split(", ")),
  rows=[dict(what=w, fn=f, op=o, desc=d, ints=i, strs=s) for w, f, o, d, i, s in [
    ("lớn nhất", "LonNhat", ">", "lớn nhất", "5, 18, 2, 11", "an, binh, chi"), ("nhỏ nhất", "NhoNhat", "<", "nhỏ nhất", "5, 18, 2, 11", "pho, bun, com"),
    ("điểm cao nhất", "CaoNhat", ">", "lớn nhất", "78, 92, 85", "mai, lan, vy"), ("giá thấp nhất", "ReNhat", "<", "nhỏ nhất", "350, 120, 480", "tao, cam, xoai"),
    ("năm gần nhất", "MoiNhat", ">", "lớn nhất", "2011, 2026, 1999", "hue, da lat, ha noi"), ("tuổi nhỏ nhất", "TreNhat", "<", "nhỏ nhất", "34, 28, 41", "khoa, tuan, son"),
    ("mã lớn nhất", "MaLonNhat", ">", "lớn nhất", "101, 310, 205", "dh01, dh03, dh02")]])

T("r15b.5", "code", "t15b", "Class generic: {{what}}", 2,
  task="Viết `class {{G}}<T>` có property `T GiaTri {{{{ get; }}}}` (gán qua constructor) và `public string MoTa() => $\"{{tag}}: {GiaTri}\";`. Tạo `{{G}}<int>({{i}})` và `{{G}}<string>(\"{{s}}\")`, in `MoTa()` của cả hai.",
  expect="{{tag}}: {{i}}\n{{tag}}: {{s}}",
  hints=["`public {{G}}(T giaTri) { GiaTri = giaTri; }`"],
  sol='Console.WriteLine(new {{G}}<int>({{i}}).MoTa());\nConsole.WriteLine(new {{G}}<string>("{{s}}").MoTa());\n\nclass {{G}}<T>\n{\n    public T GiaTri { get; }\n    public {{G}}(T giaTri) { GiaTri = giaTri; }\n    public string MoTa() => $"{{tag}}: {GiaTri}";\n}',
  rows=[dict(what=w, G=g, tag=t, i=i, s=s) for w, g, t, i, s in [
    ("hộp quà", "HopQua", "Trong hop", "100", "Gau bong"), ("ô nhớ", "ONho", "Gia tri", "42", "xin chao"), ("phần thưởng", "PhanThuong", "Phan thuong", "500", "Huy chuong vang"),
    ("ngăn tủ", "NganTu", "Ngan chua", "7", "Tai lieu"), ("kết quả", "KetQua", "Ket qua", "200", "OK"), ("thẻ", "The", "Noi dung the", "2026", "VIP"), ("tin nhắn", "TinNhan", "Tin", "3", "Hen 7h")]])
for t in __import__("lib").TEMPLATES:
    if t["id"] == "r15b.5": t["task"] = t["task"].replace("{{{{ get; }}}}", "{ get; }")

T("r15b.6", "code", "t15b", "Danh sách record + LINQ: {{what}}", 2,
  task="`record {{R}}({{params}});` Tạo `List<{{R}}>` gồm `{{data_t}}`. Dùng LINQ lọc `{{p2}} >= {{t}}`, sắp `{{p2}}` giảm dần và in từng record (ToString tự động).",
  expect="{{lines}}",
  hints=["`foreach (var x in ds.Where(x => x.{{p2}} >= {{t}}).OrderByDescending(x => x.{{p2}})) Console.WriteLine(x);`"],
  sol='var ds = new List<{{R}}> { {{newsC}} };\nforeach (var x in ds.Where(x => x.{{p2}} >= {{t}}).OrderByDescending(x => x.{{p2}}))\n{\n    Console.WriteLine(x);\n}\n\nrecord {{R}}({{params}});',
  derive=None, rows=[])

T("r15b.7", "fix", "t15b", "Sửa lỗi gán property record: {{what}}", 1,
  task="Property của record tạo bằng cú pháp ngắn là **chỉ đọc** (init-only), nên dòng gán trực tiếp không biên dịch. Sửa bằng `with` để tạo bản mới.",
  starter='var x = new {{R}}({{la}}, {{b}});\nx.{{p2}} = {{b2}};\nConsole.WriteLine(x);\n\nrecord {{R}}({{params}});',
  expect="{{R}} { {{p1}} = {{a}}, {{p2}} = {{b2}} }",
  hints=["`x = x with { {{p2}} = {{b2}} };` — cần khai báo `x` là biến có thể gán lại (`var` là được)."],
  sol='var x = new {{R}}({{la}}, {{b}});\nx = x with { {{p2}} = {{b2}} };\nConsole.WriteLine(x);\n\nrecord {{R}}({{params}});',
  rows=RR[1:8])

# ============ t15c ============
T("r15c.1", "code", "t15c", "Null an toàn với ?. và ??: {{what}}", 1,
  task="Biến `string? {{v}} = {{lit}};`. In độ dài bằng `{{v}}?.Length ?? 0`, và tên hiển thị bằng `{{v}} ?? \"{{dflt}}\"`.",
  expect="Do dai: {{len}}\nHien thi: {{show}}",
  hints=["`?.` trả `null` nếu biến là null; `??` thay giá trị null bằng giá trị mặc định."],
  sol='string? {{v}} = {{lit}};\nConsole.WriteLine($"Do dai: {{{v}}?.Length ?? 0}");\nConsole.WriteLine($"Hien thi: {{{v}} ?? "{{dflt}}"}");',
  derive=lambda r: dict(lit="null" if r["val"] == "null" else f'"{r["val"]}"', len=0 if r["val"] == "null" else len(r["val"]), show=r["dflt"] if r["val"] == "null" else r["val"]),
  rows=[dict(what=w, v=v, val=x, dflt=d) for w, v, x, d in [
    ("biệt danh", "bietDanh", "null", "Khach"), ("ghi chú đơn", "ghiChu", "Giao gio hanh chinh", "(khong co)"), ("email phụ", "emailPhu", "null", "chua cap nhat"),
    ("mã giới thiệu", "maGioiThieu", "SALE2026", "KHONG"), ("tên công ty", "congTy", "null", "Tu do"), ("số phòng", "soPhong", "P1208", "Chua xep"), ("địa chỉ 2", "diaChi2", "null", "-"),
    ("họ tên", "hoTen", "Andrew", "An danh")]])

T("r15c.2", "code", "t15c", "Kiểm tra kiểu bằng is: {{what}}", 2,
  task="Mảng `object[] ds = { {{items}} };` ({{what}}). Duyệt và dùng `is` để in: số nguyên → `So nguyen: <n>`; chuỗi → `Chuoi: <s> (<độ dài>)`; `bool` → `Dung sai: <b>`; còn lại → `Kieu khac: <tên kiểu>` (`GetType().Name`).",
  expect="{{lines}}",
  hints=["`if (x is int n) ... else if (x is string s) ... else if (x is bool b) ... else ...`"],
  sol='object[] ds = { {{items}} };\nforeach (object x in ds)\n{\n    if (x is int n) Console.WriteLine($"So nguyen: {n}");\n    else if (x is string s) Console.WriteLine($"Chuoi: {s} ({s.Length})");\n    else if (x is bool b) Console.WriteLine($"Dung sai: {b}");\n    else Console.WriteLine($"Kieu khac: {x.GetType().Name}");\n}',
  derive=None, rows=[])

T("r15c.3", "code", "t15c", "Switch theo khoảng: {{what}}", 1,
  task="Hỏi {{what}}. Dùng switch expression với relational pattern (`>=`, `<`, `and`) để xếp: `>= {{c1}}` → `{{l1}}`; `>= {{c2}} and < {{c1}}` → `{{l2}}`; `>= 0 and < {{c2}}` → `{{l3}}`; còn lại → `Khong hop le`.",
  expect="{{p}}: [[{{v}}]]\n{{res}}",
  hints=["`string kq = x switch { >= {{c1}} => \"{{l1}}\", >= {{c2}} and < {{c1}} => ..., _ => \"Khong hop le\" };`"],
  sol='Console.Write("{{p}}: ");\nint x = int.Parse(Console.ReadLine());\nstring kq = x switch\n{\n    >= {{c1}} => "{{l1}}",\n    >= {{c2}} and < {{c1}} => "{{l2}}",\n    >= 0 and < {{c2}} => "{{l3}}",\n    _ => "Khong hop le"\n};\nConsole.WriteLine(kq);',
  derive=lambda r: (lambda x: dict(res=r["l1"] if x >= int(r["c1"]) else r["l2"] if x >= int(r["c2"]) else r["l3"] if x >= 0 else "Khong hop le"))(int(r["v"])),
  rows=[dict(what=w, p=p, c1=c1, l1=l1, c2=c2, l2=l2, l3=l3, v=v) for w, p, c1, l1, c2, l2, l3, v in [
    ("điểm", "Diem", "80", "Gioi", "50", "Dat", "Chua dat", "85"), ("tốc độ mạng", "Mbps", "100", "Rat nhanh", "20", "On", "Cham", "45"), ("pin", "Pin", "60", "Tot", "20", "Trung binh", "Yeu", "-5"),
    ("số bước", "So buoc", "10000", "Xuat sac", "5000", "Kha", "It", "3200"), ("AQI", "AQI", "150", "Xau", "50", "Trung binh", "Tot", "150"), ("nhiệt độ", "Nhiet do", "35", "Nong", "20", "De chiu", "Lanh", "19"),
    ("số dư (nghìn)", "So du", "1000", "Du dung", "100", "Can tiet kiem", "Sap het", "100")]])

T("r15c.4", "code", "t15c", "Property pattern: {{what}}", 2,
  task="`record {{R}}(string {{p1}}, int {{p2}});` Hàm `static string {{fn}}({{R}} x)` dùng switch với property pattern: `{ {{p2}}: >= {{t}} }` → `{{l1}}`; `{ {{p1}}: \"{{s}}\" }` → `{{l2}}`; `_` → `{{l3}}`. In kết quả cho 3 đối tượng.",
  expect="{{r1}}\n{{r2}}\n{{r3}}",
  hints=["Các nhánh xét từ trên xuống — đối tượng thỏa cả hai điều kiện sẽ rơi vào nhánh đầu."],
  sol='{{R}}[] ds = { {{newsC}} };\nforeach (var x in ds) Console.WriteLine($"{x.{{p1}}}/{x.{{p2}}}: {{{fn}}(x)}");\n\nstatic string {{fn}}({{R}} x) => x switch\n{\n    { {{p2}}: >= {{t}} } => "{{l1}}",\n    { {{p1}}: "{{s}}" } => "{{l2}}",\n    _ => "{{l3}}"\n};\n\nrecord {{R}}(string {{p1}}, int {{p2}});',
  derive=lambda r: (lambda items: dict(newsC=", ".join(f'new {r["R"]}("{a}", {b})' for a, b in items),
        **{f"r{i + 1}": f'{a}/{b}: {r["l1"] if b >= int(r["t"]) else r["l2"] if a == r["s"] else r["l3"]}' for i, (a, b) in enumerate(items)}))(
      [(x.split(":")[0], int(x.split(":")[1])) for x in r["items"].split(";")]),
  rows=[dict(what=w, R=R, p1=p1, p2=p2, fn=f, t=t, s=s, l1=l1, l2=l2, l3=l3, items=it) for w, R, p1, p2, f, t, s, l1, l2, l3, it in [
    ("phí giao hàng", "DonHang", "ThanhPho", "TongTien", "PhiShip", "500", "TPHCM", "Mien phi", "15k", "30k", "HaNoi:600;TPHCM:200;DaNang:100"),
    ("ưu đãi thành viên", "KhachHang", "Hang", "Diem", "UuDai", "5000", "Vang", "Giam 20%", "Giam 10%", "Khong giam", "Bac:6000;Vang:3000;Thuong:100"),
    ("xếp lớp", "HocVien", "Lop", "Diem", "XepLop", "90", "CS01", "Lop tai nang", "Lop chinh", "Lop thuong", "CS02:95;CS01:70;CS03:60"),
    ("cảnh báo kho", "MatHang", "Loai", "Ton", "CanhBao", "100", "TuoiSong", "Du hang", "Nhap gap", "Theo doi", "Kho:150;TuoiSong:20;DoHop:30"),
    ("phân luồng xe", "Xe", "Loai", "TaiTrong", "Lan", "10", "Buyt", "Lan xe tai", "Lan buyt", "Lan hon hop", "Tai:15;Buyt:8;Con:2"),
    ("ưu tiên ticket", "Ticket", "KhachHang", "MucDo", "UuTien", "8", "VIP", "Xu ly ngay", "Trong 1 gio", "Trong ngay", "Thuong:9;VIP:3;Thuong:2"),
    ("thưởng nhân viên", "NhanVien", "PhongBan", "KPI", "Thuong", "95", "Sales", "Thuong lon", "Thuong doanh so", "Thuong co ban", "IT:97;Sales:80;HR:70")]])

T("r15c.5", "code", "t15c", "Số có thể rỗng int?: {{what}}", 2,
  task="Mảng `int?[] ds = { {{arr}} };` ({{what}}, `null` là chưa có dữ liệu). Đếm số ô có dữ liệu (`HasValue`), tính tổng các ô có dữ liệu, và in từng ô với `?? -1` cho ô trống.",
  expect="{{show}}\nCo du lieu: {{n}}\nTong: {{s}}",
  hints=["`foreach (int? x in ds) { Console.Write($\"{x ?? -1} \"); if (x.HasValue) { dem++; tong += x.Value; } }`"],
  sol='int?[] ds = { {{arr}} };\nint dem = 0, tong = 0;\nforeach (int? x in ds)\n{\n    Console.Write($"{x ?? -1} ");\n    if (x.HasValue)\n    {\n        dem++;\n        tong += x.Value;\n    }\n}\nConsole.WriteLine();\nConsole.WriteLine($"Co du lieu: {dem}");\nConsole.WriteLine($"Tong: {tong}");',
  derive=lambda r: (lambda A: dict(show=" ".join("-1" if x == "null" else x for x in A), n=sum(1 for x in A if x != "null"), s=sum(int(x) for x in A if x != "null")))(r["arr"].split(", ")),
  rows=[dict(what=w, arr=a) for w, a in [("điểm các bài (bài chưa chấm là null)", "8, null, 7, 9, null"), ("số bước 5 ngày", "8200, 10500, null, 12000, 9100"), ("nhiệt độ đo được", "null, 31, 33, null, 29"),
                                         ("doanh thu chi nhánh", "320, null, null, 505"), ("số khách các bàn", "4, 2, null, 6"), ("cân nặng hàng tuần", "72, 71, null, 70, 69"), ("lượt xem video", "null, 3200, 980, null")]])

T("r15c.6", "fix", "t15c", "Sửa lỗi NullReferenceException: {{what}}", 1,
  task="Chương trình {{what}} bị crash `NullReferenceException` vì biến có thể là `null`. Sửa dòng in bằng `?.` và `??` để in `{{show}}` khi chưa có dữ liệu.",
  starter='string? {{v}} = null;\nConsole.WriteLine($"{{label}}: {{{v}}.ToUpper()}");',
  expect="{{label}}: {{show}}",
  hints=["`{{v}}?.ToUpper() ?? \"{{show}}\"`"],
  sol='string? {{v}} = null;\nConsole.WriteLine($"{{label}}: {{{v}}?.ToUpper() ?? "{{show}}"}");',
  rows=[dict(what=w, v=v, label=l, show=s) for w, v, l, s in [
    ("hiển thị tên người dùng", "ten", "Xin chao", "KHACH"), ("in mã giảm giá", "maGiam", "Ma", "KHONG CO"), ("in ghi chú", "ghiChu", "Ghi chu", "(TRONG)"), ("in tên thành phố", "thanhPho", "Thanh pho", "CHUA RO"),
    ("in tên công ty", "congTy", "Cong ty", "TU DO"), ("in biệt danh", "bietDanh", "Biet danh", "CHUA DAT"), ("in tên sản phẩm", "sanPham", "San pham", "CHUA CHON")]])

T("r15c.7", "code", "t15c", "Pattern and/or: {{what}}", 2,
  task="Mảng {{what}} `{ {{arr}} }`. Với mỗi số, dùng `is` kết hợp `and`/`or` để in `{{l1}}` nếu `x is {{pat}}`, ngược lại `{{l2}}`.",
  expect="{{lines}}",
  hints=["Ví dụ: `x is >= 1 and <= 5`, `x is 0 or 6`."],
  sol='int[] ds = { {{arr}} };\nforeach (int x in ds)\n{\n    Console.WriteLine(x is {{pat}} ? $"{x}: {{l1}}" : $"{x}: {{l2}}");\n}',
  derive=None, rows=[])

# boi canh co so dong thay doi
import lib
def pat_eval(p, x):
    import re
    e = p.replace(" and ", " AND ").replace(" or ", " OR ")
    parts_or = e.split(" OR ")
    def atom(a):
        a = a.strip()
        m = re.match(r"(>=|<=|>|<)\s*(-?\d+)", a)
        if m: return eval(f"{x} {m.group(1)} {m.group(2)}")
        return x == int(a)
    return any(all(atom(a) for a in po.split(" AND ")) for po in parts_or)

for t in lib.TEMPLATES:
    if t["id"] == "r15b.6":
        t["expect"] = "{{l1}}\n{{l2}}"
        def b6(r):
            items = [(x.split(":")[0], int(x.split(":")[1])) for x in r["items"].split(";")]
            q = r["la_is_str"] == "1"
            keep = sorted([it for it in items if it[1] >= int(r["t"])], key=lambda it: -it[1])
            return dict(newsC=", ".join(f'new {r["R"]}({chr(34) + a + chr(34) if q else a}, {b})' for a, b in items), data_t=", ".join(f"({a}, {b})" for a, b in items),
                        **{f"l{i + 1}": f'{r["R"]} {{ {r["p1"]} = {a}, {r["p2"]} = {b} }}' for i, (a, b) in enumerate(keep)})
        t["derive"] = b6
        t["rows"] = [dict(r, la_is_str="1" if r["la"].startswith('"') else "0", t=t_, items=it) for r, t_, it in zip(RR, ["6000", "4", "80", "10", "2", "2016", "27"], [
            "But:5000;Vo:12000;Thuoc:8000;Tay:3000", "1:5;2:3;3:8;4:1", "Mai:85;Tuan:72;Lan:91;Hung:64", "Dune:12;Mat Biec:5;Lat Mat:20;Bo Gia:8",
            "P101:1;P205:2;P310:3;P001:0", "Sapiens:2011;Dune:1965;Atomic:2018;Deep Work:2016", "Hue:27;Sa Pa:18;Can Tho:32;Da Lat:19"])]
        t["rows"] = [r for r in t["rows"] if len([1 for x in r["items"].split(";") if int(x.split(":")[1]) >= int(r["t"])]) == 2]
    if t["id"] == "r15c.2":
        t["expect"] = "{{l1}}\n{{l2}}\n{{l3}}\n{{l4}}"
        def c2(r):
            out = []
            for tok in r["items"].split(", "):
                if tok.startswith('"'): s = tok.strip('"'); out.append(f"Chuoi: {s} ({len(s)})")
                elif tok in ("true", "false"): out.append(f"Dung sai: {tok.capitalize()}")
                elif tok.endswith("m"): out.append("Kieu khac: Decimal")
                elif "." in tok: out.append("Kieu khac: Double")
                elif tok.startswith("'"): out.append("Kieu khac: Char")
                else: out.append(f"So nguyen: {tok}")
            return {f"l{i + 1}": s for i, s in enumerate(out)}
        t["derive"] = c2
        t["rows"] = [dict(what=w, items=i) for w, i in [
            ("dữ liệu form", '42, "Andrew", true, 3.5'), ("ô bảng tính", '"Tong", 1200, false, 99.9m'), ("tin nhắn hệ thống", 'true, "OK", 7, \'A\''),
            ("dòng log", '"ERROR", 500, 1.25, false'), ("cấu hình", '"dark", 14, true, 0.8'), ("phiếu khảo sát", '5, "Hai long", false, 4.5'), ("dữ liệu cảm biến", '27, 65.5, "C", true')]]
    if t["id"] == "r15c.7":
        t["expect"] = "{{o1}}\n{{o2}}\n{{o3}}\n{{o4}}"
        t["derive"] = lambda r: {f"o{i + 1}": f'{x}: {r["l1"] if pat_eval(r["pat"], int(x)) else r["l2"]}' for i, x in enumerate(r["arr"].split(", "))}
        t["rows"] = [dict(what=w, arr=a, pat=p, l1=l1, l2=l2) for w, a, p, l1, l2 in [
            ("ngày trong tuần (0 = CN, 6 = T7)", "0, 3, 6, 5", "0 or 6", "Cuoi tuan", "Ngay thuong"), ("điểm đánh giá", "3, 5, 1, 4", ">= 4 and <= 5", "Hai long", "Chua hai long"),
            ("giờ", "7, 12, 18, 23", ">= 8 and < 17", "Gio hanh chinh", "Ngoai gio"), ("tháng", "1, 6, 12, 2", "12 or 1 or 2", "Mua dong", "Mua khac"),
            ("tuổi", "5, 15, 30, 70", "< 6 or >= 65", "Mien phi ve", "Mua ve"), ("nhiệt độ", "-2, 15, 37, 40", "< 0 or > 38", "Canh bao", "Binh thuong"), ("số tầng", "1, 13, 4, 7", "4 or 13", "Tang kieng", "Tang thuong")]]

# ============ Tong hop Level 15 ============
T("r15x.1", "code", "t14b+t15a+t15b+t15c", "Tổng hợp L15 · Theo dõi đơn {{shop}}", 3,
  task=("Cửa hàng {{shop}}:\n- `enum TrangThai { ChoXuLy, DangGiao, DaGiao, DaHuy }`\n- `record Don(string Ma, int Tien, TrangThai TrangThai, string? GhiChu);`\n"
        "Dữ liệu: {{data_t}}. In:\n1. Mỗi đơn: `<Ma>: <TrangThai> - <GhiChu ?? \"khong ghi chu\">`\n2. Tổng tiền các đơn `DaGiao` (LINQ)\n"
        "3. Đơn đầu tiên khớp property pattern `{ TrangThai: TrangThai.DangGiao, Tien: >= {{t}} }` (dùng `FirstOrDefault`, in `?.Ma ?? \"khong co\"`)"),
  expect="{{l1}}\n{{l2}}\n{{l3}}\n{{l4}}\nDa giao: {{sum}}\nDon lon dang giao: {{big}}",
  hints=["`ds.FirstOrDefault(d => d is { TrangThai: TrangThai.DangGiao, Tien: >= {{t}} })?.Ma ?? \"khong co\"`"],
  sol=('var ds = new List<Don> { {{newsC}} };\nforeach (var d in ds) Console.WriteLine($"{d.Ma}: {d.TrangThai} - {d.GhiChu ?? "khong ghi chu"}");\nConsole.WriteLine($"Da giao: {ds.Where(d => d.TrangThai == TrangThai.DaGiao).Sum(d => d.Tien)}");\n'
       'Console.WriteLine($"Don lon dang giao: {ds.FirstOrDefault(d => d is { TrangThai: TrangThai.DangGiao, Tien: >= {{t}} })?.Ma ?? "khong co"}");\n\n'
       'enum TrangThai { ChoXuLy, DangGiao, DaGiao, DaHuy }\nrecord Don(string Ma, int Tien, TrangThai TrangThai, string? GhiChu);'),
  derive=lambda r: (lambda items: dict(
        newsC=", ".join(f'new Don("{m}", {ti}, TrangThai.{st}, {"null" if g == "-" else chr(34) + g + chr(34)})' for m, ti, st, g in items),
        data_t="; ".join(f"{m} {ti} {st} {'(null)' if g == '-' else g}" for m, ti, st, g in items),
        **{f"l{i + 1}": f'{m}: {st} - {"khong ghi chu" if g == "-" else g}' for i, (m, ti, st, g) in enumerate(items)},
        sum=sum(ti for m, ti, st, g in items if st == "DaGiao"),
        big=next((m for m, ti, st, g in items if st == "DangGiao" and ti >= int(r["t"])), "khong co")))(
      [(a, int(b), c, d) for a, b, c, d in (x.split(":") for x in r["items"].split(";"))]),
  rows=[dict(shop=s, t=t, items=i) for s, t, i in [
    ("Cafe Gio", "200", "D1:150:DaGiao:-;D2:320:DangGiao:Goi truoc;D3:90:DaGiao:It da;D4:250:DaHuy:-"),
    ("Nha sach", "500", "S1:450:DangGiao:-;S2:180:DaGiao:Boc qua;S3:620:DangGiao:Giao gio HC;S4:99:DaGiao:-"),
    ("Dien may", "5000", "E1:12500:DaGiao:-;E2:890:DangGiao:-;E3:3200:ChoXuLy:Kiem tra kho;E4:450:DaGiao:Lap dat"),
    ("Thoi trang", "300", "F1:299:DangGiao:-;F2:149:DaGiao:Doi size;F3:450:DaHuy:-;F4:89:ChoXuLy:-"),
    ("Tap hoa", "100", "T1:85:DaGiao:-;T2:120:DangGiao:Goi cong;T3:60:DaGiao:-;T4:200:DangGiao:-"),
    ("Hoa tuoi", "400", "H1:350:DangGiao:Kem thiep;H2:500:DaGiao:-;H3:420:DangGiao:-;H4:180:DaGiao:Giao sang"),
    ("Banh ngot", "250", "B1:320:ChoXuLy:Viet chu;B2:120:DaGiao:-;B3:90:DangGiao:-;B4:210:DaGiao:-")]])
