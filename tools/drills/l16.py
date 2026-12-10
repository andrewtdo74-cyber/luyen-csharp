"""Level 16 - Async va du an tong hop: t16a (async/await, Task), t16b (event), t16c (du an quan ly thu vien)"""
from lib import T
import json

# ============ t16a ============
T("r16a.1", "code", "t16a", "Thứ tự chạy async: {{what}}", 2,
  task=("Viết đúng chương trình sau rồi **đoán thứ tự 5 dòng** trước khi chạy:\n- In `{{a}}`\n- `var t = {{fn}}();`\n- In `{{c}}`\n- `await t;`\n- In `{{e}}`\n\n"
        "Hàm `static async Task {{fn}}()` in `{{b}}`, `await Task.Delay(100)`, rồi in `{{d}}`."),
  expect="{{a}}\n{{b}}\n{{c}}\n{{d}}\n{{e}}",
  hints=["Hàm async chạy ngay tới `await` đầu tiên, rồi trả quyền về cho chỗ gọi."],
  sol='Console.WriteLine("{{a}}");\nvar t = {{fn}}();\nConsole.WriteLine("{{c}}");\nawait t;\nConsole.WriteLine("{{e}}");\n\nstatic async Task {{fn}}()\n{\n    Console.WriteLine("{{b}}");\n    await Task.Delay(100);\n    Console.WriteLine("{{d}}");\n}',
  rows=[dict(what=w, fn=f, a=a, b=b, c=c, d=d, e=e) for w, f, a, b, c, d, e in [
    ("tải file", "TaiFileAsync", "Bam tai", "Bat dau tai", "Van dung duoc app", "Tai xong", "Mo file"),
    ("nấu cơm", "NauComAsync", "Vo gao", "Bat noi com", "Nau canh trong luc cho", "Com chin", "Don com"),
    ("giặt đồ", "GiatDoAsync", "Bo do vao may", "May bat dau giat", "Di rua chen", "May giat xong", "Phoi do"),
    ("đặt xe", "DatXeAsync", "Mo app", "Tim tai xe", "Chuan bi do", "Tai xe den", "Len xe"),
    ("gửi email", "GuiEmailAsync", "Viet email", "Dang gui", "Tra loi tin nhan khac", "Da gui", "Dong hop thu"),
    ("pha cà phê", "PhaCaPheAsync", "Cho ca phe vao phin", "Rot nuoc soi", "Nuong banh mi", "Ca phe da nho xong", "An sang"),
    ("cập nhật app", "CapNhatAsync", "Bam cap nhat", "Dang tai ban moi", "Doc tin tuc", "Cap nhat xong", "Khoi dong lai"),
    ("in tài liệu", "InAsync", "Bam in", "May in khoi dong", "Soan email", "In xong", "Lay giay")]])

T("r16a.2", "code", "t16a", "Task trả về giá trị: {{what}}", 1,
  task="Viết `static async Task<int> {{fn}}(int a, int b)` chờ `Task.Delay(50)` (giả lập {{what}} chậm) rồi trả `{{expr}}`. Dùng `await` gọi với `({{a}}, {{b}})` và `({{c}}, {{d}})`, in kết quả.",
  expect="{{label}}: {{r1}}\n{{label}}: {{r2}}",
  hints=["`int kq = await {{fn}}({{a}}, {{b}});`"],
  sol='int x = await {{fn}}({{a}}, {{b}});\nConsole.WriteLine($"{{label}}: {x}");\nint y = await {{fn}}({{c}}, {{d}});\nConsole.WriteLine($"{{label}}: {y}");\n\nstatic async Task<int> {{fn}}(int a, int b)\n{\n    await Task.Delay(50);\n    return {{expr}};\n}',
  derive=lambda r: dict(r1=eval(r["expr"].replace("/", "//"), {}, dict(a=int(r["a"]), b=int(r["b"]))), r2=eval(r["expr"].replace("/", "//"), {}, dict(a=int(r["c"]), b=int(r["d"])))),
  rows=[dict(what=w, fn=f, expr=e, label=l, a=a, b=b, c=c, d=d) for w, f, e, l, a, b, c, d in [
    ("tính tiền", "TinhTienAsync", "a * b", "Thanh tien", "3", "45000", "2", "120000"), ("tra tồn kho", "TonKhoAsync", "a - b", "Con lai", "120", "37", "50", "50"),
    ("tính phí ship", "PhiShipAsync", "a * 5000 + b", "Phi ship", "4", "15000", "10", "0"), ("đổi phút", "DoiPhutAsync", "a * 60 + b", "Tong phut", "2", "15", "1", "45"),
    ("chia nhóm", "ChiaNhomAsync", "a / b", "So nhom", "47", "5", "30", "6"), ("cộng điểm", "CongDiemAsync", "a + b", "Tong diem", "85", "10", "60", "25"),
    ("tính diện tích", "DienTichAsync", "a * b", "Dien tich", "12", "8", "5", "5")]])

