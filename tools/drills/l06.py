"""Level 6 - Vong lap: t6a (for, while, do-while, cong don), t6b (break, continue, vong lap long)"""
from lib import T
import math


# ============ t6a ============
T("r6a.1", "code", "t6a", "Đánh số bằng for: {{what}}", 1,
  task="Dùng vòng `for` in {{what}}: từ `{{lab}} 1` đến `{{lab}} 5`, mỗi dòng có thêm `{{suf}}`.",
  expect="{{lab}} 1{{suf}}\n{{lab}} 2{{suf}}\n{{lab}} 3{{suf}}\n{{lab}} 4{{suf}}\n{{lab}} 5{{suf}}",
  hints=["`for (int i = 1; i <= 5; i++) Console.WriteLine($\"{{lab}} {i}{{suf}}\");`"],
  sol='for (int i = 1; i <= 5; i++)\n{\n    Console.WriteLine($"{{lab}} {i}{{suf}}");\n}',
  rows=[dict(what=w, lab=l, suf=s) for w, l, s in [
    ("danh sách bàn", "Ban", ": trong"), ("lịch tuần học", "Tuan", " - hoc C#"), ("các tầng", "Tang", " da kiem tra"), ("số vé", "Ve so", " - da ban"),
    ("các hiệp đấu", "Hiep", ": san sang"), ("các phòng", "Phong 10", " - da don"), ("các bước khởi động", "Buoc", " xong")]])

T("r6a.2", "code", "t6a", "Cộng dồn tăng dần: {{what}}", 2,
  task="{{what}}: ngày thứ `i` {{verb}} `i × {{k}}` {{u}}, trong `{{n}}` ngày. Dùng `for` và mẫu cộng dồn để tính tổng.",
  expect="Tong sau {{n}} ngay: {{s}} {{u}}",
  hints=["`int tong = 0; for (int i = 1; i <= {{n}}; i++) tong += i * {{k}};`"],
  sol='int tong = 0;\nfor (int i = 1; i <= {{n}}; i++)\n{\n    tong += i * {{k}};\n}\nConsole.WriteLine($"Tong sau {{n}} ngay: {tong} {{u}}");',
  derive=lambda r: dict(s=sum(i * int(r["k"]) for i in range(1, int(r["n"]) + 1))),
  rows=[dict(what=w, verb=v, k=k, u=u, n=n) for w, v, k, u, n in [
    ("Thử thách tiết kiệm", "bỏ heo", "10000", "dong", "30"), ("Tập hít đất", "làm", "2", "cai", "21"), ("Tập chạy", "chạy", "1", "km", "14"),
    ("Thử thách đọc sách", "đọc", "5", "trang", "20"), ("Học từ vựng", "học", "3", "tu", "15"), ("Tập plank", "giữ", "10", "giay", "12"),
    ("Thử thách uống nước", "uống thêm", "50", "ml", "10")]])

T("r6a.3", "code", "t6a", "Bảng cửu chương {{k}}", 1,
  task="Dùng `for` in bảng nhân {{k}} từ 1 đến 10 ({{what}}).",
  expect="\n".join(f"{{{{k}}}} x {i} = {{{{m{i}}}}}" for i in range(1, 11)),
  hints=["`Console.WriteLine($\"{{k}} x {i} = {{{k}} * i}\");`"],
  sol='for (int i = 1; i <= 10; i++)\n{\n    Console.WriteLine($"{{k}} x {i} = {{{k}} * i}");\n}',
  derive=lambda r: {f"m{i}": int(r["k"]) * i for i in range(1, 11)},
  rows=[dict(k=k, what=w) for k, w in [("6", "ôn cho bé"), ("7", "kiểm tra nhẩm"), ("8", "in dán tường"), ("9", "luyện thi"), ("12", "đếm hộp trứng"), ("15", "đổi phút"), ("25", "đếm tiền xu")]])

def dsum(n): return sum(int(c) for c in str(n))

