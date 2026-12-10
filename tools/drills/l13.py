"""Level 13 - Exception va file: t13a (try/catch/finally), t13b (throw, loi rieng), t13c (file van ban), t13d (JSON)"""
from lib import T
import json

def isint(s):
    try: int(s); return True
    except ValueError: return False

I32 = 2**31

# ============ t13a ============
T("r13a.1", "code", "t13a", "Bắt lỗi nhập sai: {{what}}", 1,
  task="Hỏi {{what}} và đổi bằng `int.Parse`. Bọc trong `try` / `catch (FormatException)`: hợp lệ thì in `{{ok}} <số>`, sai thì in `Vui long nhap so`. Có `finally` in `Ket thuc`.",
  expect="{{p}}: [[{{t}}]]\n{{res}}\nKet thuc",
  hints=["`try { int n = int.Parse(Console.ReadLine()); Console.WriteLine(...); } catch (FormatException) { ... } finally { ... }`"],
  sol='Console.Write("{{p}}: ");\ntry\n{\n    int n = int.Parse(Console.ReadLine());\n    Console.WriteLine($"{{ok}} {n}");\n}\ncatch (FormatException)\n{\n    Console.WriteLine("Vui long nhap so");\n}\nfinally\n{\n    Console.WriteLine("Ket thuc");\n}',
  derive=lambda r: dict(res=f'{r["ok"]} {int(r["t"])}' if isint(r["t"]) else "Vui long nhap so"),
  rows=[dict(what=w, p=p, ok=o, t=t) for w, p, o, t in [
    ("số vé", "So ve", "Da dat", "3"), ("tuổi", "Tuoi", "Tuoi cua ban:", "hai muoi"), ("số lượng", "So luong", "So luong:", "12"), ("số phòng", "So phong", "Phong", "P12"),
    ("số km", "So km", "Quang duong:", "42"), ("mã PIN", "Ma PIN", "PIN hop le:", "12a4"), ("số người", "So nguoi", "Ban cho", "6"), ("năm", "Nam", "Nam", "2026")]])

T("r13a.2", "code", "t13a", "Bắt lỗi chia cho 0: {{what}}", 1,
  task="{{what}}: hỏi `{{p1}}` và `{{p2}}` (số nguyên), in kết quả chia nguyên. Bắt `DivideByZeroException` để in `Khong the chia cho 0`.",
  expect="{{p1}}: [[{{a}}]]\n{{p2}}: [[{{b}}]]\n{{res}}",
  hints=["Chỉ phép chia **số nguyên** cho 0 mới ném `DivideByZeroException`."],
  sol='Console.Write("{{p1}}: ");\nint a = int.Parse(Console.ReadLine());\nConsole.Write("{{p2}}: ");\nint b = int.Parse(Console.ReadLine());\ntry\n{\n    Console.WriteLine($"{{label}}: {a / b}");\n}\ncatch (DivideByZeroException)\n{\n    Console.WriteLine("Khong the chia cho 0");\n}',
  derive=lambda r: dict(res=f'{r["label"]}: {int(r["a"]) // int(r["b"])}' if int(r["b"]) != 0 else "Khong the chia cho 0"),
  rows=[dict(what=w, p1=p1, p2=p2, label=l, a=a, b=b) for w, p1, p2, l, a, b in [
    ("Chia kẹo", "So keo", "So be", "Moi be", "47", "6"), ("Chia tiền", "Tong tien", "So nguoi", "Moi nguoi", "900000", "0"), ("Chia nhóm", "Hoc vien", "So nhom", "Moi nhom", "30", "4"),
    ("Tốc độ", "Quang duong", "So gio", "Km/gio", "240", "0"), ("Chia trang", "So trang", "So ngay", "Trang/ngay", "320", "7"), ("Chia thùng", "So lon", "Lon/thung", "So thung", "250", "24"),
    ("Chia ca", "So gio", "So nguoi", "Gio/nguoi", "48", "0")]])

T("r13a.3", "code", "t13a", "Bắt lỗi vượt chỉ số: {{what}}", 1,
  task="Mảng {{what}}: `string[] ds = { {{arrC}} };`. Hỏi số thứ tự (đếm từ 1), in phần tử đó. Bắt `IndexOutOfRangeException` để in `Chi co {{n}} muc`.",
  expect="So thu tu: [[{{i}}]]\n{{res}}",
  hints=["Chỉ số mảng = số thứ tự − 1."],
  sol='string[] ds = { {{arrC}} };\nConsole.Write("So thu tu: ");\nint i = int.Parse(Console.ReadLine());\ntry\n{\n    Console.WriteLine(ds[i - 1]);\n}\ncatch (IndexOutOfRangeException)\n{\n    Console.WriteLine($"Chi co {ds.Length} muc");\n}',
  derive=lambda r: (lambda a: dict(arrC=", ".join(f'"{x}"' for x in a), n=len(a), res=a[int(r["i"]) - 1] if 1 <= int(r["i"]) <= len(a) else f"Chi co {len(a)} muc"))([x.strip() for x in r["arr"].split(",")]),
  rows=[dict(what=w, arr=a, i=i) for w, a, i in [
    ("món ăn", "Pho, Bun cha, Com tam", "2"), ("phòng họp", "Phong A, Phong B", "5"), ("bài hát", "Bai 1, Bai 2, Bai 3, Bai 4", "4"), ("ngày trong tuần", "Thu 2, Thu 3, Thu 4, Thu 5, Thu 6", "0"),
    ("nhân viên trực", "Lan, Minh, Hoa", "3"), ("mã giảm giá", "SALE10, FREESHIP", "7"), ("tầng", "Tang 1, Tang 2, Tang 3", "1")]])

T("r13a.4", "code", "t13a", "Nhiều catch: {{what}}", 2,
  task="{{what}}: hỏi số {{u}}, in `{{total}} / số đó` (chia nguyên). Viết **hai `catch`**: `FormatException` in `Khong phai so`, `DivideByZeroException` in `So {{u}} phai khac 0`.",
  expect="So {{u}}: [[{{t}}]]\n{{res}}",
  hints=["Lỗi nào xảy ra trước thì `catch` tương ứng chạy; các dòng sau trong `try` bị bỏ qua."],
  sol='Console.Write("So {{u}}: ");\ntry\n{\n    int n = int.Parse(Console.ReadLine());\n    Console.WriteLine($"Moi {{u}}: {{{total}} / n}");\n}\ncatch (FormatException)\n{\n    Console.WriteLine("Khong phai so");\n}\ncatch (DivideByZeroException)\n{\n    Console.WriteLine("So {{u}} phai khac 0");\n}',
  derive=lambda r: dict(res="Khong phai so" if not isint(r["t"]) else f'So {r["u"]} phai khac 0' if int(r["t"]) == 0 else f'Moi {r["u"]}: {int(r["total"]) // int(r["t"])}'),
  rows=[dict(what=w, u=u, total=tt, t=t) for w, u, tt, t in [
    ("Chia 100 cái bánh", "nguoi", "100", "8"), ("Chia 1000 nghìn tiền thưởng", "nguoi", "1000", "0"), ("Chia 60 phút", "bai", "60", "muoi"), ("Chia 365 ngày", "ky", "365", "4"),
    ("Chia 500 trang", "chuong", "500", "0"), ("Chia 48 lon", "thung", "48", "6x"), ("Chia 240 km", "chang", "240", "3")]])