T("r16a.3", "code", "t16a", "Chạy song song với WhenAll: {{what}}", 2,
  task="{{what}}: viết `static async Task<int> {{fn}}(string ten, int ms, int ketQua)` chờ `Task.Delay(ms)` rồi trả `ketQua`. Tạo 3 task ({{t_txt}}), `await Task.WhenAll(...)` lấy mảng kết quả, in từng giá trị và tổng.",
  expect="{{n1}}: {{v1}}\n{{n2}}: {{v2}}\n{{n3}}: {{v3}}\nTong: {{tot}}",
  hints=["`int[] kq = await Task.WhenAll(t1, t2, t3);` — thứ tự kết quả theo thứ tự truyền vào, không theo việc nào xong trước."],
  sol=('var t1 = {{fn}}("{{n1}}", {{m1}}, {{v1}});\nvar t2 = {{fn}}("{{n2}}", {{m2}}, {{v2}});\nvar t3 = {{fn}}("{{n3}}", {{m3}}, {{v3}});\nint[] kq = await Task.WhenAll(t1, t2, t3);\n'
       'Console.WriteLine($"{{n1}}: {kq[0]}");\nConsole.WriteLine($"{{n2}}: {kq[1]}");\nConsole.WriteLine($"{{n3}}: {kq[2]}");\nConsole.WriteLine($"Tong: {kq[0] + kq[1] + kq[2]}");\n\n'
       'static async Task<int> {{fn}}(string ten, int ms, int ketQua)\n{\n    await Task.Delay(ms);\n    return ketQua;\n}'),
  derive=lambda r: dict(tot=int(r["v1"]) + int(r["v2"]) + int(r["v3"]), t_txt=f'{r["n1"]} {r["m1"]}ms → {r["v1"]}, {r["n2"]} {r["m2"]}ms → {r["v2"]}, {r["n3"]} {r["m3"]}ms → {r["v3"]}'),
  rows=[dict(what=w, fn=f, n1=a, m1=x, v1=p, n2=b, m2=y, v2=q, n3=c, m3=z, v3=s) for w, f, a, x, p, b, y, q, c, z, s in [
    ("Lấy doanh số 3 chi nhánh", "LayDoanhSoAsync", "Quan 1", "300", "120", "Quan 3", "100", "95", "Thu Duc", "200", "140"),
    ("Đếm lượt xem 3 video", "DemLuotXemAsync", "Video A", "150", "1200", "Video B", "50", "560", "Video C", "250", "8900"),
    ("Hỏi giá 3 nhà cung cấp", "HoiGiaAsync", "NCC 1", "200", "350", "NCC 2", "300", "320", "NCC 3", "100", "410"),
    ("Tải 3 file", "TaiFileAsync", "anh.png", "120", "2", "video.mp4", "300", "45", "nhac.mp3", "60", "5"),
    ("Đọc 3 cảm biến", "DocCamBienAsync", "Phong khach", "80", "27", "Phong ngu", "40", "25", "Bep", "120", "31"),
    ("Đếm khách 3 cửa hàng", "DemKhachAsync", "Shop A", "100", "85", "Shop B", "250", "120", "Shop C", "50", "64"),
    ("Kiểm tra kho 3 nơi", "KiemKhoAsync", "Kho HN", "90", "500", "Kho DN", "30", "320", "Kho HCM", "150", "780")]])

T("r16a.4", "code", "t16a", "Vòng lặp chờ từng bước: {{what}}", 1,
  task="{{what}}: viết `static async Task {{fn}}(int soBuoc)` dùng `for` in `{{verb}} i/soBuoc` sau mỗi `await Task.Delay(20)`, cuối cùng in `{{done}}`. Gọi `await {{fn}}({{n}});`.",
  expect="{{lines}}\n{{done}}",
  hints=["`for (int i = 1; i <= soBuoc; i++) { await Task.Delay(20); Console.WriteLine($\"{{verb}} {i}/{soBuoc}\"); }`"],
  sol='await {{fn}}({{n}});\n\nstatic async Task {{fn}}(int soBuoc)\n{\n    for (int i = 1; i <= soBuoc; i++)\n    {\n        await Task.Delay(20);\n        Console.WriteLine($"{{verb}} {i}/{soBuoc}");\n    }\n    Console.WriteLine("{{done}}");\n}',
  derive=None, rows=[])

T("r16a.5", "code", "t16a", "Nối hai việc async: {{what}}", 2,
  task="{{what}}: hàm 1 `static async Task<{{t1}}> {{f1}}()` trả `{{v1}}` sau `Task.Delay(30)`; hàm 2 `static async Task<int> {{f2}}({{t1}} x)` trả `{{expr}}` sau `Task.Delay(30)`. Kết quả hàm 1 là đầu vào hàm 2. In cả hai.",
  expect="{{k1}}: {{o1}}\n{{k2}}: {{o2}}",
  hints=["`var a = await {{f1}}(); var b = await {{f2}}(a);` — phải chờ việc 1 xong mới có dữ liệu cho việc 2."],
  sol='var a = await {{f1}}();\nConsole.WriteLine($"{{k1}}: {a}");\nint b = await {{f2}}(a);\nConsole.WriteLine($"{{k2}}: {b}");\n\nstatic async Task<{{t1}}> {{f1}}()\n{\n    await Task.Delay(30);\n    return {{v1}};\n}\n\nstatic async Task<int> {{f2}}({{t1}} x)\n{\n    await Task.Delay(30);\n    return {{expr}};\n}',
  derive=lambda r: (lambda x: dict(o1=x, o2=eval(r["py"], {}, dict(x=x))))(r["v1"].strip('"') if r["t1"] == "string" else int(r["v1"])),
  rows=[dict(what=w, t1=t, f1=f1, v1=v, f2=f2, expr=e, py=p, k1=k1, k2=k2) for w, t, f1, v, f2, e, p, k1, k2 in [
    ("Lấy mã đơn rồi tính tổng", "int", "LayMaDonAsync", "1042", "TongTienAsync", "x % 100 * 10000", "x % 100 * 10000", "Ma don", "Tong tien"),
    ("Lấy tên rồi đếm ký tự", "string", "LayTenAsync", "\"Andrew\"", "DemKyTuAsync", "x.Length", "len(x)", "Ten", "So ky tu"),
    ("Lấy số người rồi tính bàn", "int", "LaySoNguoiAsync", "23", "TinhBanAsync", "(x + 3) / 4", "(x + 3) // 4", "So nguoi", "So ban"),
    ("Lấy tuổi rồi tính năm sinh", "int", "LayTuoiAsync", "29", "NamSinhAsync", "2026 - x", "2026 - x", "Tuoi", "Nam sinh"),
    ("Lấy email rồi tìm vị trí @", "string", "LayEmailAsync", "\"lan@mail.com\"", "ViTriAsync", "x.IndexOf('@')", "x.index('@')", "Email", "Vi tri @"),
    ("Lấy số km rồi tính phí", "int", "LayKmAsync", "12", "TinhPhiAsync", "x * 12000 + 10000", "x * 12000 + 10000", "So km", "Phi"),
    ("Lấy mã phòng rồi lấy tầng", "string", "LayPhongAsync", "\"P1208\"", "LayTangAsync", "int.Parse(x.Substring(1, 2))", "int(x[1:3])", "Phong", "Tang")]])