T("r6a.4", "code", "t6a", "Đếm và cộng chữ số bằng while: {{what}}", 2,
  task="{{what}} là `{{n}}`. Dùng `while (n > 0)` để đếm số chữ số và cộng các chữ số (lấy `n % 10`, rồi `n /= 10`).",
  expect="So chu so: {{c}}\nTong chu so: {{s}}",
  hints=["Mỗi vòng: `tong += n % 10; n /= 10; dem++;`"],
  sol='int n = {{n}};\nint dem = 0, tong = 0;\nwhile (n > 0)\n{\n    tong += n % 10;\n    n /= 10;\n    dem++;\n}\nConsole.WriteLine($"So chu so: {dem}");\nConsole.WriteLine($"Tong chu so: {tong}");',
  derive=lambda r: dict(c=len(r["n"]), s=dsum(int(r["n"]))),
  rows=[dict(what=w, n=n) for w, n in [("Mã đơn hàng", "582047"), ("Số tài khoản", "190283746"), ("Mã sinh viên", "22110345"), ("Số seri", "70031"), ("Mã OTP", "849216"), ("Số hóa đơn", "1000207"), ("Mã vận đơn", "33058172")]])

def grow(r):
    m = int(r["start"]); y = 0
    while m < int(r["target"]):
        m = m * (100 + int(r["rate"])) // 100; y += 1
    return dict(years=y, final=m)

T("r6a.5", "code", "t6a", "Bao lâu thì đạt: {{what}}", 2,
  task=("{{what}}: bắt đầu `{{start}}`, mỗi năm tăng `{{rate}}`% (tính số nguyên: `x = x * {{r100}} / 100`). "
        "Dùng `while` đếm số năm cần để đạt ít nhất `{{target}}`."),
  expect="Can {{years}} nam\nLuc do: {{final}}",
  hints=["`while (x < {{target}}) { x = x * {{r100}} / 100; nam++; }`"],
  sol='int x = {{start}};\nint nam = 0;\nwhile (x < {{target}})\n{\n    x = x * {{r100}} / 100;\n    nam++;\n}\nConsole.WriteLine($"Can {nam} nam");\nConsole.WriteLine($"Luc do: {x}");',
  derive=lambda r: dict(grow(r), r100=100 + int(r["rate"])),
  rows=[dict(what=w, start=s, rate=r, target=t) for w, s, r, t in [
    ("Tiền tiết kiệm (nghìn)", "10000", "7", "20000"), ("Dân số thị trấn", "50000", "3", "60000"), ("Số người dùng app", "1200", "25", "10000"),
    ("Giá đất (triệu/m2)", "40", "12", "100"), ("Lượt theo dõi kênh", "800", "40", "5000"), ("Đàn gà", "30", "50", "500"), ("Doanh thu (triệu)", "250", "15", "600")]])

T("r6a.6", "code", "t6a", "Hỏi lại đến khi hợp lệ: {{what}}", 2,
  task="Dùng `do-while` hỏi {{what}} cho đến khi nhập số **từ {{lo}} đến {{hi}}**. In giá trị hợp lệ cuối cùng.",
  expect="{{p}} ({{lo}}-{{hi}}): [[{{t1}}]]\n{{p}} ({{lo}}-{{hi}}): [[{{t2}}]]\n{{p}} ({{lo}}-{{hi}}): [[{{t3}}]]\nDa nhan: {{t3}}",
  hints=["`do { ... x = int.Parse(Console.ReadLine()); } while (x < {{lo}} || x > {{hi}});`"],
  sol='int x;\ndo\n{\n    Console.Write("{{p}} ({{lo}}-{{hi}}): ");\n    x = int.Parse(Console.ReadLine());\n} while (x < {{lo}} || x > {{hi}});\nConsole.WriteLine($"Da nhan: {x}");',
  rows=[dict(what=w, p=p, lo=lo, hi=hi, t1=a, t2=b, t3=c) for w, p, lo, hi, a, b, c in [
    ("điểm đánh giá", "Danh gia", "1", "5", "7", "0", "4"), ("tháng sinh", "Thang", "1", "12", "13", "-1", "8"), ("số người", "So nguoi", "1", "10", "0", "15", "6"),
    ("giờ hẹn", "Gio", "8", "17", "7", "20", "14"), ("tầng", "Tang", "1", "30", "45", "31", "12"), ("phần trăm", "Phan tram", "0", "100", "150", "-5", "75"),
    ("số câu", "So cau", "5", "50", "3", "60", "20")]])