T("r13a.5", "code", "t13a", "Hỏi lại đến khi đúng: {{what}}", 2,
  task="Dùng `while (true)` hỏi {{what}}; mỗi lần đổi bằng `int.Parse` trong `try`, nhập sai (`FormatException`) thì in `Sai, nhap lai` và hỏi tiếp, đúng thì `break`. In giá trị cuối.",
  expect="{{p}}: [[{{a}}]]\nSai, nhap lai\n{{p}}: [[{{b}}]]\nSai, nhap lai\n{{p}}: [[{{c}}]]\nDa nhan: {{c}}",
  hints=["Khai báo biến ngoài vòng lặp: `int n; while (true) { try { n = ...; break; } catch (FormatException) { ... } }`"],
  sol='int n;\nwhile (true)\n{\n    Console.Write("{{p}}: ");\n    try\n    {\n        n = int.Parse(Console.ReadLine());\n        break;\n    }\n    catch (FormatException)\n    {\n        Console.WriteLine("Sai, nhap lai");\n    }\n}\nConsole.WriteLine($"Da nhan: {n}");',
  rows=[dict(what=w, p=p, a=a, b=b, c=c) for w, p, a, b, c in [
    ("số lượng", "So luong", "mot", "1.5", "2"), ("tuổi", "Tuoi", "", "abc", "29"), ("số phòng", "So phong", "P101", "101a", "101"), ("năm sinh", "Nam sinh", "chin muoi", "199O", "1990"),
    ("số km", "So km", "5km", "nam", "5"), ("điểm", "Diem", "tam", "8,5", "8"), ("mã số", "Ma so", "A1", "1 2", "12")]])

T("r13a.6", "code", "t13a", "Gọi tên loại lỗi: {{what}}", 2,
  task="Hỏi {{what}} rồi `int.Parse`. Dùng `catch (Exception ex)` và in **tên loại lỗi** bằng `ex.GetType().Name` (thay cho thông báo, vì thông báo đổi theo ngôn ngữ máy). Không lỗi thì in `OK <số>`.",
  expect="{{p}}: [[{{t}}]]\n{{res}}",
  hints=["Số quá lớn so với `int` (hơn 2 147 483 647) ném `OverflowException`."],
  sol='Console.Write("{{p}}: ");\ntry\n{\n    int n = int.Parse(Console.ReadLine());\n    Console.WriteLine($"OK {n}");\n}\ncatch (Exception ex)\n{\n    Console.WriteLine($"Loi: {ex.GetType().Name}");\n}',
  derive=lambda r: dict(res=("OK " + str(int(r["t"])) if -I32 <= int(r["t"]) < I32 else "Loi: OverflowException") if isint(r["t"]) else "Loi: FormatException"),
  rows=[dict(what=w, p=p, t=t) for w, p, t in [
    ("số dư tài khoản", "So du", "99999999999"), ("số lượng", "So luong", "ba"), ("số bước", "So buoc", "12000"), ("dân số", "Dan so", "8100000000"),
    ("số trang", "So trang", "320 trang"), ("năm", "Nam", "2026"), ("mã vạch", "Ma vach", "8934567890123")]])

T("r13a.7", "fix", "t13a", "Sửa catch sai loại: {{what}}", 1,
  task="Chương trình {{what}} vẫn bị dừng (crash) khi người dùng gõ chữ, vì `catch` đang bắt **sai loại lỗi**. Sửa để in đúng thông báo.",
  starter='Console.Write("{{p}}: ");\ntry\n{\n    int n = int.Parse(Console.ReadLine());\n    Console.WriteLine($"Nhan {n}");\n}\ncatch (DivideByZeroException)\n{\n    Console.WriteLine("{{msg}}");\n}',
  expect="{{p}}: [[{{t}}]]\n{{msg}}",
  hints=["`int.Parse` gặp chữ ném lỗi gì? Xem bảng lỗi hay gặp trong bài giảng."],
  sol='Console.Write("{{p}}: ");\ntry\n{\n    int n = int.Parse(Console.ReadLine());\n    Console.WriteLine($"Nhan {n}");\n}\ncatch (FormatException)\n{\n    Console.WriteLine("{{msg}}");\n}',
  rows=[dict(what=w, p=p, t=t, msg=m) for w, p, t, m in [
    ("đặt vé", "So ve", "hai", "So ve phai la so"), ("nhập điểm", "Diem", "A+", "Diem phai la so"), ("nhập tuổi", "Tuoi", "muoi tam", "Tuoi phai la so"),
    ("nhập số phòng", "Phong", "P12", "Chi nhap so phong"), ("nhập số tiền", "So tien", "100k", "Nhap so, khong kem chu"), ("nhập số km", "So km", "10 km", "Bo chu km di"), ("nhập năm", "Nam", "nam nay", "Nam phai la so")]])

# ============ t13b ============
T("r13b.1", "code", "t13b", "Tự ném ArgumentException: {{what}}", 1,
  task="Viết hàm `static void {{fn}}(int x)`: nếu `{{bad}}` thì `throw new ArgumentException(\"{{msg}}\")`, ngược lại in `{{okmsg}} <x>`. Gọi hàm với `{{a}}` rồi `{{b}}`, **mỗi lần một `try`/`catch`** riêng, in `Loi: <ex.Message>`.",
  expect="{{r1}}\n{{r2}}",
  hints=["`catch (ArgumentException ex) { Console.WriteLine($\"Loi: {ex.Message}\"); }`"],
  sol='try { {{fn}}({{a}}); }\ncatch (ArgumentException ex) { Console.WriteLine($"Loi: {ex.Message}"); }\ntry { {{fn}}({{b}}); }\ncatch (ArgumentException ex) { Console.WriteLine($"Loi: {ex.Message}"); }\n\nstatic void {{fn}}(int x)\n{\n    if ({{bad}}) throw new ArgumentException("{{msg}}");\n    Console.WriteLine($"{{okmsg}} {x}");\n}',
  derive=lambda r: {f"r{i}": ("Loi: " + r["msg"]) if eval(r["bad"].replace("||", " or ").replace("&&", " and "), {}, dict(x=int(r[k]))) else f'{r["okmsg"]} {r[k]}' for i, k in ((1, "a"), (2, "b"))},
  rows=[dict(what=w, fn=f, bad=b, msg=m, okmsg=o, a=a, b2=None, b_=None, **{"b": bb}) for w, f, b, m, o, a, bb in [
    ("tuổi", "DatTuoi", "x < 0 || x > 150", "Tuoi khong hop le", "Tuoi:", "25", "-3"), ("điểm", "NhapDiem", "x < 0 || x > 10", "Diem phai tu 0 den 10", "Diem:", "12", "8"),
    ("số lượng", "DatHang", "x <= 0", "So luong phai lon hon 0", "Da dat", "0", "4"), ("tháng", "ChonThang", "x < 1 || x > 12", "Thang tu 1 den 12", "Thang", "13", "7"),
    ("số người", "DatBan", "x > 20", "Toi da 20 nguoi", "Dat ban cho", "6", "35"), ("phần trăm", "GiamGia", "x < 0 || x > 100", "Phan tram tu 0 den 100", "Giam", "15", "150"),
    ("số tầng", "ChonTang", "x < 1 || x > 30", "Toa nha chi co 30 tang", "Len tang", "31", "12"), ("giờ", "DatGio", "x < 8 || x > 22", "Chi nhan tu 8h den 22h", "Hen luc", "9", "23")]])