T("r16a.6", "fix", "t16a", "Sửa lỗi quên await: {{what}}", 1,
  task="Chương trình {{what}} không biên dịch: gán `Task<int>` cho biến `int` vì quên `await`. Sửa dòng gọi hàm.",
  starter='int kq = {{fn}}({{a}});\nConsole.WriteLine($"{{label}}: {kq}");\n\nstatic async Task<int> {{fn}}(int x)\n{\n    await Task.Delay(30);\n    return {{expr}};\n}',
  expect="{{label}}: {{res}}",
  hints=["Hàm `async` trả `Task<int>`; muốn lấy `int` bên trong thì phải `await`."],
  sol='int kq = await {{fn}}({{a}});\nConsole.WriteLine($"{{label}}: {kq}");\n\nstatic async Task<int> {{fn}}(int x)\n{\n    await Task.Delay(30);\n    return {{expr}};\n}',
  derive=lambda r: dict(res=eval(r["expr"].replace("/", "//"), {}, dict(x=int(r["a"])))),
  rows=[dict(what=w, fn=f, a=a, expr=e, label=l) for w, f, a, e, l in [
    ("tính thuế", "TinhThueAsync", "500000", "x / 10", "Thue"), ("đổi giờ", "DoiPhutAsync", "3", "x * 60", "Phut"), ("tính bình phương", "BinhPhuongAsync", "12", "x * x", "Ket qua"),
    ("đếm chữ số", "DemAsync", "98765", "x.ToString().Length", "So chu so"), ("tính điểm thưởng", "DiemThuongAsync", "356000", "x / 1000", "Diem"), ("tăng lương 10%", "TangLuongAsync", "12000000", "x + x / 10", "Luong moi"),
    ("tính vé người lớn", "VeAsync", "4", "x * 95000", "Tien ve")]])
for t in __import__("lib").TEMPLATES:
    if t["id"] == "r16a.6":
        t["derive"] = lambda r: dict(res=len(r["a"]) if "Length" in r["expr"] else eval(r["expr"].replace("/", "//"), {}, dict(x=int(r["a"]))))

T("r16a.7", "code", "t16a", "Bắt lỗi trong async: {{what}}", 2,
  task="Hàm `static async Task<int> {{fn}}(int x)` chờ `Task.Delay(30)`; nếu `{{bad}}` thì ném `ArgumentException(\"{{msg}}\")`, ngược lại trả `{{expr}}`. Gọi với `{{a}}` rồi `{{b}}`, mỗi lần bọc `try`/`catch` quanh `await`.",
  expect="{{r1}}\n{{r2}}",
  hints=["Lỗi ném trong hàm async sẽ bay ra đúng chỗ `await` — bắt bằng `try/catch` như bình thường."],
  sol=('foreach (int x in new[] { {{a}}, {{b}} })\n{\n    try\n    {\n        int kq = await {{fn}}(x);\n        Console.WriteLine($"{x} -> {kq}");\n    }\n    catch (ArgumentException ex)\n    {\n        Console.WriteLine($"{x}: {ex.Message}");\n    }\n}\n\n'
       'static async Task<int> {{fn}}(int x)\n{\n    await Task.Delay(30);\n    if ({{bad}}) throw new ArgumentException("{{msg}}");\n    return {{expr}};\n}'),
  derive=lambda r: {f"r{i}": (f'{r[k]}: {r["msg"]}' if eval(r["bad"].replace("||", " or "), {}, dict(x=int(r[k]))) else f'{r[k]} -> {eval(r["expr"].replace("/", "//"), {}, dict(x=int(r[k])))}') for i, k in ((1, "a"), (2, "b"))},
  rows=[dict(what=w, fn=f, bad=b, msg=m, expr=e, a=a, b=bb) for w, f, b, m, e, a, bb in [
    ("đặt vé", "DatVeAsync", "x <= 0", "So ve phai duong", "x * 95000", "2", "0"), ("rút tiền", "RutTienAsync", "x > 5000", "Vuot han muc", "5000 - x", "7000", "1500"),
    ("tra cứu phòng", "TraPhongAsync", "x < 100 || x > 999", "Ma phong sai", "x / 100", "1208", "305"), ("đổi điểm", "DoiDiemAsync", "x < 100", "Can it nhat 100 diem", "x / 100", "450", "50"),
    ("đặt bàn", "DatBanAsync", "x > 20", "Qua so nguoi", "(x + 3) / 4", "6", "25"), ("tính ship", "ShipAsync", "x > 50", "Ngoai vung giao", "x * 5000", "12", "80"),
    ("chọn tầng", "ChonTangAsync", "x < 1 || x > 30", "Tang khong ton tai", "x * 3", "31", "7")]])

# ============ t16b ============
DEV = [
    # what, C, ev, method, mmsg, s1, s2
    ("cửa", "Cua", "DaMo", "Mo", "Cua mo", "Den bat", "Chuong reo"),
    ("máy pha cà phê", "MayPha", "PhaXong", "Pha", "Dang pha...", "Bao den xanh", "Phat nhac"),
    ("đơn hàng", "DonHang", "DaThanhToan", "ThanhToan", "Thanh toan thanh cong", "Gui email xac nhan", "Tru kho"),
    ("báo thức", "BaoThuc", "DenGio", "Kiem", "7:00 roi", "Bat den", "Mo nhac"),
    ("cảm biến khói", "CamBienKhoi", "PhatHienKhoi", "Quet", "Phat hien khoi!", "Hu coi", "Goi bao ve"),
    ("bài học", "BaiHoc", "HocXong", "HoanThanh", "Hoan thanh bai hoc", "Cong 50 diem", "Mo bai tiep theo"),
    ("máy giặt", "MayGiat", "GiatXong", "Giat", "Dang giat...", "Bip bip", "Gui thong bao dien thoai"),
    ("trận đấu", "TranDau", "KetThuc", "ThoiCoi", "Hiep 2 ket thuc", "Cap nhat bang xep hang", "Gui ket qua"),
]
DR16 = [dict(what=w, C=C, ev=e, m=m, mm=mm, s1=s1, s2=s2) for w, C, e, m, mm, s1, s2 in DEV]

