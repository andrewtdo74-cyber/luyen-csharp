"""Level 4 - Nhap du lieu va ep kieu: t4a (ReadLine, Parse, ep kieu), t4b (TryParse, dinh dang so)
Gia tri nguoi dung go luon la so nguyen de khong phu thuoc dau thap phan cua may."""
from lib import T

def fmt(x):
    if float(x).is_integer(): return str(int(x))
    return repr(float(x))

def n0(x): return f"{round(x):,}"
def f2(x): return f"{x:.2f}"

# ============ t4a ============
T("r4a.1", "code", "t4a", "Hỏi tên và năm sinh: {{what}}", 1,
  task="Chương trình {{what}}: hỏi tên và năm sinh, rồi in lời chào kèm tuổi trong năm `{{y}}` (năm sinh đổi sang `int` bằng `int.Parse`).",
  expect="Nhap ten: [[{{name}}]]\nNam sinh: [[{{born}}]]\n{{greet}} {{name}}, nam {{y}} ban {{age}} tuoi.",
  hints=["`Console.ReadLine()` luôn trả về `string`; muốn trừ phải `int.Parse(...)`."],
  sol='Console.Write("Nhap ten: ");\nstring ten = Console.ReadLine();\nConsole.Write("Nam sinh: ");\nint namSinh = int.Parse(Console.ReadLine());\nConsole.WriteLine($"{{greet}} {ten}, nam {{y}} ban {{{y}} - namSinh} tuoi.");',
  derive=lambda r: dict(age=int(r["y"]) - int(r["born"])),
  rows=[
    dict(what="đăng ký phòng gym", greet="Chao mung", name="Andrew", born="1990", y="2026"),
    dict(what="làm thẻ thư viện", greet="Xin chao", name="Mai", born="2004", y="2026"),
    dict(what="chúc mừng sinh nhật", greet="Chuc mung sinh nhat", name="Tuan", born="1998", y="2026"),
    dict(what="đăng ký khóa học", greet="Chao", name="Lan Anh", born="2001", y="2027"),
    dict(what="tính tuổi khi tốt nghiệp", greet="Ban", name="Khoa", born="2008", y="2030"),
    dict(what="đăng ký thi bằng lái", greet="Xin chao", name="Hung", born="2007", y="2026"),
    dict(what="làm hồ sơ hưu trí", greet="Kinh chao", name="Bac Tam", born="1966", y="2026"),
  ])

T("r4a.2", "code", "t4a", "Nhập số lượng tính tiền: {{item}}", 1,
  task="Hỏi người dùng mua bao nhiêu {{unit}} {{item}} (giá `{{price}}` đồng/{{unit}}), rồi in tổng tiền.",
  expect="So {{unit}} {{item}}: [[{{qty}}]]\nTong tien: {{total}} dong",
  hints=["`int soLuong = int.Parse(Console.ReadLine());`"],
  sol='const int Gia = {{price}};\nConsole.Write("So {{unit}} {{item}}: ");\nint soLuong = int.Parse(Console.ReadLine());\nConsole.WriteLine($"Tong tien: {soLuong * Gia} dong");',
  derive=lambda r: dict(total=int(r["qty"]) * int(r["price"])),
  rows=[
    dict(item="banh bao", unit="cai", price="15000", qty="6"),
    dict(item="nuoc suoi", unit="chai", price="8000", qty="12"),
    dict(item="ve cong vien", unit="ve", price="120000", qty="4"),
    dict(item="giay A4", unit="ram", price="75000", qty="5"),
    dict(item="cam sanh", unit="kg", price="32000", qty="3"),
    dict(item="sua chua", unit="hu", price="7000", qty="16"),
    dict(item="xang", unit="lit", price="23000", qty="4"),
    dict(item="sach giao khoa", unit="cuon", price="18000", qty="9"),
  ])