T("r13b.2", "code", "t13b", "Loại lỗi riêng: {{what}}", 2,
  task=("Tạo `class {{E}} : Exception` (constructor nhận `message` gọi `base(message)`). Class `{{C}}` có `{{f}}` = `{{s}}` và phương thức `{{m}}(int x)`: nếu `x > {{f}}` thì ném `{{E}}` với thông báo `{{msg}}`, ngược lại trừ và in còn lại.\n"
        "Gọi `{{m}}({{a}})` rồi `{{m}}({{b}})` trong một `try`, `catch ({{E}} ex)` in `ex.Message`."),
  expect="Con lai: {{left}}\n{{msg}}",
  hints=["Lỗi ở lần gọi thứ hai làm phần còn lại của `try` bị bỏ qua."],
  sol=('var o = new {{C}}();\ntry\n{\n    o.{{m}}({{a}});\n    o.{{m}}({{b}});\n}\ncatch ({{E}} ex)\n{\n    Console.WriteLine(ex.Message);\n}\n\nclass {{E}} : Exception\n{\n    public {{E}}(string message) : base(message) { }\n}\n\n'
       'class {{C}}\n{\n    private int {{f}} = {{s}};\n    public void {{m}}(int x)\n    {\n        if (x > {{f}}) throw new {{E}}("{{msg}}");\n        {{f}} -= x;\n        Console.WriteLine($"Con lai: {{{f}}}");\n    }\n}'),
  derive=lambda r: dict(left=int(r["s"]) - int(r["a"])),
  rows=[dict(what=w, E=E, C=C, f=f, s=s, m=m, msg=g, a=a, b=b) for w, E, C, f, s, m, g, a, b in [
    ("rút tiền", "KhongDuTienException", "TaiKhoan", "soDu", "500", "Rut", "So du khong du", "300", "400"), ("xuất kho", "HetHangException", "Kho", "ton", "50", "Xuat", "Kho khong du hang", "20", "40"),
    ("đặt chỗ", "HetChoException", "XeKhach", "choTrong", "10", "DatCho", "Xe da het cho", "6", "5"), ("dùng điểm", "KhongDuDiemException", "ViDiem", "diem", "1000", "Doi", "Khong du diem doi qua", "700", "500"),
    ("dùng dung lượng", "HetDungLuongException", "OCung", "conTrong", "256", "Luu", "O cung day", "200", "100"), ("tiêu ngân sách", "VuotNganSachException", "DuAn", "nganSach", "100", "Chi", "Vuot ngan sach", "60", "50"),
    ("mượn sách", "HetSachException", "ThuVien", "soSach", "3", "Muon", "Thu vien het sach", "2", "2")]])

T("r13b.3", "code", "t13b", "Setter ném lỗi: {{what}}", 2,
  task="`class {{C}}` có property `{{P}}` với field riêng; trong `set`, nếu `{{bad}}` thì `throw new ArgumentException(\"{{msg}}\")`. Gán `{{a}}` (hợp lệ) rồi `{{b}}` trong `try`, in giá trị và lỗi. Cuối cùng in giá trị đang lưu.",
  expect="Da gan: {{a}}\nLoi: {{msg}}\nGia tri hien tai: {{a}}",
  hints=["Khi `set` ném lỗi, field không bị đổi nên vẫn giữ giá trị cũ."],
  sol=('var o = new {{C}}();\ntry\n{\n    o.{{P}} = {{a}};\n    Console.WriteLine($"Da gan: {o.{{P}}}");\n    o.{{P}} = {{b}};\n    Console.WriteLine($"Da gan: {o.{{P}}}");\n}\ncatch (ArgumentException ex)\n{\n    Console.WriteLine($"Loi: {ex.Message}");\n}\nConsole.WriteLine($"Gia tri hien tai: {o.{{P}}}");\n\n'
       'class {{C}}\n{\n    private int {{f}};\n    public int {{P}}\n    {\n        get => {{f}};\n        set\n        {\n            if ({{bad}}) throw new ArgumentException("{{msg}}");\n            {{f}} = value;\n        }\n    }\n}'),
  rows=[dict(what=w, C=C, P=P, f=f, bad=b, msg=m, a=a, b=bb) for w, C, P, f, b, m, a, bb in [
    ("giá sản phẩm", "SanPham", "Gia", "gia", "value < 0", "Gia khong the am", "150000", "-5000"), ("tuổi học viên", "HocVien", "Tuoi", "tuoi", "value < 6 || value > 99", "Tuoi khong hop le", "25", "3"),
    ("nhiệt độ tủ lạnh", "TuLanh", "NhietDo", "nhietDo", "value > 10", "Qua nong cho tu lanh", "4", "15"), ("số ghế", "PhongChieu", "SoGhe", "soGhe", "value <= 0", "So ghe phai duong", "120", "0"),
    ("điểm số", "BaiThi", "Diem", "diem", "value > 100", "Diem toi da la 100", "95", "105"), ("số trang", "Sach", "SoTrang", "soTrang", "value < 1", "Sach phai co it nhat 1 trang", "320", "-1"),
    ("tốc độ", "Xe", "TocDo", "tocDo", "value > 120", "Vuot toc do toi da", "80", "150")]])

T("r13b.4", "code", "t13b", "Bắt lỗi từng mục rồi làm tiếp: {{what}}", 2,
  task="Danh sách {{what}}: `{ {{arr}} }`. Hàm `static int {{fn}}(int x)` ném `ArgumentException(\"{{msg}}\")` khi `{{bad}}`, ngược lại trả `{{expr}}`. Duyệt mảng, **mỗi phần tử một `try`**: in kết quả hoặc `Bo qua <x>: <thông báo>`. Cuối cùng in tổng các kết quả hợp lệ.",
  expect="{{lines}}",
  hints=["Đặt `try`/`catch` **bên trong** `foreach` để lỗi một mục không dừng cả vòng lặp."],
  sol='int[] a = { {{arr}} };\nint tong = 0;\nforeach (int x in a)\n{\n    try\n    {\n        int kq = {{fn}}(x);\n        Console.WriteLine($"{x} -> {kq}");\n        tong += kq;\n    }\n    catch (ArgumentException ex)\n    {\n        Console.WriteLine($"Bo qua {x}: {ex.Message}");\n    }\n}\nConsole.WriteLine($"Tong: {tong}");\n\nstatic int {{fn}}(int x)\n{\n    if ({{bad}}) throw new ArgumentException("{{msg}}");\n    return {{expr}};\n}',
  derive=None, rows=[])