T("r16b.1", "code", "t16b", "Event với hai người nghe: {{what}}", 1,
  task="`class {{C}}` có `public event Action? {{ev}};` và phương thức `{{m}}()` in `{{mm}}` rồi phát sự kiện (`{{ev}}?.Invoke()`). Bên ngoài đăng ký 2 hành động: in `{{s1}}` và in `{{s2}}`. Gọi `{{m}}()`.",
  expect="{{mm}}\n{{s1}}\n{{s2}}",
  hints=["Đăng ký: `x.{{ev}} += () => Console.WriteLine(\"{{s1}}\");`"],
  sol='var x = new {{C}}();\nx.{{ev}} += () => Console.WriteLine("{{s1}}");\nx.{{ev}} += () => Console.WriteLine("{{s2}}");\nx.{{m}}();\n\nclass {{C}}\n{\n    public event Action? {{ev}};\n    public void {{m}}()\n    {\n        Console.WriteLine("{{mm}}");\n        {{ev}}?.Invoke();\n    }\n}',
  rows=DR16)

T("r16b.2", "code", "t16b", "Event mang dữ liệu: {{what}}", 2,
  task="`class {{C}}` có `public event Action<string>? {{ev}};` và `{{m}}(string ten)` phát sự kiện kèm `ten`. Đăng ký một người nghe in `{{tpl_t}}`. Gọi `{{m}}` cho `{{a}}` và `{{b}}`.",
  expect="{{l1}}\n{{l2}}",
  hints=["`{{ev}}?.Invoke(ten);` — người nghe nhận dữ liệu qua tham số lambda: `ten => ...`."],
  sol='var x = new {{C}}();\nx.{{ev}} += ten => Console.WriteLine($"{{tpl}}");\nx.{{m}}("{{a}}");\nx.{{m}}("{{b}}");\n\nclass {{C}}\n{\n    public event Action<string>? {{ev}};\n    public void {{m}}(string ten) => {{ev}}?.Invoke(ten);\n}',
  derive=lambda r: dict(tpl_t=r["tpl"].replace("{ten}", "<ten>"), l1=r["tpl"].replace("{ten}", r["a"]), l2=r["tpl"].replace("{ten}", r["b"])),
  rows=[dict(what=w, C=C, ev=e, m=m, tpl=t, a=a, b=b) for w, C, e, m, t, a, b in [
    ("khách vào cửa hàng", "CuaHang", "KhachVao", "Vao", "Xin chao {ten}!", "Lan", "Minh"), ("tin nhắn mới", "HopThu", "CoTinMoi", "Nhan", "Tin moi tu {ten}", "Me", "Sep"),
    ("đơn mới", "Bep", "CoDonMoi", "NhanDon", "Bep nhan mon: {ten}", "Pho bo", "Com ga"), ("người chơi thắng", "TroChoi", "CoNguoiThang", "KetThuc", "*** {ten} chien thang ***", "Andrew", "Mai"),
    ("file tải xong", "TrinhTai", "TaiXong", "HoanTat", "Da tai: {ten}", "anh.png", "video.mp4"), ("nhân viên check-in", "MayChamCong", "CheckIn", "Quet", "{ten} da den", "Hung", "Thao"),
    ("sách được trả", "ThuVien", "SachDuocTra", "Tra", "Sach '{ten}' da ve ke", "Sapiens", "Dune")]])

T("r16b.3", "code", "t16b", "Hủy đăng ký với -=: {{what}}", 2,
  task="Dùng `class {{C}}` (event `{{ev}}`, phương thức `{{m}}()` in `{{mm}}` rồi phát sự kiện). Lưu hành động `Action nghe = () => Console.WriteLine(\"{{s1}}\");`, đăng ký, gọi `{{m}}()`; rồi **hủy đăng ký** bằng `-=` và gọi `{{m}}()` lần nữa.",
  expect="{{mm}}\n{{s1}}\n{{mm}}",
  hints=["Muốn hủy được, phải giữ lambda trong một biến rồi `-=` đúng biến đó."],
  sol='var x = new {{C}}();\nAction nghe = () => Console.WriteLine("{{s1}}");\nx.{{ev}} += nghe;\nx.{{m}}();\nx.{{ev}} -= nghe;\nx.{{m}}();\n\nclass {{C}}\n{\n    public event Action? {{ev}};\n    public void {{m}}()\n    {\n        Console.WriteLine("{{mm}}");\n        {{ev}}?.Invoke();\n    }\n}',
  rows=DR16[:7])

T("r16b.4", "code", "t16b", "EventHandler chuẩn .NET: {{what}}", 2,
  task="`class {{C}}` có `public string Ten {{ get; }}` (gán qua constructor) và `public event EventHandler<int>? {{ev}};`. Phương thức `{{m}}(int x)` phát `{{ev}}?.Invoke(this, x)`. Người nghe dùng `(sender, so) => ...` in `<Ten của sender>: {{fmt_t}}`. Gọi `{{m}}({{a}})`.",
  expect="{{n}}: {{res}}",
  hints=["Ép sender về đúng kiểu: `var nguon = ({{C}})sender!;`"],
  sol='var x = new {{C}}("{{n}}");\nx.{{ev}} += (sender, so) =>\n{\n    var nguon = ({{C}})sender!;\n    Console.WriteLine($"{nguon.Ten}: {{fmt}}");\n};\nx.{{m}}({{a}});\n\nclass {{C}}\n{\n    public string Ten { get; }\n    public event EventHandler<int>? {{ev}};\n    public {{C}}(string ten) { Ten = ten; }\n    public void {{m}}(int x) => {{ev}}?.Invoke(this, x);\n}',
  derive=lambda r: dict(fmt_t=r["fmt"].replace("{so}", "<so>"), res=r["fmt"].replace("{so}", r["a"])),
  rows=[dict(what=w, C=C, ev=e, m=m, n=n, fmt=f, a=a) for w, C, e, m, n, f, a in [
    ("nhiệt kế", "NhietKe", "DoXong", "Do", "Phong khach", "{so} do C", "27"), ("cân điện tử", "Can", "CanXong", "CanHang", "Can bep", "{so} gram", "350"),
    ("đồng hồ bước", "DongHo", "CapNhat", "DemBuoc", "Dong ho cua Lan", "{so} buoc", "8450"), ("ví điện tử", "Vi", "NhanTien", "Nap", "Vi cua Minh", "+{so}d", "200000"),
    ("kho", "Kho", "ThayDoi", "Xuat", "Kho Ha Noi", "con {so} thung", "48"), ("máy đo tốc độ", "Radar", "PhatHien", "Do", "Radar so 3", "{so} km/h", "72"), ("bảng điểm", "BangDiem", "CoDiem", "Cham", "Lop CS01", "diem {so}", "9")]])