T("r4a.3", "code", "t4a", "Đổi đơn vị: {{a}} → {{b}}", 1,
  task="Hỏi người dùng số {{a}}, đổi sang {{b}} (1 {{a}} = {{f}} {{b}}) và in kết quả. Đọc bằng `double.Parse`.",
  expect="Nhap so {{a}}: [[{{v}}]]\n{{v}} {{a}} = {{res}} {{b}}",
  hints=["`double x = double.Parse(Console.ReadLine());` rồi nhân với {{f}}."],
  sol='Console.Write("Nhap so {{a}}: ");\ndouble x = double.Parse(Console.ReadLine());\nConsole.WriteLine($"{x} {{a}} = {x * {{f}}} {{b}}");',
  derive=lambda r: dict(res=fmt(float(r["v"]) * float(r["f"]))),
  rows=[
    dict(a="km", b="m", f="1000", v="21"),
    dict(a="gio", b="phut", f="60", v="7"),
    dict(a="inch", b="cm", f="2.54", v="15"),
    dict(a="USD", b="VND", f="25400", v="35"),
    dict(a="dam", b="km", f="1.609", v="10"),
    dict(a="pound", b="kg", f="0.45", v="200"),
    dict(a="ngay", b="gio", f="24", v="45"),
  ])

T("r4a.4", "code", "t4a", "Ép kiểu và làm tròn: {{what}}", 2,
  task=("Hỏi {{q1}} và {{q2}} (số nguyên), tính trung bình kiểu `double`. In trung bình, phần nguyên bằng `(int)` (cắt bỏ phần lẻ) và số làm tròn bằng `Convert.ToInt32`."),
  expect="{{q1}}: [[{{a}}]]\n{{q2}}: [[{{b}}]]\nTrung binh: {{avg}}\n(int): {{cut}}\nConvert.ToInt32: {{rnd}}",
  hints=["`double tb = (double)tong / so;`", "`(int)tb` cắt bỏ phần lẻ; `Convert.ToInt32(tb)` làm tròn."],
  sol='Console.Write("{{q1}}: ");\nint tong = int.Parse(Console.ReadLine());\nConsole.Write("{{q2}}: ");\nint so = int.Parse(Console.ReadLine());\ndouble tb = (double)tong / so;\nConsole.WriteLine($"Trung binh: {tb}");\nConsole.WriteLine($"(int): {(int)tb}");\nConsole.WriteLine($"Convert.ToInt32: {Convert.ToInt32(tb)}");',
  derive=lambda r: dict(avg=fmt(int(r["a"]) / int(r["b"])), cut=int(int(r["a"]) / int(r["b"])), rnd=round(int(r["a"]) / int(r["b"]))),
  rows=[
    dict(what="km mỗi ngày", q1="Tong so km", a="47", q2="So ngay", b="5"),
    dict(what="điểm trung bình", q1="Tong diem", a="38", q2="So bai", b="5"),
    dict(what="phút mỗi bài", q1="Tong so phut", a="77", q2="So bai", b="4"),
    dict(what="trang mỗi ngày", q1="Tong so trang", a="123", q2="So ngay", b="10"),
    dict(what="tiền mỗi người", q1="Tong tien (nghin)", a="1385", q2="So nguoi", b="4"),
    dict(what="khách mỗi giờ", q1="Tong so khach", a="211", q2="So gio", b="8"),
    dict(what="lít mỗi lần đổ xăng", q1="Tong so lit", a="94", q2="So lan", b="5"),
  ])