T("r13b.5", "code", "t13b", "Thứ tự catch cụ thể trước: {{what}}", 2,
  task=("Tạo `class {{E}} : Exception`. Hàm `static void KiemTra(int x)`: `x < 0` → ném `ArgumentException(\"So am\")`; `x > {{lim}}` → ném `{{E}}(\"{{msg}}\")`; còn lại in `Hop le: <x>`. "
        "Gọi với `{{a}}`, `{{b}}`, `{{c}}` (mỗi lần một `try`), có `catch ({{E}} ex)` in `[{{tag}}] <Message>` **đặt trước** `catch (Exception ex)` in `[Khac] <Message>`."),
  expect="{{r1}}\n{{r2}}\n{{r3}}",
  hints=["`catch` được xét từ trên xuống: loại lỗi cụ thể phải đứng trước `Exception`."],
  sol=('int[] ds = { {{a}}, {{b}}, {{c}} };\nforeach (int x in ds)\n{\n    try\n    {\n        KiemTra(x);\n    }\n    catch ({{E}} ex)\n    {\n        Console.WriteLine($"[{{tag}}] {ex.Message}");\n    }\n    catch (Exception ex)\n    {\n        Console.WriteLine($"[Khac] {ex.Message}");\n    }\n}\n\n'
       'static void KiemTra(int x)\n{\n    if (x < 0) throw new ArgumentException("So am");\n    if (x > {{lim}}) throw new {{E}}("{{msg}}");\n    Console.WriteLine($"Hop le: {x}");\n}\n\nclass {{E}} : Exception\n{\n    public {{E}}(string message) : base(message) { }\n}'),
  derive=lambda r: {f"r{i}": ("[Khac] So am" if int(r[k]) < 0 else f'[{r["tag"]}] {r["msg"]}' if int(r[k]) > int(r["lim"]) else f"Hop le: {r[k]}") for i, k in ((1, "a"), (2, "b"), (3, "c"))},
  rows=[dict(what=w, E=E, lim=l, msg=m, tag=t, a=a, b=b, c=c) for w, E, l, m, t, a, b, c in [
    ("cân nặng hành lý", "QuaTaiException", "23", "Vuot 23kg", "Qua tai", "20", "30", "-1"), ("tốc độ", "VuotTocException", "60", "Qua 60 km/h", "Vuot toc", "75", "-5", "50"),
    ("số khách", "QuaDongException", "40", "Qua suc chua", "Qua dong", "-2", "35", "41"), ("nhiệt độ", "QuaNongException", "38", "Sot cao", "Canh bao", "37", "39", "-10"),
    ("số tiền rút", "VuotHanMucException", "5000", "Vuot han muc ngay", "Han muc", "6000", "2000", "-100"), ("dung lượng file (MB)", "FileQuaLonException", "25", "File qua 25MB", "Qua lon", "10", "-3", "40"),
    ("số giờ làm", "LamQuaGioException", "12", "Lam qua 12 gio", "Qua gio", "13", "8", "-1")]])

T("r13b.6", "fix", "t13b", "Sửa class lỗi chưa kế thừa: {{what}}", 1,
  task="Class `{{E}}` dùng để báo lỗi {{what}} nhưng chương trình không biên dịch: `throw` chỉ dùng được với kiểu kế thừa `Exception`. Sửa class lỗi (thêm kế thừa và constructor nhận thông báo).",
  starter='try\n{\n    throw new {{E}}("{{msg}}");\n}\ncatch ({{E}} ex)\n{\n    Console.WriteLine($"Bat duoc: {ex.Message}");\n}\n\nclass {{E}}\n{\n}',
  expect="Bat duoc: {{msg}}",
  hints=["`class {{E}} : Exception { public {{E}}(string message) : base(message) { } }`"],
  sol='try\n{\n    throw new {{E}}("{{msg}}");\n}\ncatch ({{E}} ex)\n{\n    Console.WriteLine($"Bat duoc: {ex.Message}");\n}\n\nclass {{E}} : Exception\n{\n    public {{E}}(string message) : base(message) { }\n}',
  rows=[dict(what=w, E=E, msg=m) for w, E, m in [
    ("hết vé", "HetVeException", "Suat chieu da het ve"), ("sai mật khẩu", "SaiMatKhauException", "Mat khau khong dung"), ("quá hạn", "QuaHanException", "Sach da qua han tra"),
    ("trùng email", "TrungEmailException", "Email da duoc dang ky"), ("hết pin", "HetPinException", "Pin duoi 5%"), ("sai định dạng", "SaiDinhDangException", "File phai la .csv"),
    ("không tìm thấy", "KhongTimThayException", "Khong co don hang DH999")]])

T("r13b.7", "code", "t13b", "Kiểm tra chuỗi rỗng: {{what}}", 1,
  task="Hỏi {{what}}. Hàm `static string ChuanHoa(string s)`: nếu `string.IsNullOrWhiteSpace(s)` thì ném `ArgumentException(\"{{msg}}\")`, ngược lại trả `s.Trim().ToUpper()`. Bắt lỗi và in.",
  expect="{{p}}: [[{{t}}]]\n{{res}}",
  hints=["`string.IsNullOrWhiteSpace` đúng với chuỗi rỗng hoặc chỉ có khoảng trắng."],
  sol='Console.Write("{{p}}: ");\ntry\n{\n    Console.WriteLine($"Ket qua: {ChuanHoa(Console.ReadLine())}");\n}\ncatch (ArgumentException ex)\n{\n    Console.WriteLine($"Loi: {ex.Message}");\n}\n\nstatic string ChuanHoa(string s)\n{\n    if (string.IsNullOrWhiteSpace(s)) throw new ArgumentException("{{msg}}");\n    return s.Trim().ToUpper();\n}',
  derive=lambda r: dict(res=f'Ket qua: {r["t"].strip().upper()}' if r["t"].strip() else f'Loi: {r["msg"]}'),
  flags="nopaste",
  rows=[dict(what=w, p=p, msg=m, t=t) for w, p, m, t in [
    ("tên đăng nhập", "Ten dang nhap", "Chua nhap ten", "andrew"), ("mã giảm giá", "Ma", "Ma khong duoc de trong", ""), ("tên thành phố", "Thanh pho", "Hay nhap thanh pho", "  da lat "),
    ("họ tên", "Ho ten", "Ho ten trong", "   "), ("biển số", "Bien so", "Thieu bien so", "59x1-23456"), ("tên sản phẩm", "San pham", "Ten san pham trong", ""), ("email", "Email", "Email trong", "lan@mail.com")]])

# ============ t13c ============
T("r13c.1", "code", "t13c", "Ghi rồi đọc file: {{what}}", 1,
  task="Ghi {{what}} ra file `{{file}}` bằng `File.WriteAllLines` (mảng `{ {{arrC}} }`), rồi đọc lại bằng `File.ReadAllLines`, in số dòng và từng dòng có số thứ tự.",
  expect="Co {{n}} dong\n{{lines}}",
  hints=["`string[] doc = File.ReadAllLines(\"{{file}}\");` rồi `for` với chỉ số."],
  sol='string[] ds = { {{arrC}} };\nFile.WriteAllLines("{{file}}", ds);\nstring[] doc = File.ReadAllLines("{{file}}");\nConsole.WriteLine($"Co {doc.Length} dong");\nfor (int i = 0; i < doc.Length; i++)\n{\n    Console.WriteLine($"{i + 1}. {doc[i]}");\n}',
  derive=None, rows=[])