for t in __import__("lib").TEMPLATES:
    if t["id"] == "r16b.4": t["task"] = t["task"].replace("{{ get; }}", "{ get; }")

T("r16b.5", "code", "t16b", "Phát sự kiện khi chạm ngưỡng: {{what}}", 2,
  task="`class {{C}}` có field `{{f}} = {{s}}`, `public event Action? {{ev}};` và `{{m}}(int x)`: trừ `x`, in `Con: <giá trị>`; nếu còn **≤ {{t}}** thì phát `{{ev}}`. Người nghe in `{{alert}}`. Gọi `{{m}}({{a}})`, `{{m}}({{b}})`.",
  expect="{{l1}}\n{{l2}}",
  hints=["`if ({{f}} <= {{t}}) {{ev}}?.Invoke();` đặt sau khi in."],
  sol='var x = new {{C}}();\nx.{{ev}} += () => Console.WriteLine("{{alert}}");\nx.{{m}}({{a}});\nx.{{m}}({{b}});\n\nclass {{C}}\n{\n    private int {{f}} = {{s}};\n    public event Action? {{ev}};\n    public void {{m}}(int x)\n    {\n        {{f}} -= x;\n        Console.WriteLine($"Con: {{{f}}}");\n        if ({{f}} <= {{t}}) {{ev}}?.Invoke();\n    }\n}',
  derive=None, rows=[])

T("r16b.6", "fix", "t16b", "Sửa lỗi phát event khi chưa ai nghe: {{what}}", 1,
  task="Chương trình {{what}} bị `NullReferenceException` vì phát sự kiện khi **chưa có ai đăng ký**. Sửa dòng phát sự kiện.",
  starter='var x = new {{C}}();\nx.{{m}}();\nConsole.WriteLine("Xong");\n\nclass {{C}}\n{\n    public event Action? {{ev}};\n    public void {{m}}()\n    {\n        Console.WriteLine("{{mm}}");\n        {{ev}}.Invoke();\n    }\n}',
  expect="{{mm}}\nXong",
  hints=["`{{ev}}?.Invoke();` — dấu `?` bỏ qua khi event đang là null."],
  sol='var x = new {{C}}();\nx.{{m}}();\nConsole.WriteLine("Xong");\n\nclass {{C}}\n{\n    public event Action? {{ev}};\n    public void {{m}}()\n    {\n        Console.WriteLine("{{mm}}");\n        {{ev}}?.Invoke();\n    }\n}',
  rows=DR16[1:8])

T("r16b.7", "code", "t16b", "Đếm số lần sự kiện: {{what}}", 1,
  task="Dùng `class {{C}}` (event `{{ev}}`, `{{m}}()` in `{{mm}}` rồi phát). Bên ngoài có biến `int dem = 0;` và đăng ký `() => dem++`. Gọi `{{m}}()` bằng vòng `for` `{{n}}` lần, rồi in số lần sự kiện xảy ra.",
  expect="{{lines}}\nSu kien xay ra: {{n}} lan",
  hints=["Lambda dùng được biến bên ngoài: `x.{{ev}} += () => dem++;`"],
  sol='var x = new {{C}}();\nint dem = 0;\nx.{{ev}} += () => dem++;\nfor (int i = 0; i < {{n}}; i++) x.{{m}}();\nConsole.WriteLine($"Su kien xay ra: {dem} lan");\n\nclass {{C}}\n{\n    public event Action? {{ev}};\n    public void {{m}}()\n    {\n        Console.WriteLine("{{mm}}");\n        {{ev}}?.Invoke();\n    }\n}',
  derive=None, rows=[])

# ============ t16c ============
LIBS = [
    # what, C, author-ish field, items "ten:tacgia:nam"
    ("thư viện", "Sach", "TacGia", "Sapiens:Harari:2011;Dune:Herbert:1965;Homo Deus:Harari:2015;Deep Work:Newport:2016;Digital Minimalism:Newport:2019"),
    ("tiệm cho thuê phim", "Phim", "DaoDien", "Mat Biec:Victor Vu:2019;Bo Gia:Tran Thanh:2021;Nha Ba Nu:Tran Thanh:2023;Lat Mat 6:Ly Hai:2023;Lat Mat 7:Ly Hai:2024"),
    ("tủ đồ chơi", "DoChoi", "Hang", "Lego City:Lego:2022;Lego Ninja:Lego:2023;Rubik:GAN:2020;Xe dieu khien:Hot Wheels:2021;Puzzle 1000:GAN:2019"),
    ("kho dụng cụ", "DungCu", "Hang", "May khoan:Bosch:2020;May cat:Makita:2021;Kim dien:Stanley:2018;May bat vit:Bosch:2023;Thuoc laser:Makita:2022"),
    ("thư viện game", "Game", "NhaPhatHanh", "Skyrim:Bethesda:2011;Fallout 4:Bethesda:2015;Hades:Supergiant:2020;Celeste:Maddy:2018;Starfield:Bethesda:2023"),
    ("tủ sách lập trình", "SachIT", "TacGia", "Clean Code:Martin:2008;Clean Architecture:Martin:2017;Refactoring:Fowler:1999;CSharp in Depth:Skeet:2019;Patterns:Fowler:2002"),
    ("phòng nhạc cụ", "NhacCu", "Hang", "Guitar go:Yamaha:2019;Piano dien:Casio:2021;Trong jazz:Pearl:2017;Organ:Yamaha:2022;Ukulele:Casio:2020"),
    ("kệ đĩa nhạc", "Dia", "CaSi", "Album 1:Den:2019;Album 2:Den:2022;Album 3:Hoa Minzy:2021;Album 4:My Tam:2020;Album 5:My Tam:2023"),
]
def lrow(x):
    w, C, A, it = x
    L = [(a, b, int(c)) for a, b, c in (s.split(":") for s in it.split(";"))]
    return dict(what=w, C=C, A=A, items=it, L=L,
                newsC=", ".join(f'new {C}("{a}", "{b}", {c})' for a, b, c in L),
                table=" / ".join(f"{a} - {b} ({c})" for a, b, c in L))