T("r6a.7", "code", "t6a", "Đếm ngược: {{what}}", 1,
  task="Dùng `for` đếm ngược {{what}} từ `{{n}}` về `{{step}}`, mỗi bước giảm `{{step}}`, in trên **một dòng** cách nhau bởi dấu cách, rồi xuống dòng in `{{end}}`.",
  expect="{{seq}}\n{{end}}",
  hints=["`for (int i = {{n}}; i >= {{step}}; i -= {{step}}) Console.Write(i + \" \");`", "Dư một dấu cách cuối dòng cũng không sao: dashboard bỏ qua khoảng trắng cuối dòng."],
  sol='for (int i = {{n}}; i >= {{step}}; i -= {{step}})\n{\n    Console.Write(i + " ");\n}\nConsole.WriteLine();\nConsole.WriteLine("{{end}}");',
  derive=lambda r: dict(seq=" ".join(str(i) for i in range(int(r["n"]), int(r["step"]) - 1, -int(r["step"])))),
  rows=[dict(what=w, n=n, step=s, end=e) for w, n, s, e in [
    ("năm mới", "10", "1", "Chuc mung nam moi!"), ("phóng tên lửa", "20", "2", "Phong!"), ("giờ chạy", "30", "5", "Xuat phat!"), ("mở bán", "15", "3", "Mo ban!"),
    ("hết giờ thi", "60", "10", "Het gio lam bai"), ("tắt máy", "9", "1", "Tat may"), ("lên sân khấu", "100", "20", "Moi len san khau")]])

T("r6a.8", "code", "t6a", "Nhân dồn: {{what}}", 2,
  task="{{what}}: tính `{{desc}}` bằng vòng `for` với biến nhân dồn kiểu `long` bắt đầu từ 1.",
  expect="{{label}} = {{res}}",
  hints=["`long kq = 1; for (...) kq *= ...;`"],
  sol='long kq = 1;\nfor (int i = 1; i <= {{n}}; i++)\n{\n    kq *= {{factor}};\n}\nConsole.WriteLine($"{{label}} = {kq}");',
  derive=lambda r: dict(res=math.factorial(int(r["n"])) if r["factor"] == "i" else int(r["factor"]) ** int(r["n"])),
  rows=[
    dict(what="Số cách xếp 8 người vào 8 ghế", desc="8! = 1 x 2 x ... x 8", n="8", factor="i", label="8!"),
    dict(what="Số mật khẩu 6 chữ số", desc="10 mũ 6", n="6", factor="10", label="10^6"),
    dict(what="Số cách xếp 12 cuốn sách", desc="12!", n="12", factor="i", label="12!"),
    dict(what="Số tế bào sau 20 lần phân đôi", desc="2 mũ 20", n="20", factor="2", label="2^20"),
    dict(what="Số cách xếp 5 món", desc="5!", n="5", factor="i", label="5!"),
    dict(what="Số tổ hợp 4 kí tự (26 chữ cái)", desc="26 mũ 4", n="4", factor="26", label="26^4"),
    dict(what="Số tin nhắn lan truyền 3 người mỗi lượt, 10 lượt", desc="3 mũ 10", n="10", factor="3", label="3^10"),
  ])

# ============ t6b ============
T("r6b.1", "code", "t6b", "Bỏ qua bằng continue: {{what}}", 1,
  task="In {{what}} từ 1 đến `{{n}}` trên một dòng, **bỏ qua** số chia hết cho `{{k}}` (dùng `continue`).",
  expect="{{seq}}",
  hints=["`if (i % {{k}} == 0) continue;` đặt trước lệnh in."],
  sol='for (int i = 1; i <= {{n}}; i++)\n{\n    if (i % {{k}} == 0) continue;\n    Console.Write(i + " ");\n}\nConsole.WriteLine();',
  derive=lambda r: dict(seq=" ".join(str(i) for i in range(1, int(r["n"]) + 1) if i % int(r["k"]) != 0)),
  rows=[dict(what=w, n=n, k=k) for w, n, k in [
    ("số phòng (phòng chia hết cho 4 đang sửa)", "15", "4"), ("số tầng (tầng chia hết cho 3 là tầng kỹ thuật)", "12", "3"), ("số ghế (ghế chẵn đã bán)", "16", "2"),
    ("ngày trong tháng (bỏ ngày nghỉ chia hết 7)", "20", "7"), ("mã vé (bỏ mã chia hết 5)", "18", "5"), ("số trang (trang chia hết 6 là trang trắng)", "25", "6"), ("số thứ tự (bỏ bội của 10)", "30", "10")]])

def first_div(r):
    i = int(r["start"])
    while i % int(r["k"]) != 0: i += 1
    return dict(res=i)