T("r13c.2", "code", "t13c", "Nhật ký ghi thêm: {{what}}", 1,
  task="Tạo file nhật ký {{what}} `{{file}}`: `WriteAllText` dòng tiêu đề `{{head}}\\n`, rồi `AppendAllText` thêm 3 dòng `{{a}}`, `{{b}}`, `{{c}}` (mỗi dòng có `\\n`). Đọc cả file bằng `ReadAllText` và in ra (dùng `Console.Write`).",
  expect="{{head}}\n{{a}}\n{{b}}\n{{c}}",
  hints=["`WriteAllText` ghi đè (xóa nội dung cũ), `AppendAllText` ghi nối vào cuối."],
  sol='string path = "{{file}}";\nFile.WriteAllText(path, "{{head}}\\n");\nFile.AppendAllText(path, "{{a}}\\n");\nFile.AppendAllText(path, "{{b}}\\n");\nFile.AppendAllText(path, "{{c}}\\n");\nConsole.Write(File.ReadAllText(path));',
  rows=[dict(what=w, file=f, head=h, a=a, b=b, c=c) for w, f, h, a, b, c in [
    ("tập luyện", "tap-luyen.txt", "NHAT KY TAP", "T2: chay 5km", "T4: gym 1 gio", "T6: boi 30 phut"), ("chi tiêu", "chi-tieu.txt", "CHI TIEU THANG 12", "An sang 35k", "Xang 80k", "Sach 150k"),
    ("học C#", "hoc-csharp.txt", "TIEN DO HOC", "Xong bai 1.1", "Xong bai 1.2", "Lam 3 bai luyen"), ("lỗi hệ thống", "loi.log", "LOG LOI", "08:01 Mat ket noi", "08:05 Ket noi lai", "09:30 Het bo nho"),
    ("cuộc họp", "hop.txt", "BIEN BAN HOP", "Chot ngan sach", "Giao viec cho Lan", "Hop lai thu 6"), ("đọc sách", "doc-sach.txt", "SACH DA DOC", "Sapiens", "Deep Work", "Atomic Habits"),
    ("bán hàng", "ban-hang.txt", "DON TRONG NGAY", "DH01 - 250k", "DH02 - 99k", "DH03 - 1.2tr")]])

T("r13c.3", "code", "t13c", "Kiểm tra file tồn tại: {{what}}", 1,
  task="Với file {{what}} `{{file}}`: in `File.Exists` (chưa có), ghi nội dung `{{content}}` bằng `WriteAllText`, in `File.Exists` lần nữa, rồi đọc và in nội dung.",
  expect="Truoc: False\nSau: True\nNoi dung: {{content}}",
  hints=["Tên file trong bài là duy nhất nên lần đầu chạy chắc chắn chưa có. (Chạy lần 2 thì dòng đầu sẽ là True.)"],
  sol='string path = "{{file}}";\nConsole.WriteLine($"Truoc: {File.Exists(path)}");\nFile.WriteAllText(path, "{{content}}");\nConsole.WriteLine($"Sau: {File.Exists(path)}");\nConsole.WriteLine($"Noi dung: {File.ReadAllText(path)}");',
  flags="nopaste",
  rows=[dict(what=w, file=f, content=c) for w, f, c in [
    ("cài đặt", "cai-dat-r13c3a.txt", "theme=dark"), ("điểm cao", "diem-cao-r13c3b.txt", "9800"), ("ghi chú", "ghi-chu-r13c3c.txt", "Mua sua"), ("phiên bản", "version-r13c3d.txt", "2.1.0"),
    ("người dùng cuối", "user-r13c3e.txt", "andrew"), ("ngày sao lưu", "backup-r13c3f.txt", "2026-12-11"), ("ngôn ngữ", "lang-r13c3g.txt", "vi")]])

T("r13c.4", "code", "t13c", "Cộng số trong file: {{what}}", 2,
  task="Ghi {{what}} `{ {{arr}} }` ra file `{{file}}` (mỗi số một dòng, dùng `WriteAllLines` với mảng chuỗi). Đọc lại, đổi từng dòng sang `int` và in tổng, lớn nhất.",
  expect="So dong: {{n}}\nTong: {{s}}\nLon nhat: {{mx}}",
  hints=["Mảng chuỗi: `string[] ds = { \"12\", \"7\", ... };` — đọc lại rồi `int.Parse(dong)`."],
  sol='string[] ds = { {{arrC}} };\nFile.WriteAllLines("{{file}}", ds);\nint tong = 0, max = int.MinValue;\nstring[] dong = File.ReadAllLines("{{file}}");\nforeach (string d in dong)\n{\n    int x = int.Parse(d);\n    tong += x;\n    if (x > max) max = x;\n}\nConsole.WriteLine($"So dong: {dong.Length}");\nConsole.WriteLine($"Tong: {tong}");\nConsole.WriteLine($"Lon nhat: {max}");',
  derive=lambda r: (lambda a: dict(arrC=", ".join(f'"{x}"' for x in a), n=len(a), s=sum(a), mx=max(a)))([int(x) for x in r["arr"].split(",")]),
  rows=[dict(what=w, file=f, arr=a) for w, f, a in [
    ("số bước 5 ngày", "buoc.txt", "8200, 10500, 6300, 12000, 9100"), ("doanh thu 4 tuần", "doanh-thu.txt", "320, 410, 285, 505"), ("điểm 6 bài", "diem.txt", "7, 9, 6, 8, 10, 8"),
    ("số khách 7 ngày", "khach.txt", "120, 95, 143, 110, 87, 160, 152"), ("chi phí 3 tháng", "chi-phi.txt", "4500, 5200, 4800"), ("lượt xem 5 video", "luot-xem.txt", "1500, 3200, 980, 2750, 4100"),
    ("km chạy 4 buổi", "km.txt", "5, 8, 6, 10")]])

T("r13c.5", "code", "t13c", "Đọc file CSV: {{what}}", 2,
  task="Ghi file `{{file}}` gồm 3 dòng CSV `ten,so` ({{data_t}}). Đọc lại, `Split(',')` mỗi dòng, in `<ten>: <so>` căn trái 10 ký tự cho tên (`{ten,-10}`), rồi in trung bình (1 chữ số lẻ, `:F1`).",
  expect="{{l1}}\n{{l2}}\n{{l3}}\nTrung binh: {{avg}}",
  hints=["`string[] p = dong.Split(',');` → `p[0]` là tên, `int.Parse(p[1])` là số."],
  sol='string[] ds = { {{dataC}} };\nFile.WriteAllLines("{{file}}", ds);\nint tong = 0;\nstring[] dong = File.ReadAllLines("{{file}}");\nforeach (string d in dong)\n{\n    string[] p = d.Split(\',\');\n    string ten = p[0];\n    int so = int.Parse(p[1]);\n    Console.WriteLine($"{ten,-10}: {so}");\n    tong += so;\n}\nConsole.WriteLine($"Trung binh: {(double)tong / dong.Length:F1}");',
  derive=lambda r: (lambda items: dict(dataC=", ".join(f'"{n},{v}"' for n, v in items), data_t=", ".join(f"{n},{v}" for n, v in items),
                                       l1=f"{items[0][0]:<10}: {items[0][1]}", l2=f"{items[1][0]:<10}: {items[1][1]}", l3=f"{items[2][0]:<10}: {items[2][1]}", avg=f"{sum(v for _, v in items) / 3:.1f}"))(
      [(x.split(":")[0], int(x.split(":")[1])) for x in r["data"].split(";")]),
  rows=[dict(what=w, file=f, data=d) for w, f, d in [
    ("điểm", "diem.csv", "An:78;Binh:92;Chi:85"), ("doanh số", "doanh-so.csv", "Lan:120;Minh:95;Tuan:140"), ("cân nặng", "can-nang.csv", "Mochi:4;Lu:12;Mun:5"),
    ("số giờ học", "gio-hoc.csv", "Thu 2:2;Thu 4:3;Thu 6:1"), ("tồn kho", "ton-kho.csv", "But:120;Vo:45;Thuoc:8"), ("lượt tải", "tai.csv", "GhiChu:540;LichHoc:312;ChiTieu:18"),
    ("tuổi", "tuoi.csv", "Bo:56;Me:53;Em:21")]])