LR = [lrow(x) for x in LIBS]
BOOK = ('class {{C}}\n{\n    public string Ten { get; }\n    public string {{A}} { get; }\n    public int Nam { get; }\n    public bool DangMuon { get; set; }\n\n'
        '    public {{C}}(string ten, string a, int nam) { Ten = ten; {{A}} = a; Nam = nam; }\n\n    public override string ToString() => $"{Ten} - {{{A}}} ({Nam}){(DangMuon ? " [dang muon]" : "")}";\n}')
HEAD16 = 'var ds = new List<{{C}}> { {{newsC}} };\n'

T("r16c.1", "code", "t16c", "Tìm kiếm không phân biệt hoa thường: {{what}}", 2,
  task="Quản lý {{what}} (class `{{C}}` có `Ten`, `{{A}}`, `Nam`, `DangMuon`, `ToString`):\n```text\n{{table}}\n```\nHỏi từ khóa, dùng LINQ lọc các mục có `Ten` **chứa** từ khóa (không phân biệt hoa thường) và in từng mục; không có thì in `Khong tim thay`.",
  expect="Tu khoa: [[{{q}}]]\n{{res}}",
  hints=["`x.Ten.Contains(tuKhoa, StringComparison.OrdinalIgnoreCase)`"],
  sol=(HEAD16 + 'Console.Write("Tu khoa: ");\nstring tuKhoa = Console.ReadLine() ?? "";\nvar kq = ds.Where(x => x.Ten.Contains(tuKhoa, StringComparison.OrdinalIgnoreCase)).ToList();\nif (kq.Count == 0) Console.WriteLine("Khong tim thay");\nforeach (var x in kq) Console.WriteLine(x);\n\n' + BOOK),
  derive=None, rows=[])

T("r16c.2", "code", "t16c", "Mượn và trả: {{what}}", 2,
  task="Quản lý {{what}}:\n```text\n{{table}}\n```\nViết `static string Muon(List<{{C}}> ds, string ten)` và `static string Tra(...)` trả thông báo: không có → `Khong co <ten>`; mượn khi đang mượn → `<ten> da co nguoi muon`; trả khi chưa mượn → `<ten> chua duoc muon`; thành công → `Da muon <ten>` / `Da tra <ten>`. Chạy lần lượt: Muon `{{a}}`, Muon `{{a}}`, Tra `{{b}}`, Muon `{{z}}`, Tra `{{a}}`.",
  expect="Da muon {{a}}\n{{a}} da co nguoi muon\n{{b}} chua duoc muon\nKhong co {{z}}\nDa tra {{a}}",
  hints=["Tìm: `var s = ds.FirstOrDefault(x => x.Ten == ten); if (s == null) return $\"Khong co {ten}\";`"],
  sol=(HEAD16 + 'Console.WriteLine(Muon(ds, "{{a}}"));\nConsole.WriteLine(Muon(ds, "{{a}}"));\nConsole.WriteLine(Tra(ds, "{{b}}"));\nConsole.WriteLine(Muon(ds, "{{z}}"));\nConsole.WriteLine(Tra(ds, "{{a}}"));\n\n'
       'static string Muon(List<{{C}}> ds, string ten)\n{\n    var s = ds.FirstOrDefault(x => x.Ten == ten);\n    if (s == null) return $"Khong co {ten}";\n    if (s.DangMuon) return $"{ten} da co nguoi muon";\n    s.DangMuon = true;\n    return $"Da muon {ten}";\n}\n\n'
       'static string Tra(List<{{C}}> ds, string ten)\n{\n    var s = ds.FirstOrDefault(x => x.Ten == ten);\n    if (s == null) return $"Khong co {ten}";\n    if (!s.DangMuon) return $"{ten} chua duoc muon";\n    s.DangMuon = false;\n    return $"Da tra {ten}";\n}\n\n' + BOOK),
  derive=lambda r: dict(a=r["L"][0][0], b=r["L"][2][0]),
  rows=[dict(r, z=z) for r, z in zip(LR[:7], ["Atomic Habits", "Lat Mat 8", "Lego Star Wars", "May han", "Elden Ring", "Head First", "Saxophone"])])

T("r16c.3", "code", "t16c", "Menu lặp đến khi thoát: {{what}}", 2,
  task=("Menu {{what}} lặp bằng `while (true)`: `1` xem danh sách (dùng `ToString`), `2` đếm số mục, `3` mục mới nhất (theo `Nam`), `0` thoát (in `Tam biet`), số khác in `Khong co lua chon nay`. Dùng `switch`. Dữ liệu:\n```text\n{{table}}\n```"),
  expect="Chon: [[2]]\nCo 5 muc\nChon: [[3]]\nMoi nhat: {{newest}}\nChon: [[9]]\nKhong co lua chon nay\nChon: [[0]]\nTam biet",
  hints=["Kiểm tra `0` trước `switch` để `break` khỏi `while`; mới nhất: `ds.OrderByDescending(x => x.Nam).First()`."],
  sol=(HEAD16 + 'while (true)\n{\n    Console.Write("Chon: ");\n    string chon = Console.ReadLine() ?? "";\n    if (chon == "0")\n    {\n        Console.WriteLine("Tam biet");\n        break;\n    }\n    switch (chon)\n    {\n'
       '        case "1":\n            foreach (var x in ds) Console.WriteLine(x);\n            break;\n        case "2":\n            Console.WriteLine($"Co {ds.Count} muc");\n            break;\n        case "3":\n            Console.WriteLine($"Moi nhat: {ds.OrderByDescending(x => x.Nam).First()}");\n            break;\n'
       '        default:\n            Console.WriteLine("Khong co lua chon nay");\n            break;\n    }\n}\n\n' + BOOK),
  derive=lambda r: (lambda b: dict(newest=f"{b[0]} - {b[1]} ({b[2]})"))(sorted(r["L"], key=lambda t: -t[2])[0]),
  rows=LR[:7])