T("r4a.5", "fix", "t4a", "Sửa lỗi quên Parse: {{what}}", 1,
  task="Chương trình {{what}} không chạy được: Rider báo không thể gán `string` cho `int`. Sửa 2 dòng đọc dữ liệu.",
  starter='Console.Write("{{p1}}: ");\nint a = Console.ReadLine();\nConsole.Write("{{p2}}: ");\nint b = Console.ReadLine();\nConsole.WriteLine($"{{label}}: {a {{op}} b}");',
  expect="{{p1}}: [[{{a}}]]\n{{p2}}: [[{{b}}]]\n{{label}}: {{res}}",
  hints=["Bọc `Console.ReadLine()` trong `int.Parse( ... )`."],
  sol='Console.Write("{{p1}}: ");\nint a = int.Parse(Console.ReadLine());\nConsole.Write("{{p2}}: ");\nint b = int.Parse(Console.ReadLine());\nConsole.WriteLine($"{{label}}: {a {{op}} b}");',
  derive=lambda r: dict(res=eval(f'{r["a"]} {r["op"]} {r["b"]}')),
  rows=[
    dict(what="cộng điểm hai hiệp", p1="Hiep 1", p2="Hiep 2", label="Tong diem", op="+", a="45", b="52"),
    dict(what="tính tiền thối", p1="Khach dua", p2="Tien hang", label="Tien thoi", op="-", a="500000", b="365000"),
    dict(what="tính diện tích", p1="Chieu dai", p2="Chieu rong", label="Dien tich", op="*", a="12", b="9"),
    dict(what="tính chênh lệch nhiệt độ", p1="Ban ngay", p2="Ban dem", label="Chenh lech", op="-", a="34", b="25"),
    dict(what="tính tổng khách", p1="Ca sang", p2="Ca chieu", label="Tong khach", op="+", a="138", b="167"),
    dict(what="tính tổng tiền thuê", p1="So ngay", p2="Gia moi ngay", label="Tien thue", op="*", a="3", b="450000"),
    dict(what="tính số hàng còn", p1="Nhap ve", p2="Da ban", label="Con lai", op="-", a="240", b="187"),
  ])