T("r6b.2", "code", "t6b", "Tìm rồi dừng bằng break: {{what}}", 2,
  task="{{what}}: tìm số **đầu tiên từ `{{start}}` trở lên** chia hết cho `{{k}}`. Dùng `for` không giới hạn trên và `break` khi tìm thấy.",
  expect="Tim thay: {{res}}",
  hints=["`for (int i = {{start}}; ; i++) { if (i % {{k}} == 0) { ...; break; } }`"],
  sol='for (int i = {{start}}; ; i++)\n{\n    if (i % {{k}} == 0)\n    {\n        Console.WriteLine($"Tim thay: {i}");\n        break;\n    }\n}',
  derive=first_div,
  rows=[dict(what=w, start=s, k=k) for w, s, k in [
    ("Số trang để in vừa tờ 4 trang", "37", "4"), ("Số người để chia đội 6", "50", "6"), ("Năm tiếp theo có Thế vận hội (chia hết 4)", "2025", "4"), ("Số kẹo để chia đều 9 bé", "100", "9"),
    ("Số ghế cho bàn 8 người", "61", "8"), ("Số phút tròn chục tiếp theo", "143", "10"), ("Số hộp 12 cái để chứa", "130", "12")]])

T("r6b.3", "code", "t6b", "Tam giác ký tự: {{what}}", 2,
  task="Dùng hai vòng `for` lồng nhau vẽ {{what}}: 5 dòng, dòng thứ `i` có `i` ký tự `{{ch}}`.",
  expect="{{l1}}\n{{l2}}\n{{l3}}\n{{l4}}\n{{l5}}",
  hints=["Vòng ngoài chạy theo dòng, vòng trong in `i` ký tự bằng `Write`, hết vòng trong thì `WriteLine()`."],
  sol='for (int i = 1; i <= 5; i++)\n{\n    for (int j = 1; j <= i; j++)\n    {\n        Console.Write("{{ch}}");\n    }\n    Console.WriteLine();\n}',
  derive=lambda r: {f"l{i}": r["ch"] * i for i in range(1, 6)},
  rows=[dict(what=w, ch=c) for w, c in [("bậc thang", "#"), ("cây thông", "*"), ("tháp tiền xu", "o"), ("biểu đồ tăng trưởng", "="), ("dãy cờ", "+"), ("kim tự tháp", "^"), ("hàng rào", "|")]])

T("r6b.4", "code", "t6b", "Lưới chỗ ngồi: {{what}}", 2,
  task="Dùng hai vòng `for` lồng nhau in sơ đồ {{what}}: 3 hàng, mỗi hàng `{{w}}` chỗ. Mỗi chỗ in dạng `{{pre}}<hang><cot> ` (ví dụ `{{pre}}12 ` là hàng 1, cột 2).",
  expect="{{r1}}\n{{r2}}\n{{r3}}",
  hints=["`Console.Write($\"{{pre}}{hang}{cot} \");` trong vòng trong, `Console.WriteLine();` sau vòng trong."],
  sol='for (int hang = 1; hang <= 3; hang++)\n{\n    for (int cot = 1; cot <= {{w}}; cot++)\n    {\n        Console.Write($"{{pre}}{hang}{cot} ");\n    }\n    Console.WriteLine();\n}',
  derive=lambda r: {f"r{h}": " ".join(f"{r['pre']}{h}{c}" for c in range(1, int(r["w"]) + 1)) for h in (1, 2, 3)},
  rows=[dict(what=w, w=n, pre=p) for w, n, p in [("rạp phim mini", "5", "G"), ("lớp học", "4", "B"), ("xe khách", "4", "X"), ("phòng thi", "6", "P"), ("bàn tiệc", "3", "T"), ("bãi xe", "7", "O"), ("kệ hàng", "5", "K"), ("khán đài", "8", "S")]])

T("r6b.5", "code", "t6b", "Bảng nhân nhỏ: {{what}}", 2,
  task="Dùng hai vòng `for` lồng nhau in bảng nhân {{what}}: hàng `i` từ `{{a}}` đến `{{b}}`, cột `j` từ 1 đến 4, mỗi ô `i*j` căn phải rộng 4 (`{i * j,4}`).",
  expect="{{r1}}\n{{r2}}\n{{r3}}",
  hints=["`Console.Write($\"{i * j,4}\");`"],
  sol='for (int i = {{a}}; i <= {{b}}; i++)\n{\n    for (int j = 1; j <= 4; j++)\n    {\n        Console.Write($"{i * j,4}");\n    }\n    Console.WriteLine();\n}',
  derive=lambda r: {f"r{k + 1}": "".join(f"{(int(r['a']) + k) * j:>4}" for j in range(1, 5)) for k in range(3)},
  rows=[dict(what=w, a=a, b=str(int(a) + 2)) for w, a in [("từ 2 đến 4", "2"), ("từ 5 đến 7", "5"), ("từ 7 đến 9", "7"), ("từ 11 đến 13", "11"), ("từ 15 đến 17", "15"), ("từ 20 đến 22", "20"), ("từ 98 đến 100", "98")]])