T("r16c.4", "code", "t16c", "Lưu và nạp file văn bản: {{what}}", 2,
  task="Lưu {{what}} ra file `{{file}}`, mỗi mục một dòng dạng `Ten|{{A}}|Nam` (dùng `Select` + `File.WriteAllLines`). Sau đó nạp lại bằng `ReadAllLines` + `Split('|')` thành danh sách mới, in số mục và mục cuối cùng. Dữ liệu:\n```text\n{{table}}\n```",
  expect="Da luu 5 dong\nNap lai: 5 muc\nCuoi cung: {{last}}",
  hints=["`File.WriteAllLines(path, ds.Select(x => $\"{x.Ten}|{x.{{A}}}|{x.Nam}\"));`"],
  sol=(HEAD16 + 'string path = "{{file}}";\nFile.WriteAllLines(path, ds.Select(x => $"{x.Ten}|{x.{{A}}}|{x.Nam}"));\nConsole.WriteLine($"Da luu {File.ReadAllLines(path).Length} dong");\nvar moi = new List<{{C}}>();\nforeach (string dong in File.ReadAllLines(path))\n{\n'
       '    string[] p = dong.Split(\'|\');\n    moi.Add(new {{C}}(p[0], p[1], int.Parse(p[2])));\n}\nConsole.WriteLine($"Nap lai: {moi.Count} muc");\nConsole.WriteLine($"Cuoi cung: {moi[moi.Count - 1]}");\n\n' + BOOK),
  derive=lambda r: (lambda b: dict(last=f"{b[0]} - {b[1]} ({b[2]})", file=r["C"].lower() + "-r16c4.txt"))(r["L"][-1]),
  rows=LR[:7])

T("r16c.5", "code", "t16c", "Sắp xếp theo năm: {{what}}", 1,
  task="Danh sách {{what}}:\n```text\n{{table}}\n```\nIn các mục theo `Nam` **tăng dần** (cùng năm thì theo `Ten`) bằng LINQ và `ToString`. Đánh dấu mục thứ 2 là đang mượn trước khi in.",
  expect="{{lines}}",
  hints=["`ds[1].DangMuon = true;` rồi `foreach (var x in ds.OrderBy(x => x.Nam).ThenBy(x => x.Ten))`."],
  sol=HEAD16 + 'ds[1].DangMuon = true;\nforeach (var x in ds.OrderBy(x => x.Nam).ThenBy(x => x.Ten))\n{\n    Console.WriteLine(x);\n}\n\n' + BOOK,
  derive=lambda r: (lambda L: dict(**{f"l{i + 1}": f"{a} - {b} ({c})" + (" [dang muon]" if (a, b, c) == r["L"][1] else "") for i, (a, b, c) in enumerate(sorted(L, key=lambda t: (t[2], t[0])))}))(r["L"]),
  rows=LR[:7])

T("r16c.6", "code", "t16c", "Thống kê theo {{A}}: {{what}}", 2,
  task="Danh sách {{what}}:\n```text\n{{table}}\n```\n`GroupBy(x => x.{{A}})`, sắp nhóm theo số lượng giảm dần rồi theo tên nhóm, in `<{{A}}>: <số mục> (<các Ten nối bằng \", \">)`.",
  expect="{{lines}}",
  hints=["`ds.GroupBy(x => x.{{A}}).OrderByDescending(g => g.Count()).ThenBy(g => g.Key)`"],
  sol=HEAD16 + 'foreach (var g in ds.GroupBy(x => x.{{A}}).OrderByDescending(g => g.Count()).ThenBy(g => g.Key))\n{\n    Console.WriteLine($"{g.Key}: {g.Count()} ({string.Join(", ", g.Select(x => x.Ten))})");\n}\n\n' + BOOK,
  derive=None, rows=[])

T("r16c.7", "code", "t16c", "Lưu và nạp bằng JSON: {{what}}", 2,
  task="Dùng `record {{R}}(string Ten, string {{A}}, int Nam);` cho {{what}}. Serialize `List<{{R}}>` (5 mục dưới) vào `{{file}}`, đọc lại và Deserialize, in số mục và mục có `Nam` nhỏ nhất (record tự in đẹp).\n```text\n{{table}}\n```",
  expect="Da luu {{file}}\nNap lai: 5 muc\nCu nhat: {{oldest}}",
  hints=["`JsonSerializer.Deserialize<List<{{R}}>>(File.ReadAllText(path))!`", "Record có constructor chính nên JSON nạp lại được ngay."],
  sol=('using System.Text.Json;\n\nvar ds = new List<{{R}}> { {{recsC}} };\nstring path = "{{file}}";\nFile.WriteAllText(path, JsonSerializer.Serialize(ds));\nConsole.WriteLine($"Da luu {path}");\nvar moi = JsonSerializer.Deserialize<List<{{R}}>>(File.ReadAllText(path))!;\n'
       'Console.WriteLine($"Nap lai: {moi.Count} muc");\nConsole.WriteLine($"Cu nhat: {moi.OrderBy(x => x.Nam).First()}");\n\nrecord {{R}}(string Ten, string {{A}}, int Nam);'),
  derive=lambda r: (lambda b: dict(R=r["C"] + "Rec", file=r["C"].lower() + "-r16c7.json", recsC=", ".join(f'new {r["C"]}Rec("{a}", "{bb}", {c})' for a, bb, c in r["L"]),
                                   oldest=f'{r["C"]}Rec {{ Ten = {b[0]}, {r["A"]} = {b[1]}, Nam = {b[2]} }}'))(sorted(r["L"], key=lambda t: t[2])[0]),
  rows=LR[:7])