T("r4a.6", "code", "t4a", "Máy tính hai số: {{what}}", 2,
  task="Hỏi {{p1}} và {{p2}}, in kết quả 5 phép tính `+ - * / %` (chia nguyên) như dưới.",
  expect="{{p1}}: [[{{a}}]]\n{{p2}}: [[{{b}}]]\n{{a}} + {{b}} = {{s}}\n{{a}} - {{b}} = {{d}}\n{{a}} * {{b}} = {{m}}\n{{a}} / {{b}} = {{q}}\n{{a}} % {{b}} = {{r}}",
  hints=["Đọc hai số bằng `int.Parse`, mỗi phép tính một dòng `$\"{a} + {b} = {a + b}\"`."],
  sol='Console.Write("{{p1}}: ");\nint a = int.Parse(Console.ReadLine());\nConsole.Write("{{p2}}: ");\nint b = int.Parse(Console.ReadLine());\nConsole.WriteLine($"{a} + {b} = {a + b}");\nConsole.WriteLine($"{a} - {b} = {a - b}");\nConsole.WriteLine($"{a} * {b} = {a * b}");\nConsole.WriteLine($"{a} / {b} = {a / b}");\nConsole.WriteLine($"{a} % {b} = {a % b}");',
  derive=lambda r: dict(s=int(r["a"]) + int(r["b"]), d=int(r["a"]) - int(r["b"]), m=int(r["a"]) * int(r["b"]), q=int(r["a"]) // int(r["b"]), r=int(r["a"]) % int(r["b"])),
  rows=[dict(what=w, p1=p1, p2=p2, a=a, b=b) for w, p1, p2, a, b in [
    ("số táo và số giỏ", "So tao", "So gio", "53", "6"), ("số phút và 60", "So phut", "Chia cho", "135", "60"),
    ("hai số bất kỳ", "So thu nhat", "So thu hai", "100", "7"), ("số học viên và số nhóm", "Hoc vien", "So nhom", "29", "4"),
    ("số ngày và 7", "So ngay", "Chia cho", "45", "7"), ("số trang và số chương", "So trang", "So chuong", "312", "11"),
    ("số tiền và mệnh giá", "So tien (nghin)", "Menh gia", "950", "200")]])

T("r4a.7", "code", "t4a", "Nhập phút đổi ra giờ: {{what}}", 2,
  task="Hỏi {{what}} (số phút), in ra dạng giờ và phút.",
  expect="{{prompt}}: [[{{m}}]]\n{{label}}: {{h}} gio {{mm}} phut",
  hints=["Giờ = `phut / 60`, phút còn lại = `phut % 60`."],
  sol='Console.Write("{{prompt}}: ");\nint phut = int.Parse(Console.ReadLine());\nConsole.WriteLine($"{{label}}: {phut / 60} gio {phut % 60} phut");',
  derive=lambda r: dict(h=int(r["m"]) // 60, mm=int(r["m"]) % 60),
  rows=[dict(what=w, prompt=p, label=l, m=m) for w, p, l, m in [
    ("thời gian chơi game trong tuần", "So phut choi game", "Ban da choi", "437"), ("thời lượng cuộc gọi", "Phut goi", "Thoi luong", "95"),
    ("thời gian học", "Phut hoc", "Da hoc", "250"), ("thời gian chạy bộ", "Phut chay", "Da chay", "72"),
    ("thời gian bay", "Phut bay", "Chuyen bay", "165"), ("thời lượng podcast", "Phut podcast", "Do dai", "128"),
    ("thời gian chờ", "Phut cho", "Da cho", "61")]])

T("r4a.8", "code", "t4a", "Còn thiếu bao nhiêu: {{what}}", 1,
  task="Hỏi tên và {{q}} hiện tại. Mục tiêu là `{{goal}}`. In câu cho biết còn thiếu bao nhiêu, và đã đạt bao nhiêu phần trăm (số nguyên: nhân 100 trước rồi chia).",
  expect="Ten: [[{{name}}]]\n{{q}}: [[{{cur}}]]\n{{name}} con thieu {{miss}} {{u}} de dat {{goal}}.\nDa dat {{pct}}% muc tieu.",
  hints=["Phần trăm nguyên: `hienTai * 100 / MucTieu`."],
  sol='const int MucTieu = {{goal}};\nConsole.Write("Ten: ");\nstring ten = Console.ReadLine();\nConsole.Write("{{q}}: ");\nint hienTai = int.Parse(Console.ReadLine());\nConsole.WriteLine($"{ten} con thieu {MucTieu - hienTai} {{u}} de dat {MucTieu}.");\nConsole.WriteLine($"Da dat {hienTai * 100 / MucTieu}% muc tieu.");',
  derive=lambda r: dict(miss=int(r["goal"]) - int(r["cur"]), pct=int(r["cur"]) * 100 // int(r["goal"])),
  rows=[
    dict(what="bước chân", q="So buoc", u="buoc", goal="10000", name="Andrew", cur="6380"),
    dict(what="điểm thưởng", q="Diem", u="diem", goal="5000", name="Mai", cur="3725"),
    dict(what="tiền tiết kiệm", q="Da tiet kiem (nghin)", u="nghin", goal="20000", name="Tuan", cur="12450"),
    dict(what="số trang", q="Trang da doc", u="trang", goal="500", name="Lan", cur="318"),
    dict(what="lượt theo dõi", q="Follower", u="follower", goal="1000", name="Kenh TechMAG", cur="742"),
    dict(what="km chạy trong tháng", q="So km", u="km", goal="100", name="Hung", cur="64"),
    dict(what="giờ tình nguyện", q="So gio", u="gio", goal="120", name="Vy", cur="85"),
  ])

# ============ t4b ============
T("r4b.1", "code", "t4b", "Thử chuyển số an toàn: {{what}}", 2,
  task="Hỏi {{what}}. Dùng `int.TryParse` để thử chuyển, in kết quả `True/False` và giá trị nhận được (không crash dù người dùng gõ chữ).",
  expect="{{p}}: [[{{typed}}]]\nHop le: {{ok}}\nGia tri: {{val}}",
  hints=["`bool ok = int.TryParse(Console.ReadLine(), out int so);`", "Khi chuyển thất bại, `so` nhận giá trị 0."],
  sol='Console.Write("{{p}}: ");\nbool ok = int.TryParse(Console.ReadLine(), out int so);\nConsole.WriteLine($"Hop le: {ok}");\nConsole.WriteLine($"Gia tri: {so}");',
  derive=lambda r: dict(ok="True" if r["typed"].lstrip("-").isdigit() else "False", val=int(r["typed"]) if r["typed"].lstrip("-").isdigit() else 0),
  rows=[
    dict(what="số vé muốn đặt", p="So ve", typed="4"),
    dict(what="tuổi", p="Tuoi", typed="hai muoi"),
    dict(what="số lượng hàng", p="So luong", typed="12a"),
    dict(what="số phòng", p="So phong", typed="1208"),
    dict(what="mã giảm giá", p="Ma so", typed="SALE50"),
    dict(what="nhiệt độ", p="Nhiet do", typed="-5"),
    dict(what="số người", p="So nguoi", typed="ba"),
    dict(what="năm sinh", p="Nam sinh", typed="1995"),
  ])

T("r4b.2", "code", "t4b", "Định dạng tiền: {{what}}", 1,
  task="{{what}}: `{{qty}}` × `{{price}}` đồng. In đơn giá và thành tiền với **dấu phân cách hàng nghìn** (`:N0`).",
  expect="Don gia: {{p}} dong\nThanh tien: {{t}} dong",
  hints=["`$\"{gia:N0}\"` — máy đặt vùng Việt Nam sẽ in dấu chấm thay dấu phẩy, vẫn đúng."],
  sol='int soLuong = {{qty}};\nint gia = {{price}};\nConsole.WriteLine($"Don gia: {gia:N0} dong");\nConsole.WriteLine($"Thanh tien: {soLuong * gia:N0} dong");',
  derive=lambda r: dict(p=n0(int(r["price"])), t=n0(int(r["qty"]) * int(r["price"]))),
  rows=[dict(what=w, qty=q, price=p) for w, q, p in [
    ("Laptop văn phòng", "3", "15490000"), ("Vé máy bay", "4", "1890000"), ("Bàn làm việc", "6", "2350000"), ("Máy lọc nước", "2", "7990000"),
    ("Điện thoại", "5", "8990000"), ("Ghế công thái học", "10", "3200000"), ("Tủ lạnh", "2", "12500000")]])

T("r4b.3", "code", "t4b", "Hai chữ số thập phân: {{what}}", 1,
  task="{{what}}: tổng `{{a}}` chia cho `{{b}}`. In kết quả với **đúng 2 chữ số thập phân** bằng `:F2`.",
  expect="{{label}}: {{res}}",
  hints=["`$\"{ketQua:F2}\"` — nhớ chia số thực: `(double)tong / so`."],
  sol='int tong = {{a}};\nint so = {{b}};\ndouble ketQua = (double)tong / so;\nConsole.WriteLine($"{{label}}: {ketQua:F2}");',
  derive=lambda r: dict(res=f2(int(r["a"]) / int(r["b"]))),
  rows=[dict(what=w, a=a, b=b, label=l) for w, a, b, l in [
    ("Giá mỗi lít", "236000", "9", "Gia/lit"), ("Điểm trung bình", "47", "6", "Diem TB"), ("Tốc độ (km/h)", "350", "4", "Toc do"),
    ("Chi phí mỗi người", "1000000", "6", "Moi nguoi"), ("Lượt xem mỗi ngày", "12345", "7", "Luot xem/ngay"), ("Calo mỗi phần", "2150", "3", "Calo/phan"),
    ("Giờ học mỗi tuần", "25", "4", "Gio/tuan")]])

T("r4b.4", "code", "t4b", "Bảng căn cột: {{what}}", 2,
  task="In bảng {{what}} 4 dòng như dưới: cột tên **căn trái rộng 12** (`{ten,-12}`), cột số **căn phải rộng 6** (`{so,6}`).",
  expect="{{H1}}{{H2}}\n{{R1}}\n{{R2}}\n{{R3}}",
  hints=["Lưu chữ vào biến trước rồi định dạng: `string ten = \"{{a}}\"; int so = {{na}};` → `$\"{ten,-12}{so,6}\"`."],
  sol='string h1 = "{{h1}}", h2 = "{{h2}}";\nConsole.WriteLine($"{h1,-12}{h2,6}");\nstring a = "{{a}}", b = "{{b}}", c = "{{c}}";\nint na = {{na}}, nb = {{nb}}, nc = {{nc}};\nConsole.WriteLine($"{a,-12}{na,6}");\nConsole.WriteLine($"{b,-12}{nb,6}");\nConsole.WriteLine($"{c,-12}{nc,6}");',
  derive=lambda r: dict(H1=f"{r['h1']:<12}", H2=f"{r['h2']:>6}", R1=f"{r['a']:<12}{r['na']:>6}", R2=f"{r['b']:<12}{r['nb']:>6}", R3=f"{r['c']:<12}{r['nc']:>6}"),
  rows=[
    dict(what="tồn kho", h1="Mat hang", h2="SL", a="But bi", na="120", b="So tay", nb="45", c="Thuoc ke", nc="8"),
    dict(what="điểm thi", h1="Hoc vien", h2="Diem", a="An", na="9", b="Binh", nb="10", c="Chi", nc="7"),
    dict(what="doanh số", h1="Nhan vien", h2="Don", a="Hoa", na="152", b="Tuan", nb="98", c="Linh", nc="1204"),
    dict(what="số khách", h1="Chi nhanh", h2="Khach", a="Quan 1", na="830", b="Thu Duc", nb="415", c="Go Vap", nc="77"),
    dict(what="lượt tải", h1="Ung dung", h2="Luot", a="GhiChu", na="5400", b="LichHoc", nb="312", c="ChiTieu", nc="18"),
    dict(what="tiến độ đọc", h1="Sach", h2="Trang", a="Sapiens", na="512", b="Atomic", nb="320", c="Deep Work", nc="96"),
    dict(what="huy chương", h1="Doan", h2="HCV", a="Viet Nam", na="58", b="Thai Lan", nb="105", c="Lao", nc="2"),
  ])

T("r4b.5", "code", "t4b", "Phần trăm: {{what}}", 2,
  task="{{what}}: đạt `{{a}}` trên tổng `{{b}}`. Tính tỉ lệ kiểu `double` rồi in dạng phần trăm 1 chữ số lẻ bằng `:P1`.",
  expect="{{label}}: {{res}}",
  hints=["Tỉ lệ = `(double)a / b` (ví dụ 0.85); `:P1` tự nhân 100 và thêm dấu %."],
  sol='int a = {{a}};\nint b = {{b}};\ndouble tiLe = (double)a / b;\nConsole.WriteLine($"{{label}}: {tiLe:P1}");',
  derive=lambda r: dict(res=f"{int(r['a']) / int(r['b']) * 100:.1f}%"),
  rows=[dict(what=w, a=a, b=b, label=l) for w, a, b, l in [
    ("Bài tập đã làm", "37", "50", "Hoan thanh"), ("Khách hài lòng", "412", "480", "Hai long"), ("Pin còn", "1950", "5000", "Pin"),
    ("Câu trả lời đúng", "23", "30", "Ty le dung"), ("Vé đã bán", "289", "350", "Lap day"), ("Ngày đi tập", "19", "31", "Chuyen can"),
    ("Đơn đúng hẹn", "943", "1000", "Dung hen")]])

T("r4b.6", "code", "t4b", "Nhập an toàn rồi tính: {{what}}", 2,
  task="Hỏi {{what}} bằng `int.TryParse`. In giá trị đọc được và **gấp {{k}} lần** giá trị đó. (Nếu gõ sai, giá trị là 0 và chương trình vẫn chạy.)",
  expect="{{p}}: [[{{typed}}]]\nDoc duoc: {{v}}\nGap {{k}}: {{vk}}",
  hints=["`int.TryParse(Console.ReadLine(), out int so);` — không cần dùng kết quả true/false ở bài này."],
  sol='Console.Write("{{p}}: ");\nint.TryParse(Console.ReadLine(), out int so);\nConsole.WriteLine($"Doc duoc: {so}");\nConsole.WriteLine($"Gap {{k}}: {so * {{k}}}");',
  derive=lambda r: dict(v=int(r["typed"]) if r["typed"].isdigit() else 0, vk=(int(r["typed"]) if r["typed"].isdigit() else 0) * int(r["k"])),
  rows=[
    dict(what="số phần ăn", p="So phan", typed="3", k="2"),
    dict(what="số giờ làm", p="So gio", typed="tam", k="3"),
    dict(what="số km", p="So km", typed="15", k="4"),
    dict(what="số ly", p="So ly", typed="2ly", k="5"),
    dict(what="số trang", p="So trang", typed="40", k="3"),
    dict(what="số vé", p="So ve", typed="7", k="10"),
    dict(what="số bước", p="So buoc", typed="1000", k="7"),
  ])

T("r4b.7", "code", "t4b", "Bảng giá căn phải: {{what}}", 2,
  task="In bảng giá {{what}}: tên món **căn trái rộng 14**, giá **căn phải rộng 12 có dấu phân cách nghìn** (`{gia,12:N0}`).",
  expect="{{R1}}\n{{R2}}\n{{R3}}",
  hints=["Căn lề và định dạng ghép được: `{gia,12:N0}`."],
  sol='string a = "{{a}}", b = "{{b}}", c = "{{c}}";\nint pa = {{pa}}, pb = {{pb}}, pc = {{pc}};\nConsole.WriteLine($"{a,-14}{pa,12:N0}");\nConsole.WriteLine($"{b,-14}{pb,12:N0}");\nConsole.WriteLine($"{c,-14}{pc,12:N0}");',
  derive=lambda r: dict(R1=f"{r['a']:<14}{n0(int(r['pa'])):>12}", R2=f"{r['b']:<14}{n0(int(r['pb'])):>12}", R3=f"{r['c']:<14}{n0(int(r['pc'])):>12}"),
  rows=[
    dict(what="đồ điện tử", a="Tai nghe", pa="1290000", b="Chuot", pb="350000", c="Man hinh", pc="4590000"),
    dict(what="nội thất", a="Sofa", pa="12900000", b="Ban tra", pb="2100000", c="Ke sach", pc="890000"),
    dict(what="khóa học", a="C# co ban", pa="1500000", b="SQL", pb="990000", c="Unity 2D", pc="3000000"),
    dict(what="vé máy bay", a="Ha Noi", pa="1650000", b="Da Nang", pb="980000", c="Phu Quoc", pc="2250000"),
    dict(what="đồ gia dụng", a="Noi com", pa="1190000", b="Am sieu toc", pb="390000", c="May xay", pc="1750000"),
    dict(what="gói du lịch", a="Sa Pa 3N", pa="4990000", b="Hue 2N", pb="2790000", c="Con Dao 4N", pc="9500000"),
    dict(what="thiết bị văn phòng", a="May in", pa="3690000", b="May huy giay", pb="2450000", c="Den ban", pc="420000"),
  ])

# ============ Tong hop Level 4 ============
def rcpt(r):
    ta = int(r["qa"]) * int(r["pa"]); tb = int(r["qb"]) * int(r["pb"])
    return dict(L1=f"{r['a']:<12}{r['qa']:>4}{n0(ta):>12}", L2=f"{r['b']:<12}{r['qb']:>4}{n0(tb):>12}",
                L3=f"{'Tong':<16}{n0(ta + tb):>12}")

T("r4x.1", "code", "t4a+t4b", "Tổng hợp L4 · Phiếu mua hàng {{shop}}", 3,
  task=("Cửa hàng {{shop}} bán `{{a}}` giá `{{pa}}` và `{{b}}` giá `{{pb}}` (dùng `const`). Hỏi số lượng mỗi món (đọc an toàn bằng `int.TryParse`), rồi in phiếu căn cột:\n"
        "- Tên món căn trái 12, số lượng căn phải 4, thành tiền căn phải 12 có `:N0`.\n- Dòng Tong: chữ `Tong` căn trái 16, tổng tiền căn phải 12 có `:N0`."),
  expect="So {{a}}: [[{{qa}}]]\nSo {{b}}: [[{{qb}}]]\n{{L1}}\n{{L2}}\n{{L3}}",
  hints=["Lưu tên món vào biến: `string tenA = \"{{a}}\";` rồi `$\"{tenA,-12}{slA,4}{slA * GiaA,12:N0}\"`."],
  sol=('const int GiaA = {{pa}};\nconst int GiaB = {{pb}};\nConsole.Write("So {{a}}: ");\nint.TryParse(Console.ReadLine(), out int slA);\nConsole.Write("So {{b}}: ");\nint.TryParse(Console.ReadLine(), out int slB);\n'
       'string tenA = "{{a}}", tenB = "{{b}}", tong = "Tong";\nConsole.WriteLine($"{tenA,-12}{slA,4}{slA * GiaA,12:N0}");\nConsole.WriteLine($"{tenB,-12}{slB,4}{slB * GiaB,12:N0}");\nConsole.WriteLine($"{tong,-16}{slA * GiaA + slB * GiaB,12:N0}");'),
  derive=rcpt,
  rows=[
    dict(shop="Cafe Gio", a="Bac xiu", pa="29000", b="Banh mi", pb="25000", qa="3", qb="2"),
    dict(shop="Van phong pham", a="Giay A4", pa="75000", b="But bi", pb="5000", qa="4", qb="20"),
    dict(shop="Trai cay Xanh", a="Xoai", pa="45000", b="Nho", pb="120000", qa="2", qb="3"),
    dict(shop="Pizza 4P", a="Pizza", pa="189000", b="Nuoc ngot", pb="25000", qa="2", qb="4"),
    dict(shop="Nha sach Mot", a="Sach C#", pa="150000", b="So tay", pb="35000", qa="1", qb="6"),
    dict(shop="Dien may An", a="Bong den", pa="89000", b="O cam", pb="145000", qa="10", qb="3"),
    dict(shop="Tiem banh Mai", a="Banh kem", pa="320000", b="Nen", pb="12000", qa="1", qb="5"),
  ])

T("r4x.2", "code", "t3b+t4a+t4b", "Tổng hợp L4 · Chỉ số BMI của {{name}}", 3,
  task=("Hỏi cân nặng (kg) và chiều cao (cm) — số nguyên. Tính BMI = cân nặng / (chiều cao mét)², với chiều cao mét = cm / 100.0. In:\n"
        "- BMI với 1 chữ số lẻ (`:F1`)\n- Cân nặng lý tưởng ở BMI 22 = 22 × (chiều cao mét)², làm tròn 1 chữ số bằng `Math.Round`\n"
        "- Chênh lệch so với lý tưởng (trị tuyệt đối, `:F1`)"),
  expect="Ten: [[{{name}}]]\nCan nang (kg): [[{{kg}}]]\nChieu cao (cm): [[{{cm}}]]\nBMI cua {{name}}: {{bmi}}\nCan nang ly tuong: {{ideal}} kg\nChenh lech: {{diff}} kg",
  hints=["`double m = cm / 100.0;` rồi `double bmi = kg / (m * m);`", "Lý tưởng: `Math.Round(22 * m * m, 1)`; chênh lệch: `Math.Abs(kg - lyTuong)`."],
  sol=('Console.Write("Ten: ");\nstring ten = Console.ReadLine();\nConsole.Write("Can nang (kg): ");\nint kg = int.Parse(Console.ReadLine());\nConsole.Write("Chieu cao (cm): ");\nint cm = int.Parse(Console.ReadLine());\n'
       'double m = cm / 100.0;\ndouble bmi = kg / (m * m);\ndouble lyTuong = Math.Round(22 * m * m, 1);\n'
       'Console.WriteLine($"BMI cua {ten}: {bmi:F1}");\nConsole.WriteLine($"Can nang ly tuong: {lyTuong} kg");\nConsole.WriteLine($"Chenh lech: {Math.Abs(kg - lyTuong):F1} kg");'),
  derive=lambda r: (lambda m, kg: dict(bmi=f"{kg / (m * m):.1f}", ideal=fmt(round(22 * m * m, 1)), diff=f"{abs(kg - round(22 * m * m, 1)):.1f}"))(int(r["cm"]) / 100.0, int(r["kg"])),
  rows=[
    dict(name="Andrew", kg="72", cm="175"), dict(name="Mai", kg="50", cm="158"), dict(name="Tuan", kg="85", cm="170"),
    dict(name="Lan", kg="47", cm="162"), dict(name="Hung", kg="68", cm="181"), dict(name="Vy", kg="55", cm="165"), dict(name="Khoa", kg="90", cm="183"),
  ])