T("r6b.6", "code", "t6b", "Nhập đến khi gõ 0: {{what}}", 2,
  task="{{what}}: dùng `while (true)` đọc từng số; gặp `0` thì `break`. In tổng và số lượng đã nhập (không tính số 0).",
  expect="{{p}}: [[{{a}}]]\n{{p}}: [[{{b}}]]\n{{p}}: [[{{c}}]]\n{{p}}: [[0]]\nTong: {{s}}\nSo lan: 3",
  hints=["`while (true) { ... if (x == 0) break; tong += x; dem++; }`"],
  sol='int tong = 0, dem = 0;\nwhile (true)\n{\n    Console.Write("{{p}}: ");\n    int x = int.Parse(Console.ReadLine());\n    if (x == 0) break;\n    tong += x;\n    dem++;\n}\nConsole.WriteLine($"Tong: {tong}");\nConsole.WriteLine($"So lan: {dem}");',
  derive=lambda r: dict(s=int(r["a"]) + int(r["b"]) + int(r["c"])),
  rows=[dict(what=w, p=p, a=a, b=b, c=c) for w, p, a, b, c in [
    ("Cộng tiền chợ (nghìn)", "Khoan chi", "45", "120", "33"), ("Cộng điểm các vòng", "Diem", "8", "9", "7"), ("Cộng km mỗi chặng", "Chang", "12", "35", "8"),
    ("Cộng số khách mỗi bàn", "So khach", "4", "6", "2"), ("Cộng phút gọi điện", "Phut", "15", "3", "27"), ("Cộng số bước mỗi giờ", "Buoc", "1200", "850", "2100"), ("Cộng lượt like", "Like", "56", "102", "31"), ("Cộng cân nặng các kiện (kg)", "Kien", "18", "25", "7")]])

T("r6b.7", "fix", "t6b", "Sửa lỗi lệch một vòng: {{what}}", 1,
  task="Chương trình tính tổng {{what}} từ 1 đến `{{n}}` nhưng **thiếu mất số cuối**. Sửa điều kiện vòng lặp.",
  starter='int tong = 0;\nfor (int i = 1; i < {{n}}; i++)\n{\n    tong += i * {{k}};\n}\nConsole.WriteLine($"Tong: {tong}");',
  expect="Tong: {{s}}",
  hints=["Muốn chạy cả `i = {{n}}` thì điều kiện phải là gì?"],
  sol='int tong = 0;\nfor (int i = 1; i <= {{n}}; i++)\n{\n    tong += i * {{k}};\n}\nConsole.WriteLine($"Tong: {tong}");',
  derive=lambda r: dict(s=sum(i * int(r["k"]) for i in range(1, int(r["n"]) + 1))),
  rows=[dict(what=w, n=n, k=k) for w, n, k in [
    ("tiền gửi (ngày i gửi i nghìn)", "30", "1000"), ("số ghế (hàng i có i ghế)", "20", "1"), ("số bước (ngày i đi i nghìn bước)", "7", "1000"),
    ("số viên gạch (tầng i có 2i viên)", "10", "2"), ("điểm thưởng (cấp i được 5i điểm)", "12", "5"), ("số trang (ngày i đọc 3i trang)", "14", "3"), ("số ly (giờ i bán 4i ly)", "9", "4")]])

# ============ Tong hop Level 6 ============
def isprime(n):
    if n < 2: return False
    return all(n % d for d in range(2, int(n ** .5) + 1))