T("r13c.6", "code", "t13c", "Lọc dòng trong file log: {{what}}", 2,
  task="Ghi file log {{what}} `{{file}}` gồm các dòng `{ {{arr}} }`. Đọc lại và in những dòng có chứa `{{kw}}` (`Contains`), cuối cùng in số dòng tìm thấy.",
  expect="{{found}}\nTim thay: {{n}}",
  hints=["`foreach (string d in File.ReadAllLines(...)) if (d.Contains(\"{{kw}}\")) { ... }`"],
  sol='string[] ds = { {{arrC}} };\nFile.WriteAllLines("{{file}}", ds);\nint dem = 0;\nforeach (string d in File.ReadAllLines("{{file}}"))\n{\n    if (d.Contains("{{kw}}"))\n    {\n        Console.WriteLine(d);\n        dem++;\n    }\n}\nConsole.WriteLine($"Tim thay: {dem}");',
  derive=None, rows=[])

T("r13c.7", "code", "t13c", "Bắt lỗi file không tồn tại: {{what}}", 1,
  task="Thử đọc file {{what}} `{{file}}` (không có sẵn) bằng `File.ReadAllText` trong `try`. Bắt `FileNotFoundException` và in `Chua co file {{file}}, tao moi`; sau đó tạo file với nội dung `{{content}}` và in nội dung đọc lại.",
  expect="Chua co file {{file}}, tao moi\nNoi dung: {{content}}",
  hints=["`FileNotFoundException` nằm trong `System.IO` (đã có sẵn trong project console)."],
  sol='string path = "{{file}}";\ntry\n{\n    Console.WriteLine(File.ReadAllText(path));\n}\ncatch (FileNotFoundException)\n{\n    Console.WriteLine($"Chua co file {path}, tao moi");\n    File.WriteAllText(path, "{{content}}");\n}\nConsole.WriteLine($"Noi dung: {File.ReadAllText(path)}");',
  flags="nopaste",
  rows=[dict(what=w, file=f, content=c) for w, f, c in [
    ("cấu hình", "config-r13c7a.txt", "font=14"), ("điểm cao", "highscore-r13c7b.txt", "0"), ("danh bạ", "danh-ba-r13c7c.txt", "Me: 0901"), ("lịch hẹn", "lich-r13c7d.txt", "Thu 2: nha si"),
    ("giỏ hàng", "gio-r13c7e.txt", "trong"), ("ghi chú", "note-r13c7f.txt", "Hoc LINQ"), ("số lần chạy", "dem-r13c7g.txt", "1")]])

# ============ t13d ============
CLASSES = [
    # what, C, fields[(name,type,v1,v2)], file
    ("danh bạ", "LienHe", [("Ten", "string", "An", "Binh"), ("SoDienThoai", "string", "0901", "0902"), ("Tuoi", "int", "25", "31")], "danh-ba.json"),
    ("sản phẩm", "SanPham", [("Ten", "string", "Ban phim", "Chuot"), ("Gia", "int", "890000", "350000"), ("ConHang", "bool", "true", "false")], "san-pham.json"),
    ("sách", "Sach", [("TenSach", "string", "Sapiens", "Dune"), ("TacGia", "string", "Harari", "Herbert"), ("SoTrang", "int", "512", "412")], "sach.json"),
    ("học viên", "HocVien", [("HoTen", "string", "Mai", "Tuan"), ("Diem", "int", "85", "72"), ("DaTotNghiep", "bool", "false", "true")], "hoc-vien.json"),
    ("phòng", "Phong", [("Ma", "string", "P101", "P205"), ("Tang", "int", "1", "2"), ("CoBanCong", "bool", "true", "false")], "phong.json"),
    ("chuyến bay", "ChuyenBay", [("SoHieu", "string", "VN123", "VJ456"), ("DiemDen", "string", "Ha Noi", "Da Nang"), ("SoGhe", "int", "180", "230")], "chuyen-bay.json"),
    ("công việc", "CongViec", [("TieuDe", "string", "Viet bao cao", "Hoc C#"), ("UuTien", "int", "1", "3"), ("DaXong", "bool", "false", "true")], "cong-viec.json"),
    ("bài hát", "BaiHat", [("Ten", "string", "Bai A", "Bai B"), ("CaSi", "string", "Den", "Hoa Minzy"), ("Giay", "int", "215", "188")], "bai-hat.json"),
]

def lit(t, v): return f'"{v}"' if t == "string" else v
def jv(t, v): return v if t == "string" else (int(v) if t == "int" else v == "true")

def crow(c, k):
    w, C, F, file = c
    obj = {n: jv(t, v1 if k == 1 else v2) for n, t, v1, v2 in F}
    props = "\n".join(f'    public {t} {n} {{ get; set; }}' + (' = "";' if t == "string" else "") for n, t, _, _ in F)
    init = lambda kk: ", ".join(f"{n} = {lit(t, v1 if kk == 1 else v2)}" for n, t, v1, v2 in F)
    return dict(what=w, C=C, file=file, props=props.replace("\n", "¶"), init1=init(1), init2=init(2),
                f1=F[0][0], f2=F[1][0], f3=F[2][0], v11=F[0][2], v21=F[1][2], v31=F[2][2], v12=F[0][3], v22=F[1][3], v32=F[2][3],
                j1=json.dumps(obj, separators=(",", ":")), jind=json.dumps(obj, indent=2),
                jboth=json.dumps([{n: jv(t, v1) for n, t, v1, v2 in F}, {n: jv(t, v2) for n, t, v1, v2 in F}], separators=(",", ":")),
                jesc=json.dumps({n: jv(t, v1) for n, t, v1, v2 in F}, separators=(",", ":")).replace('"', '\\"'),
                V31=str(jv(F[2][1], F[2][2])) if F[2][1] != "bool" else F[2][2].capitalize())
CR = [crow(c, 1) for c in CLASSES]
# gia tri khong duoc chua xuong dong -> props dung ky tu ¶, sau do mo rong trong SOL qua bien rieng tung dong
def props_lines(r):
    return {f"p{i + 1}": line for i, line in enumerate(r["props"].split("¶"))}

PROPS = "    {{p1}}\n    {{p2}}\n    {{p3}}"

T("r13d.1", "code", "t13d", "Đối tượng sang JSON: {{what}}", 1,
  task="`class {{C}}` có 3 property `{{f1}}`, `{{f2}}`, `{{f3}}` (`get; set;`). Tạo đối tượng `{ {{init1}} }`, dùng `JsonSerializer.Serialize` in chuỗi JSON.",
  expect="{{j1}}",
  hints=["Cần `using System.Text.Json;` ở dòng đầu. Thứ tự trong JSON theo thứ tự khai báo property."],
  sol='using System.Text.Json;\n\nvar x = new {{C}} { {{init1}} };\nConsole.WriteLine(JsonSerializer.Serialize(x));\n\nclass {{C}}\n{\n' + PROPS + '\n}',
  derive=lambda r: {k.lstrip(): v.strip() for k, v in props_lines(r).items()},
  rows=CR)

T("r13d.2", "code", "t13d", "JSON sang đối tượng: {{what}}", 2,
  task="Cho chuỗi JSON `{{j1}}`. Dùng `JsonSerializer.Deserialize<{{C}}>` để chuyển thành đối tượng, rồi in từng property trên một dòng `<Ten property>: <giá trị>`.",
  expect="{{f1}}: {{v11}}\n{{f2}}: {{v21}}\n{{f3}}: {{V31}}",
  hints=["Viết chuỗi JSON trong C#: dấu `\"` bên trong phải viết `\\\"`.", "`var x = JsonSerializer.Deserialize<{{C}}>(json);` — dùng `x!.{{f1}}` hoặc `x?.{{f1}}`."],
  sol='using System.Text.Json;\n\nstring json = "{{jesc}}";\nvar x = JsonSerializer.Deserialize<{{C}}>(json)!;\nConsole.WriteLine($"{{f1}}: {x.{{f1}}}");\nConsole.WriteLine($"{{f2}}: {x.{{f2}}}");\nConsole.WriteLine($"{{f3}}: {x.{{f3}}}");\n\nclass {{C}}\n{\n' + PROPS + '\n}',
  derive=lambda r: {k: v.strip() for k, v in props_lines(r).items()},
  rows=CR[:7])