# boi canh co so dong thay doi
import lib
from collections import OrderedDict
for t in lib.TEMPLATES:
    if t["id"] == "r16a.4":
        t["expect"] = "{{verb}} 1/3\n{{verb}} 2/3\n{{verb}} 3/3\n{{done}}"
        t["rows"] = [dict(what=w, fn=f, verb=v, done=d, n="3") for w, f, v, d in [
            ("Tải bài học", "TaiBaiAsync", "Da tai", "Tai xong"), ("Sao lưu ảnh", "SaoLuuAsync", "Sao luu", "Sao luu hoan tat"), ("Gửi hóa đơn", "GuiHoaDonAsync", "Gui", "Da gui het"),
            ("Cài đặt", "CaiDatAsync", "Cai dat buoc", "Cai dat xong"), ("Quét virus", "QuetAsync", "Quet", "Khong co virus"), ("Đồng bộ", "DongBoAsync", "Dong bo", "Da dong bo"), ("Xuất báo cáo", "XuatAsync", "Xuat trang", "Xuat xong")]]
    if t["id"] == "r16b.5":
        t["expect"] = "Con: {{x1}}\n{{a1}}Con: {{x2}}\n{{alert}}"
        t["expect"] = "Con: {{x1}}\nCon: {{x2}}\n{{alert}}"
        t["derive"] = lambda r: dict(x1=int(r["s"]) - int(r["a"]), x2=int(r["s"]) - int(r["a"]) - int(r["b"]))
        t["rows"] = [dict(what=w, C=C, f=f, s=s, ev=e, m=m, t=th, alert=al, a=a, b=b) for w, C, f, s, e, m, th, al, a, b in [
            ("kho hàng", "Kho", "ton", "50", "SapHet", "Xuat", "10", "Canh bao: sap het hang", "25", "18"), ("pin", "Pin", "phanTram", "60", "PinYeu", "Dung", "15", "Pin yeu, hay sac", "30", "20"),
            ("ví", "Vi", "soDu", "500", "SapHetTien", "Chi", "100", "So du thap!", "250", "180"), ("bình xăng", "BinhXang", "lit", "40", "SapHetXang", "Chay", "5", "Do xang ngay", "20", "16"),
            ("gói data", "GoiData", "mb", "2000", "SapHetData", "DungData", "200", "Sap het data", "1200", "700"), ("vé sự kiện", "SuKien", "veCon", "100", "SapHetVe", "Ban", "10", "Chi con it ve!", "60", "35"),
            ("hộp mực in", "MucIn", "phanTram", "45", "SapHetMuc", "In", "10", "Thay muc in", "20", "18")]]
    if t["id"] == "r16b.7":
        t["expect"] = "{{mm}}\n{{mm}}\n{{mm}}\nSu kien xay ra: 3 lan"
        t["rows"] = [dict(r, n="3") for r in DR16[:7]]
    if t["id"] == "r16c.1":
        def c1(r):
            hits = [f"{a} - {b} ({c})" for a, b, c in r["L"] if r["q"].lower() in a.lower()]
            return dict(o1=hits[0] if hits else "Khong tim thay", o2=hits[1] if len(hits) > 1 else "")
        t["expect"] = "Tu khoa: [[{{q}}]]\n{{o1}}\n{{o2}}"
        t["derive"] = c1
        rows = [dict(r, q=q) for r, q in zip(LR, ["DE", "LAT MAT", "lego", "o", "es", "clean", "AN"])]
        # chi giu boi canh co dung 2 ket qua
        t["rows"] = [r for r in rows if sum(1 for a, b, c in r["L"] if r["q"].lower() in a.lower()) == 2]
    if t["id"] == "r16c.5":
        t["expect"] = "{{l1}}\n{{l2}}\n{{l3}}\n{{l4}}\n{{l5}}"
    if t["id"] == "r16c.6":
        def c6(r):
            g = OrderedDict()
            for a, b, c in r["L"]: g.setdefault(b, []).append(a)
            order = sorted(g, key=lambda k: (-len(g[k]), k))
            return dict(**{f"l{i + 1}": f"{k}: {len(g[k])} ({', '.join(g[k])})" for i, k in enumerate(order)})
        t["derive"] = c6
        t["expect"] = "{{l1}}\n{{l2}}\n{{l3}}"
        t["rows"] = [r for r in LR if len({b for a, b, c in r["L"]}) == 3]

# ============ Tong hop Level 16 ============
T("r16x.1", "code", "t13d+t14b+t16a+t16b+t16c", "Tổng hợp cuối khóa · Hệ thống {{what}}", 3,
  task=("Ghép toàn bộ: hệ thống {{what}}.\n- `class ThuVien` giữ `List<{{C}}>`, có `public event Action<string>? DaMuon;` phát khi mượn thành công.\n"
        "- `public async Task<string> MuonAsync(string ten)` chờ `Task.Delay(20)` (giả lập gọi máy chủ), trả thông báo như bài mượn/trả.\n- Lưu danh sách các mục đang mượn ra `{{file}}` bằng JSON (chỉ lưu `Ten`).\n"
        "Kịch bản: đăng ký event in `[Log] <ten>`; mượn `{{a}}`, `{{a}}`, `{{z}}`, `{{b}}`; lưu file; đọc lại và in số mục đang mượn.\n```text\n{{table}}\n```"),
  expect="[Log] {{a}}\nDa muon {{a}}\n{{a}} da co nguoi muon\nKhong co {{z}}\n[Log] {{b}}\nDa muon {{b}}\nDang muon (tu file): 2",
  hints=["Phát event **trước** khi trả thông báo thành công nên dòng `[Log]` in trước.", "Lưu: `JsonSerializer.Serialize(ds.Where(x => x.DangMuon).Select(x => x.Ten))`, nạp lại thành `List<string>`."],
  sol=('using System.Text.Json;\n\nvar tv = new ThuVien(new List<{{C}}> { {{newsC}} });\ntv.DaMuon += ten => Console.WriteLine($"[Log] {ten}");\nforeach (string ten in new[] { "{{a}}", "{{a}}", "{{z}}", "{{b}}" })\n{\n    Console.WriteLine(await tv.MuonAsync(ten));\n}\n'
       'File.WriteAllText("{{file}}", JsonSerializer.Serialize(tv.DanhSach.Where(x => x.DangMuon).Select(x => x.Ten)));\nvar dangMuon = JsonSerializer.Deserialize<List<string>>(File.ReadAllText("{{file}}"))!;\nConsole.WriteLine($"Dang muon (tu file): {dangMuon.Count}");\n\n'
       'class ThuVien\n{\n    public List<{{C}}> DanhSach { get; }\n    public event Action<string>? DaMuon;\n    public ThuVien(List<{{C}}> ds) { DanhSach = ds; }\n\n    public async Task<string> MuonAsync(string ten)\n    {\n        await Task.Delay(20);\n        var s = DanhSach.FirstOrDefault(x => x.Ten == ten);\n'
       '        if (s == null) return $"Khong co {ten}";\n        if (s.DangMuon) return $"{ten} da co nguoi muon";\n        s.DangMuon = true;\n        DaMuon?.Invoke(ten);\n        return $"Da muon {ten}";\n    }\n}\n\n' + BOOK),
  derive=lambda r: dict(a=r["L"][1][0], b=r["L"][3][0], file=r["C"].lower() + "-x16.json"),
  rows=[dict(r, z=z) for r, z in zip(LR[:7], ["Atomic Habits", "Lat Mat 8", "Lego Star Wars", "May han", "Elden Ring", "Head First", "Saxophone"])])