T("r6x.1", "code", "t5a+t6a+t6b", "Tổng hợp L6 · Kiểm tra số nguyên tố: {{what}}", 3,
  task=("{{what}}: hỏi một số. Dùng vòng `for` từ 2 đến `n - 1`, gặp ước thì ghi nhận và `break`. In kết luận; nếu không phải số nguyên tố thì in ước nhỏ nhất tìm được."),
  expect="Nhap so: [[{{n}}]]\n{{res}}",
  hints=["`bool laNT = n >= 2; int uoc = 0; for (int d = 2; d < n; d++) if (n % d == 0) { laNT = false; uoc = d; break; }`"],
  sol=('Console.Write("Nhap so: ");\nint n = int.Parse(Console.ReadLine());\nbool laNT = n >= 2;\nint uoc = 0;\nfor (int d = 2; d < n; d++)\n{\n    if (n % d == 0)\n    {\n        laNT = false;\n        uoc = d;\n        break;\n    }\n}\n'
       'if (laNT)\n    Console.WriteLine($"{n} la so nguyen to");\nelse if (uoc > 0)\n    Console.WriteLine($"{n} khong phai so nguyen to, chia het cho {uoc}");\nelse\n    Console.WriteLine($"{n} khong phai so nguyen to");'),
  derive=lambda r: (lambda n: dict(res=f"{n} la so nguyen to" if isprime(n) else (f"{n} khong phai so nguyen to, chia het cho {min(d for d in range(2, n) if n % d == 0)}" if n > 3 else f"{n} khong phai so nguyen to")))(int(r["n"])),
  rows=[dict(what=w, n=n) for w, n in [("Mã khóa bí mật", "97"), ("Số phòng may mắn", "91"), ("Số thành viên", "1"), ("Mã thẻ", "221"), ("Số năm", "2027"), ("Số ghế", "49"), ("Mã game", "113")]])

T("r6x.2", "code", "t5b+t6a+t6b", "Tổng hợp L6 · Máy ATM mini {{bank}}", 3,
  task=("Máy ATM {{bank}}, số dư ban đầu `{{bal}}` (nghìn). Lặp menu bằng `while (true)`: `1` gửi, `2` rút, `0` thoát (`break`). Dùng `switch` cho lựa chọn.\n"
        "- Rút quá số dư: in `Khong du tien` và không trừ.\n- Mỗi lần gửi/rút xong in số dư mới. Thoát thì in `Tam biet`."),
  expect="Chon (1 gui, 2 rut, 0 thoat): [[1]]\nSo tien: [[{{d}}]]\nSo du: {{b1}}\nChon (1 gui, 2 rut, 0 thoat): [[2]]\nSo tien: [[{{w1}}]]\n{{m2}}\nChon (1 gui, 2 rut, 0 thoat): [[2]]\nSo tien: [[{{w2}}]]\n{{m3}}\nChon (1 gui, 2 rut, 0 thoat): [[0]]\nTam biet",
  hints=["Đọc lựa chọn trong vòng lặp; `case 0` không thể `break` khỏi `while` — dùng biến `bool chay = true;` và `while (chay)`, hoặc kiểm tra `if (chon == 0) break;` trước `switch`."],
  sol=('int soDu = {{bal}};\nwhile (true)\n{\n    Console.Write("Chon (1 gui, 2 rut, 0 thoat): ");\n    int chon = int.Parse(Console.ReadLine());\n    if (chon == 0)\n    {\n        Console.WriteLine("Tam biet");\n        break;\n    }\n'
       '    Console.Write("So tien: ");\n    int tien = int.Parse(Console.ReadLine());\n    switch (chon)\n    {\n        case 1:\n            soDu += tien;\n            Console.WriteLine($"So du: {soDu}");\n            break;\n'
       '        case 2:\n            if (tien > soDu)\n                Console.WriteLine("Khong du tien");\n            else\n            {\n                soDu -= tien;\n                Console.WriteLine($"So du: {soDu}");\n            }\n            break;\n    }\n}'),
  derive=lambda r: (lambda b0: (lambda b1: (lambda m2, b2: (lambda m3: dict(b1=b1, m2=m2, m3=m3))("Khong du tien" if int(r["w2"]) > b2 else f"So du: {b2 - int(r['w2'])}"))(
        "Khong du tien" if int(r["w1"]) > b1 else f"So du: {b1 - int(r['w1'])}", b1 if int(r["w1"]) > b1 else b1 - int(r["w1"])))(b0 + int(r["d"])))(int(r["bal"])),
  rows=[dict(bank=b, bal=bal, d=d, w1=w1, w2=w2) for b, bal, d, w1, w2 in [
    ("Vietcom", "500", "200", "650", "100"), ("ACB", "1000", "500", "300", "2000"), ("Techcom", "50", "100", "200", "150"), ("BIDV", "2000", "0", "1500", "500"),
    ("MB", "300", "700", "1000", "1"), ("TPBank", "120", "80", "100", "150"), ("VPBank", "900", "100", "1000", "50")]])