T("r13d.3", "code", "t13d", "Lưu danh sách ra file JSON: {{what}}", 2,
  task="Tạo `List<{{C}}>` gồm 2 {{what}} (`{ {{init1}} }` và `{ {{init2}} }`). Serialize rồi `File.WriteAllText` vào `{{file}}`. Đọc file, Deserialize thành `List<{{C}}>`, in số phần tử và `{{f1}}` của từng phần tử.",
  expect="Da luu {{file}}\nDoc lai: 2 muc\n- {{v11}}\n- {{v12}}",
  hints=["`var ds2 = JsonSerializer.Deserialize<List<{{C}}>>(File.ReadAllText(\"{{file}}\"))!;`"],
  sol=('using System.Text.Json;\n\nvar ds = new List<{{C}}> { new {{C}} { {{init1}} }, new {{C}} { {{init2}} } };\nFile.WriteAllText("{{file}}", JsonSerializer.Serialize(ds));\nConsole.WriteLine("Da luu {{file}}");\n'
       'var ds2 = JsonSerializer.Deserialize<List<{{C}}>>(File.ReadAllText("{{file}}"))!;\nConsole.WriteLine($"Doc lai: {ds2.Count} muc");\nforeach (var x in ds2)\n{\n    Console.WriteLine($"- {x.{{f1}}}");\n}\n\nclass {{C}}\n{\n' + PROPS + '\n}'),
  derive=lambda r: {k: v.strip() for k, v in props_lines(r).items()},
  rows=CR[:7])

T("r13d.4", "code", "t13d", "JSON thụt lề dễ đọc: {{what}}", 1,
  task="Serialize đối tượng {{what}} `{ {{init1}} }` với `new JsonSerializerOptions { WriteIndented = true }` và in ra.",
  expect="{{jind_lines}}",
  hints=["`JsonSerializer.Serialize(x, new JsonSerializerOptions { WriteIndented = true })`"],
  sol='using System.Text.Json;\n\nvar x = new {{C}} { {{init1}} };\nvar opt = new JsonSerializerOptions { WriteIndented = true };\nConsole.WriteLine(JsonSerializer.Serialize(x, opt));\n\nclass {{C}}\n{\n' + PROPS + '\n}',
  derive=None, rows=[])

T("r13d.5", "code", "t13d", "Sửa dữ liệu rồi lưu lại: {{what}}", 2,
  task="Từ JSON `{{j1}}`, Deserialize thành `{{C}}`, đổi `{{f1}}` thành `\"{{v12}}\"`, rồi Serialize lại và in.",
  expect="{{jnew}}",
  hints=["Đổi property như bình thường: `x.{{f1}} = \"{{v12}}\";`"],
  sol='using System.Text.Json;\n\nstring json = "{{jesc}}";\nvar x = JsonSerializer.Deserialize<{{C}}>(json)!;\nx.{{f1}} = "{{v12}}";\nConsole.WriteLine(JsonSerializer.Serialize(x));\n\nclass {{C}}\n{\n' + PROPS + '\n}',
  derive=lambda r: dict({k: v.strip() for k, v in props_lines(r).items()}, jnew=r["j1"].replace(f'"{r["f1"]}":"{r["v11"]}"', f'"{r["f1"]}":"{r["v12"]}"', 1)),
  rows=CR[:7])

T("r13d.6", "fix", "t13d", "Sửa lỗi JSON ra rỗng: {{what}}", 2,
  task="Chương trình lưu {{what}} chạy được nhưng in ra `{}`: class đang dùng **field** public, mà `JsonSerializer` chỉ đọc **property**. Sửa class.",
  starter='using System.Text.Json;\n\nvar x = new {{C}} { {{init1}} };\nConsole.WriteLine(JsonSerializer.Serialize(x));\n\nclass {{C}}\n{\n    {{fld1}}\n    {{fld2}}\n    {{fld3}}\n}',
  expect="{{j1}}",
  hints=["Đổi mỗi field `public string Ten;` thành property `public string Ten { get; set; }`."],
  sol='using System.Text.Json;\n\nvar x = new {{C}} { {{init1}} };\nConsole.WriteLine(JsonSerializer.Serialize(x));\n\nclass {{C}}\n{\n' + PROPS + '\n}',
  derive=lambda r: dict({k: v.strip() for k, v in props_lines(r).items()}, **{f"fld{i + 1}": l.strip().split(" {")[0] + ";" for i, l in enumerate(r["props"].split("¶"))}),
  rows=CR[:7])

T("r13d.7", "code", "t13d", "Tính toán trên dữ liệu JSON: {{what}}", 2,
  task="Chuỗi JSON là một mảng 2 {{what}}: `{{jboth}}`. Deserialize thành `List<{{C}}>` rồi in `{{f1}}` và `{{f3}}` của từng phần tử, dạng `<{{f1}}> | <{{f3}}>`.",
  expect="{{v11}} | {{V31}}\n{{v12}} | {{V32}}",
  hints=["`JsonSerializer.Deserialize<List<{{C}}>>(json)!`"],
  sol='using System.Text.Json;\n\nstring json = "{{jbothesc}}";\nvar ds = JsonSerializer.Deserialize<List<{{C}}>>(json)!;\nforeach (var x in ds)\n{\n    Console.WriteLine($"{x.{{f1}}} | {x.{{f3}}}");\n}\n\nclass {{C}}\n{\n' + PROPS + '\n}',
  derive=lambda r: dict({k: v.strip() for k, v in props_lines(r).items()}, jbothesc=r["jboth"].replace('"', '\\"'), V32=r["v32"].capitalize() if r["v32"] in ("true", "false") else r["v32"]),
  rows=CR[:7])

# boi canh co so dong thay doi
import lib
for t in lib.TEMPLATES:
    if t["id"] == "r13c.1":
        t["expect"] = "Co 4 dong\n1. {{a}}\n2. {{b}}\n3. {{c}}\n4. {{d}}"
        t["derive"] = lambda r: dict(arrC=", ".join(f'"{r[k]}"' for k in "abcd"))
        t["rows"] = [dict(what=w, file=f, a=a, b=b, c=c, d=d) for w, f, a, b, c, d in [
            ("danh sách việc", "viec.txt", "Tra email", "Hop nhom", "Viet bao cao", "Hoc C#"), ("thực đơn", "menu.txt", "Pho", "Bun cha", "Com tam", "Banh xeo"),
            ("khách mời", "khach.txt", "Anh Tuan", "Chi Vy", "Ban Khoa", "Co Lan"), ("đồ đi biển", "di-bien.txt", "Do boi", "Kem chong nang", "Kinh ram", "Khan"),
            ("mục tiêu năm", "muc-tieu.txt", "Doc 12 cuon sach", "Chay 21km", "Hoc xong C#", "Tiet kiem 20%"), ("playlist", "playlist.txt", "Bai A", "Bai B", "Bai C", "Bai D"),
            ("ghi chú họp", "hop.txt", "Chot ngan sach", "Tuyen them 1 nguoi", "Doi lich release", "Hop lai thu 6"), ("thành phố", "thanh-pho.txt", "Ha Noi", "Hue", "Da Nang", "Can Tho")]]
    if t["id"] == "r13b.4":
        t["expect"] = "{{l1}}\n{{l2}}\n{{l3}}\n{{l4}}\nTong: {{tot}}"
        def b4(r):
            out = []; tot = 0
            for x in [int(v) for v in r["arr"].split(",")]:
                if eval(r["bad"].replace("||", " or ").replace("&&", " and "), {}, dict(x=x)): out.append(f'Bo qua {x}: {r["msg"]}')
                else:
                    k = eval(r["expr"].replace("/", "//"), {}, dict(x=x)); out.append(f"{x} -> {k}"); tot += k
            return dict(**{f"l{i + 1}": s for i, s in enumerate(out)}, tot=tot)
        t["derive"] = b4
        t["rows"] = [dict(what=w, fn=f, bad=b, msg=m, expr=e, arr=a) for w, f, b, m, e, a in [
            ("số giờ làm (tính lương 50k/giờ)", "TinhLuong", "x < 0 || x > 12", "So gio khong hop le", "x * 50000", "8, 15, 6, -2"),
            ("điểm (đổi sang thang 4)", "DoiThang4", "x < 0 || x > 10", "Diem ngoai thang 10", "x * 4 / 10", "8, 10, 11, 5"),
            ("số lượng (nhân giá 20k)", "ThanhTien", "x <= 0", "So luong phai duong", "x * 20000", "3, 0, 5, -1"),
            ("tuổi (năm sinh từ 2026)", "NamSinh", "x < 0 || x > 120", "Tuoi khong hop le", "2026 - x", "30, 130, 18, 45"),
            ("km (phí 12k/km)", "PhiTaxi", "x <= 0 || x > 100", "Ngoai pham vi phuc vu", "x * 12000", "5, 120, 0, 18"),
            ("cân nặng (phí 18k/kg)", "PhiShip", "x <= 0 || x > 30", "Kien hang khong hop le", "x * 18000", "2, 35, 7, 1"),
            ("phút (đổi giờ)", "DoiGio", "x < 0", "Phut am", "x / 60", "135, -10, 60, 245")]]
    if t["id"] == "r13c.6":
        t["expect"] = "{{m1}}\n{{m2}}\nTim thay: 2"
        t["derive"] = lambda r: (lambda L: dict(arrC=", ".join(f'"{x}"' for x in L), m1=[x for x in L if r["kw"] in x][0], m2=[x for x in L if r["kw"] in x][1]))([x.strip() for x in r["arr"].split("|")])
        t["task"] = "Ghi file log {{what}} `{{file}}` gồm 5 dòng (mảng `{ {{arrC}} }`). Đọc lại và in những dòng có chứa `{{kw}}` (`Contains`), cuối cùng in số dòng tìm thấy."
        t["rows"] = [dict(what=w, file=f, kw=k, arr=a) for w, f, k, a in [
            ("máy chủ", "server.log", "ERROR", "08:00 INFO Start | 08:05 ERROR Mat DB | 08:10 INFO Retry | 08:12 ERROR Timeout | 08:20 INFO OK"),
            ("đăng nhập", "login.log", "FAIL", "an OK | binh FAIL | chi OK | dung FAIL | em OK"),
            ("đơn hàng", "don.log", "HUY", "DH01 GIAO | DH02 HUY | DH03 GIAO | DH04 GIAO | DH05 HUY"),
            ("cảm biến", "cam-bien.log", "CAO", "26C BINH THUONG | 39C CAO | 27C BINH THUONG | 41C CAO | 25C BINH THUONG"),
            ("thanh toán", "pay.log", "LOI", "TT01 THANH CONG | TT02 LOI THE | TT03 THANH CONG | TT04 THANH CONG | TT05 LOI MANG"),
            ("bài nộp", "nop-bai.log", "TRE", "Lan DUNG HAN | Minh TRE | Hoa DUNG HAN | Tuan DUNG HAN | Vy TRE"),
            ("xe ra vào", "bai-xe.log", "VAO", "59X1 VAO | 51G RA | 30A VAO | 59X1 RA | 43B RA")]]
    if t["id"] == "r13d.4":
        t["expect"] = "{\n  {{l1}}\n  {{l2}}\n  {{l3}}\n}"
        t["derive"] = lambda r: dict({k: v.strip() for k, v in props_lines(r).items()}, **{f"l{i + 1}": s.strip() for i, s in enumerate(r["jind"].split("\n")[1:-1])})
        t["rows"] = [dict(c, jind=c["jind"].replace("\n", "¶")) for c in CR[:7]]

# r13d.4: jind chua xuong dong -> da thay bang ¶, tach o derive
for t in lib.TEMPLATES:
    if t["id"] == "r13d.4":
        t["derive"] = lambda r: dict({k: v.strip() for k, v in props_lines(r).items()}, **{f"l{i + 1}": s.strip() for i, s in enumerate(r["jind"].split("¶")[1:-1])})

# ============ Tong hop Level 13 ============
T("r13x.1", "code", "t13a+t13c+t13d", "Tổng hợp L13 · Sổ {{what}} lưu file", 3,
  task=("Sổ {{what}} lưu bằng JSON trong `{{file}}`:\n- Viết hàm `static List<{{C}}> Nap(string path)`: nếu file chưa có (`File.Exists`) trả danh sách rỗng; nếu đọc/parse lỗi (`catch (JsonException)`) in `File hong, bat dau lai` và trả danh sách rỗng.\n"
        "- Phần chính: ghi trước vào file nội dung **hỏng** `{{broken}}`, gọi `Nap` (in thông báo), thêm 2 mục `{ {{init1}} }`, `{ {{init2}} }`, lưu lại, gọi `Nap` lần nữa và in số mục + `{{f1}}` từng mục."),
  expect="File hong, bat dau lai\nDa luu 2 muc\n- {{v11}}\n- {{v12}}",
  hints=["`JsonException` nằm trong `System.Text.Json`."],
  sol=('using System.Text.Json;\n\nstring path = "{{file}}";\nFile.WriteAllText(path, "{{broken}}");\nvar ds = Nap(path);\nds.Add(new {{C}} { {{init1}} });\nds.Add(new {{C}} { {{init2}} });\nFile.WriteAllText(path, JsonSerializer.Serialize(ds));\nvar ds2 = Nap(path);\n'
       'Console.WriteLine($"Da luu {ds2.Count} muc");\nforeach (var x in ds2) Console.WriteLine($"- {x.{{f1}}}");\n\nstatic List<{{C}}> Nap(string path)\n{\n    if (!File.Exists(path)) return new List<{{C}}>();\n    try\n    {\n        return JsonSerializer.Deserialize<List<{{C}}>>(File.ReadAllText(path)) ?? new List<{{C}}>();\n    }\n'
       '    catch (JsonException)\n    {\n        Console.WriteLine("File hong, bat dau lai");\n        return new List<{{C}}>();\n    }\n}\n\nclass {{C}}\n{\n' + PROPS + '\n}'),
  derive=lambda r: {k: v.strip() for k, v in props_lines(r).items()},
  rows=[dict(c, broken=b, file="x13-" + c["file"]) for c, b in zip(CR[:7], ["[{abc", "khong phai json", "{]", "[1,2", "null}", "<xml/>", "{ten:"])])
