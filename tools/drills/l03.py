"""Level 3 - Toan tu va bieu thuc: t3a (so hoc, chia nguyen, %), t3b (gan ket hop, ++/--, Math)"""
import math
from lib import T

def fmt(x):
    """so -> chuoi giong .NET in double (rut gon)"""
    if float(x).is_integer(): return str(int(x))
    return repr(float(x))

# ============ t3a ============
T("r3a.1", "code", "t3a", "Chia đều: {{what}}", 1,
  task="Có `{{n}}` {{item}} chia đều cho `{{k}}` {{who}}. Tạo 2 biến `int`, rồi in mỗi {{who}} được bao nhiêu {{item}} và còn dư bao nhiêu (dùng `/` và `%`).",
  expect="Moi {{who}} duoc: {{q}} {{item}}\nCon du: {{r}} {{item}}",
  hints=["Chia hai số nguyên `{{n}} / {{k}}` cho phần nguyên; `{{n}} % {{k}}` cho phần dư."],
  sol='int tong = {{n}};\nint soPhan = {{k}};\nConsole.WriteLine($"Moi {{who}} duoc: {tong / soPhan} {{item}}");\nConsole.WriteLine($"Con du: {tong % soPhan} {{item}}");',
  derive=lambda r: dict(q=int(r["n"]) // int(r["k"]), r=int(r["n"]) % int(r["k"])),
  rows=[
    dict(what="kẹo cho các bé", n="47", item="cai keo", k="6", who="be"),
    dict(what="sách lên kệ", n="125", item="cuon sach", k="8", who="ke"),
    dict(what="trứng vào hộp", n="100", item="qua trung", k="12", who="hop"),
    dict(what="học viên vào nhóm", n="38", item="hoc vien", k="5", who="nhom"),
    dict(what="tiền thưởng", n="1000", item="nghin dong", k="7", who="nguoi"),
    dict(what="lon nước vào thùng", n="250", item="lon", k="24", who="thung"),
    dict(what="ghế vào bàn tiệc", n="95", item="ghe", k="10", who="ban"),
    dict(what="viên gạch mỗi hàng", n="333", item="vien gach", k="9", who="hang"),
  ])

T("r3a.2", "code", "t3a", "Đổi thời gian: {{what}}", 2,
  task="{{what}} dài `{{total}}` {{u}}. Dùng `/` và `%` để đổi ra dạng `{{big}} va {{small}}` như kết quả.",
  expect="{{label}}: {{a}} {{big}} {{b}} {{small}}",
  hints=["Số {{big}} = `{{total}} / {{f}}`; số {{small}} còn lại = `{{total}} % {{f}}`."],
  sol='int tong = {{total}};\nConsole.WriteLine($"{{label}}: {tong / {{f}}} {{big}} {tong % {{f}}} {{small}}");',
  derive=lambda r: dict(a=int(r["total"]) // int(r["f"]), b=int(r["total"]) % int(r["f"])),
  rows=[
    dict(what="Video bài giảng", total="487", u="giây", f="60", big="phut", small="giay", label="Thoi luong"),
    dict(what="Chuyến bay", total="135", u="phút", f="60", big="gio", small="phut", label="Thoi gian bay"),
    dict(what="Bộ phim", total="148", u="phút", f="60", big="gio", small="phut", label="Phim dai"),
    dict(what="Kỳ nghỉ", total="23", u="ngày", f="7", big="tuan", small="ngay", label="Nghi"),
    dict(what="Bài chạy bộ", total="2735", u="giây", f="60", big="phut", small="giay", label="Thoi gian chay"),
    dict(what="Dự án", total="40", u="tháng", f="12", big="nam", small="thang", label="Thoi gian du an"),
    dict(what="Ca trực", total="610", u="phút", f="60", big="gio", small="phut", label="Ca truc"),
    dict(what="Hợp đồng", total="100", u="ngày", f="30", big="thang", small="ngay", label="Hop dong (thang 30 ngay)"),
  ])

def avg4(r):
    a = [int(r[k]) for k in ("a", "b", "c", "d")]
    return dict(sum=sum(a), avg=fmt(sum(a) / 4))

T("r3a.3", "code", "t3a", "Trung bình có phần lẻ: {{what}}", 2,
  task="Tính trung bình {{what}} của 4 giá trị `{{a}}, {{b}}, {{c}}, {{d}}` (kiểu `int`). Kết quả phải **giữ phần lẻ**, không bị cắt thành số nguyên.",
  expect="Tong: {{sum}}\nTrung binh: {{avg}}",
  hints=["`int / int` sẽ bỏ phần lẻ. Chia cho `4.0` (hoặc ép `(double)`) để ra số thực."],
  sol='int a = {{a}}, b = {{b}}, c = {{c}}, d = {{d}};\nint tong = a + b + c + d;\nConsole.WriteLine($"Tong: {tong}");\nConsole.WriteLine($"Trung binh: {tong / 4.0}");',
  derive=avg4,
  rows=[
    dict(what="điểm 4 bài kiểm tra", a="7", b="8", c="9", d="7"),
    dict(what="số giờ ngủ 4 đêm", a="6", b="7", c="5", d="8"),
    dict(what="km chạy 4 buổi", a="5", b="8", c="6", d="10"),
    dict(what="số khách 4 ngày", a="120", b="95", c="143", d="110"),
    dict(what="nhiệt độ 4 thời điểm", a="26", b="31", c="33", d="29"),
    dict(what="số trang đọc 4 ngày", a="30", b="25", c="41", d="17"),
    dict(what="lượt like 4 bài đăng", a="230", b="415", c="198", d="302"),
  ])

def digits(r):
    n = int(r["n"])
    return dict(h=n // 100, t=n // 10 % 10, u=n % 10, s=n // 100 + n // 10 % 10 + n % 10)

T("r3a.4", "code", "t3a", "Tách chữ số: {{what}}", 2,
  task="{{what}} là số `{{n}}`. Dùng `/` và `%` để tách chữ số hàng trăm, chục, đơn vị, rồi tính tổng các chữ số.",
  expect="Hang tram: {{h}}\nHang chuc: {{t}}\nHang don vi: {{u}}\nTong chu so: {{s}}",
  hints=["Hàng đơn vị: `n % 10`. Hàng trăm: `n / 100`.", "Hàng chục: bỏ chữ số cuối rồi lấy chữ số cuối: `n / 10 % 10`."],
  sol='int n = {{n}};\nint tram = n / 100;\nint chuc = n / 10 % 10;\nint donVi = n % 10;\nConsole.WriteLine($"Hang tram: {tram}");\nConsole.WriteLine($"Hang chuc: {chuc}");\nConsole.WriteLine($"Hang don vi: {donVi}");\nConsole.WriteLine($"Tong chu so: {tram + chuc + donVi}");',
  derive=digits,
  rows=[dict(what=w, n=n) for w, n in [("Số phòng khách sạn", "517"), ("Mã vé", "284"), ("Số nhà", "963"), ("Mã bàn", "408"), ("Số báo danh", "735"), ("Mã kệ hàng", "190"), ("Số xe buýt", "152"), ("Mã giảm giá", "876")]])

T("r3a.5", "fix", "t3a", "Sửa lỗi chia nguyên: {{what}}", 2,
  task="Chương trình tính tỉ lệ {{what}} (%) nhưng luôn in `0`. Sửa dòng tính `tiLe` để in đúng. Gợi ý thứ tự: **nhân với `100.0` trước, chia sau**.",
  starter='int {{n1}} = {{a}};\nint {{n2}} = {{b}};\ndouble tiLe = {{n1}} / {{n2}} * 100;\nConsole.WriteLine($"Ti le: {tiLe}%");',
  expect="Ti le: {{p}}%",
  hints=["`{{n1}} / {{n2}}` là chia hai số nguyên → ra 0. Cần ít nhất một vế là số thực.", "Viết `{{n1}} * 100.0 / {{n2}}`."],
  sol='int {{n1}} = {{a}};\nint {{n2}} = {{b}};\ndouble tiLe = {{n1}} * 100.0 / {{n2}};\nConsole.WriteLine($"Ti le: {tiLe}%");',
  derive=lambda r: dict(p=fmt(int(r["a"]) * 100.0 / int(r["b"]))),
  rows=[
    dict(what="câu trả lời đúng", n1="soCauDung", a="17", n2="tongSoCau", b="20"),
    dict(what="khách quay lại", n1="khachQuayLai", a="45", n2="tongKhach", b="60"),
    dict(what="đơn giao đúng hẹn", n1="donDungHen", a="7", n2="tongDon", b="8"),
    dict(what="ngày đi học đủ", n1="ngayCoMat", a="33", n2="tongNgay", b="40"),
    dict(what="sản phẩm đạt chuẩn", n1="sanPhamDat", a="188", n2="tongSanPham", b="200"),
    dict(what="vé đã bán", n1="veDaBan", a="9", n2="tongVe", b="12"),
    dict(what="pin còn lại", n1="mAhConLai", a="1300", n2="dungLuong", b="5200"),
  ])

T("r3a.6", "code", "t3a", "Chẵn lẻ và chữ số cuối: {{what}}", 1,
  task="Với {{what}} `{{n}}`, in 3 dòng: số dư khi chia cho 2 (0 là chẵn, 1 là lẻ), chữ số cuối, và số còn lại sau khi bỏ chữ số cuối.",
  expect="{{n}} % 2 = {{m2}}\nChu so cuoi: {{last}}\nBo chu so cuoi: {{rest}}",
  hints=["`n % 2`, `n % 10`, `n / 10`."],
  sol='int n = {{n}};\nConsole.WriteLine($"{n} % 2 = {n % 2}");\nConsole.WriteLine($"Chu so cuoi: {n % 10}");\nConsole.WriteLine($"Bo chu so cuoi: {n / 10}");',
  derive=lambda r: dict(m2=int(r["n"]) % 2, last=int(r["n"]) % 10, rest=int(r["n"]) // 10),
  rows=[dict(what=w, n=n) for w, n in [("số thứ tự", "2027"), ("mã đơn", "48316"), ("số điện thoại cuối", "5559"), ("số km", "12804"), ("số tài khoản cuối", "7781"), ("mã nhân viên", "30452"), ("số ghế", "137")]])

T("r3a.7", "fix", "t3a", "Sửa thứ tự phép tính: {{what}}", 2,
  task="Chương trình tính {{what}} bị sai vì quên dấu ngoặc (phép `/` làm trước `+`). Sửa để ra đúng.",
  starter='int {{n1}} = {{a}};\nint {{n2}} = {{b}};\ndouble ketQua = {{n1}} + {{n2}} / 2.0;\nConsole.WriteLine($"{{label}}: {ketQua}");',
  expect="{{label}}: {{res}}",
  hints=["`*` `/` `%` làm trước `+` `-`. Muốn cộng trước thì đặt trong `( )`."],
  sol='int {{n1}} = {{a}};\nint {{n2}} = {{b}};\ndouble ketQua = ({{n1}} + {{n2}}) / 2.0;\nConsole.WriteLine($"{{label}}: {ketQua}");',
  derive=lambda r: dict(res=fmt((int(r["a"]) + int(r["b"])) / 2.0)),
  rows=[
    dict(what="điểm trung bình 2 bài", n1="bai1", a="7", n2="bai2", b="8", label="Diem TB"),
    dict(what="giá trung bình 2 shop", n1="shopA", a="250", n2="shopB", b="275", label="Gia TB (nghin)"),
    dict(what="nhiệt độ trung bình ngày đêm", n1="ngay", a="33", n2="dem", b="24", label="Nhiet do TB"),
    dict(what="tốc độ trung bình 2 chặng", n1="chang1", a="60", n2="chang2", b="45", label="Toc do TB"),
    dict(what="chiều cao trung bình 2 bạn", n1="an", a="168", n2="binh", b="175", label="Chieu cao TB"),
    dict(what="lượt mua trung bình 2 ngày", n1="thu7", a="83", n2="chuNhat", b="96", label="Luot mua TB"),
    dict(what="số bước trung bình 2 ngày", n1="homQua", a="8432", n2="homNay", b="10215", label="Buoc TB"),
  ])

T("r3a.8", "code", "t3a", "Diện tích và chu vi: {{what}}", 1,
  task="{{what}} hình chữ nhật dài `{{a}}` m, rộng `{{b}}` m. In diện tích và chu vi.",
  expect="Dien tich: {{area}} m2\nChu vi: {{per}} m",
  hints=["Diện tích = dài × rộng. Chu vi = (dài + rộng) × 2 — nhớ dấu ngoặc."],
  sol='int dai = {{a}};\nint rong = {{b}};\nConsole.WriteLine($"Dien tich: {dai * rong} m2");\nConsole.WriteLine($"Chu vi: {(dai + rong) * 2} m");',
  derive=lambda r: dict(area=int(r["a"]) * int(r["b"]), per=(int(r["a"]) + int(r["b"])) * 2),
  rows=[dict(what=w, a=a, b=b) for w, a, b in [("Phòng khách", "6", "4"), ("Mảnh vườn", "15", "8"), ("Sân bóng mini", "40", "20"), ("Bể bơi", "25", "12"), ("Kho hàng", "30", "18"), ("Phòng ngủ", "5", "4"), ("Bãi đỗ xe", "50", "35"), ("Sân thượng", "9", "7")]])

# ============ t3b ============
def wallet(r):
    s = int(r["start"]); a = s + int(r["inc"]); b = a - int(r["dec1"]); c = b - int(r["dec2"])
    return dict(x1=a, x2=b, x3=c)

T("r3b.1", "code", "t3b", "Số dư thay đổi: {{what}}", 1,
  task=("{{what}}: ban đầu `{{start}}`. Lần lượt: {{e1}} `{{inc}}`, {{e2}} `{{dec1}}`, {{e3}} `{{dec2}}`. "
        "Dùng `+=` và `-=` để cập nhật **một biến**, in sau mỗi lần."),
  expect="Sau khi {{e1}}: {{x1}}\nSau khi {{e2}}: {{x2}}\nSau khi {{e3}}: {{x3}}",
  hints=["`{{v}} += {{inc}};` nghĩa là `{{v}} = {{v}} + {{inc}};`"],
  sol='int {{v}} = {{start}};\n{{v}} += {{inc}};\nConsole.WriteLine($"Sau khi {{e1}}: {{{v}}}");\n{{v}} -= {{dec1}};\nConsole.WriteLine($"Sau khi {{e2}}: {{{v}}}");\n{{v}} -= {{dec2}};\nConsole.WriteLine($"Sau khi {{e3}}: {{{v}}}");',
  derive=wallet,
  rows=[
    dict(what="Ví tiền", v="vi", start="500000", e1="nhan luong", inc="8000000", e2="tra tien nha", dec1="3500000", e3="di cho", dec2="650000"),
    dict(what="Bồn nước (lít)", v="nuoc", start="200", e1="bom them", inc="300", e2="tuoi cay", dec1="80", e3="giat do", dec2="120"),
    dict(what="Kho áo thun", v="kho", start="120", e1="nhap hang", inc="60", e2="ban online", dec1="45", e3="ban tai shop", dec2="38"),
    dict(what="Điểm game", v="diem", start="1500", e1="thang tran", inc="250", e2="mua vat pham", dec1="400", e3="thua tran", dec2="120"),
    dict(what="Pin điện thoại (%)", v="pin", start="35", e1="sac", inc="50", e2="xem video", dec1="30", e3="choi game", dec2="25"),
    dict(what="Tài khoản tiết kiệm", v="taiKhoan", start="12000000", e1="gui them", inc="3000000", e2="rut mua laptop", dec1="9500000", e3="dong hoc phi", dec2="2500000"),
    dict(what="Số chỗ trống bãi xe", v="choTrong", start="80", e1="xe roi bai", inc="15", e2="xe vao ca sang", dec1="62", e3="xe vao ca trua", dec2="21"),
  ])

T("r3b.2", "code", "t3b", "Định lý Pytago: {{what}}", 2,
  task="{{what}}: hai cạnh góc vuông là `{{a}}` và `{{b}}` ({{u}}). Dùng `Math.Sqrt` và `Math.Pow` để tính cạnh huyền.",
  expect="{{label}}: {{c}} {{u}}",
  hints=["Cạnh huyền = √(a² + b²): `Math.Sqrt(Math.Pow(a, 2) + Math.Pow(b, 2))`."],
  sol='double a = {{a}};\ndouble b = {{b}};\ndouble c = Math.Sqrt(Math.Pow(a, 2) + Math.Pow(b, 2));\nConsole.WriteLine($"{{label}}: {c} {{u}}");',
  derive=lambda r: dict(c=fmt(math.sqrt(int(r["a"]) ** 2 + int(r["b"]) ** 2))),
  rows=[
    dict(what="Cái thang dựa tường cao 4 m, chân thang cách tường 3 m", a="3", b="4", u="m", label="Chieu dai thang"),
    dict(what="Màn hình TV rộng 48, cao 36", a="48", b="36", u="inch", label="Duong cheo"),
    dict(what="Đi bộ 6 km về hướng Bắc rồi 8 km về hướng Đông", a="6", b="8", u="km", label="Khoang cach thang"),
    dict(what="Mảnh đất tam giác vuông", a="5", b="12", u="m", label="Canh huyen"),
    dict(what="Dây diều: diều cao 15 m, người đứng cách 8 m", a="8", b="15", u="m", label="Do dai day"),
    dict(what="Đường chéo phòng 9 x 12", a="9", b="12", u="m", label="Duong cheo phong"),
    dict(what="Cáp néo cột: cột 21 m, chân cáp cách 20 m", a="20", b="21", u="m", label="Chieu dai cap"),
  ])

T("r3b.3", "code", "t3b", "So giá: {{what}}", 1,
  task="{{what}}: nơi A bán `{{a}}`, nơi B bán `{{b}}`. Dùng `Math.Min`, `Math.Max`, `Math.Abs` để in giá rẻ hơn, đắt hơn và chênh lệch (lấy `a - b` rồi trị tuyệt đối).",
  expect="Re hon: {{mn}}\nDat hon: {{mx}}\nChenh lech: {{d}}",
  hints=["`Math.Abs(a - b)` luôn ra số không âm, dù a nhỏ hơn b."],
  sol='int a = {{a}};\nint b = {{b}};\nConsole.WriteLine($"Re hon: {Math.Min(a, b)}");\nConsole.WriteLine($"Dat hon: {Math.Max(a, b)}");\nConsole.WriteLine($"Chenh lech: {Math.Abs(a - b)}");',
  derive=lambda r: dict(mn=min(int(r["a"]), int(r["b"])), mx=max(int(r["a"]), int(r["b"])), d=abs(int(r["a"]) - int(r["b"]))),
  rows=[dict(what=w, a=a, b=b) for w, a, b in [("Tai nghe", "1290000", "1150000"), ("Vé máy bay", "1450000", "1890000"), ("Gói cước", "120000", "99000"), ("Bàn phím", "750000", "820000"), ("Khóa học", "2500000", "1990000"), ("Giày chạy", "2190000", "2350000"), ("Nồi chiên", "1590000", "1490000")]])

T("r3b.4", "code", "t3b", "Đếm ra vào: {{what}}", 1,
  task="{{what}} lúc đầu có `{{s}}` {{unit}}. Lần lượt: 3 {{unit}} vào (mỗi lần `++`), 1 {{unit}} ra (`--`), 2 {{unit}} vào (`++`). In số {{unit}} sau cùng.",
  expect="{{label}} luc dau: {{s}}\n{{label}} sau cung: {{e}}",
  hints=["`dem++;` tăng 1, `dem--;` giảm 1. Viết đủ 6 lệnh theo đúng thứ tự."],
  sol='int dem = {{s}};\nConsole.WriteLine($"{{label}} luc dau: {dem}");\ndem++;\ndem++;\ndem++;\ndem--;\ndem++;\ndem++;\nConsole.WriteLine($"{{label}} sau cung: {dem}");',
  derive=lambda r: dict(e=int(r["s"]) + 4),
  rows=[dict(what=w, s=s, unit=u, label=l) for w, s, u, l in [
    ("Thang máy", "2", "nguoi", "So nguoi"), ("Phòng họp", "5", "nguoi", "So nguoi"), ("Bãi xe", "18", "xe", "So xe"),
    ("Hàng chờ thu ngân", "3", "khach", "So khach"), ("Chuồng gà", "10", "con", "So con"), ("Giỏ hàng", "1", "mon", "So mon"), ("Phòng chờ", "7", "benh nhan", "So benh nhan")]])

T("r3b.5", "code", "t3b", "Làm tròn: {{what}}", 2,
  task="{{what}}: tổng `{{total}}` chia cho `{{n}}`. In kết quả **làm tròn 2 chữ số thập phân** bằng `Math.Round(..., 2)`.",
  expect="{{label}}: {{res}}",
  hints=["Ép số thực trước khi chia: `(double){{total}} / {{n}}` hoặc `{{total}} / {{n}}.0`."],
  sol='int tong = {{total}};\nint so = {{n}};\ndouble ketQua = Math.Round((double)tong / so, 2);\nConsole.WriteLine($"{{label}}: {ketQua}");',
  derive=lambda r: dict(res=fmt(round(int(r["total"]) / int(r["n"]), 2))),
  rows=[
    dict(what="Chia tiền ăn", total="500000", n="3", label="Moi nguoi tra"),
    dict(what="Giá mỗi kg", total="85000", n="6", label="Gia/kg"),
    dict(what="Điểm trung bình", total="52", n="7", label="Diem TB"),
    dict(what="Km mỗi lít xăng", total="410", n="9", label="Km/lit"),
    dict(what="Phút mỗi bài", total="100", n="6", label="Phut/bai"),
    dict(what="Doanh thu mỗi ngày", total="12500", n="7", label="Trung binh/ngay"),
    dict(what="Trang mỗi ngày", total="350", n="9", label="Trang/ngay"),
  ])

T("r3b.6", "code", "t3b", "Lãi kép: {{what}}", 3,
  task="{{what}}: gửi `{{p}}` đồng, lãi `{{rate}}`%/năm, sau `{{y}}` năm. Tiền cuối = gốc × (1 + lãi)^năm. Dùng `Math.Pow`, rồi `Math.Round(..., 0)` để làm tròn đến đồng.",
  expect="Sau {{y}} nam: {{res}} dong",
  hints=["Lãi {{rate}}% viết thành `{{r}}`.", "`Math.Round(goc * Math.Pow(1 + {{r}}, {{y}}), 0)`"],
  sol='double goc = {{p}};\ndouble lai = {{r}};\nint nam = {{y}};\ndouble tien = Math.Round(goc * Math.Pow(1 + lai, nam), 0);\nConsole.WriteLine($"Sau {nam} nam: {tien} dong");',
  derive=lambda r: dict(r=fmt(int(r["rate"]) / 100), res=fmt(round(int(r["p"]) * (1 + int(r["rate"]) / 100) ** int(r["y"])))),
  rows=[
    dict(what="Sổ tiết kiệm", p="10000000", rate="6", y="2"),
    dict(what="Quỹ học phí", p="50000000", rate="5", y="3"),
    dict(what="Tiền mừng tuổi", p="2000000", rate="7", y="4"),
    dict(what="Quỹ khẩn cấp", p="30000000", rate="4", y="5"),
    dict(what="Quỹ mua xe", p="80000000", rate="8", y="2"),
    dict(what="Tiền thưởng Tết", p="15000000", rate="6", y="3"),
    dict(what="Quỹ du lịch", p="20000000", rate="5", y="2"),
  ])

T("r3b.7", "code", "t3b", "Nhân chia công thức: {{what}}", 2,
  task="Công thức {{what}} cho `{{base}}` người cần `{{q}}` {{u}}. Dùng một biến và `*=`, `/=`: nhân `{{m}}` (cho `{{big}}` người), rồi chia `{{d}}` (bớt lại cho `{{small}}` người). In sau mỗi bước.",
  expect="Cho {{big}} nguoi: {{x1}} {{u}}\nCho {{small}} nguoi: {{x2}} {{u}}",
  hints=["`luong *= {{m}};` rồi `luong /= {{d}};`"],
  sol='int luong = {{q}};\nluong *= {{m}};\nConsole.WriteLine($"Cho {{big}} nguoi: {luong} {{u}}");\nluong /= {{d}};\nConsole.WriteLine($"Cho {{small}} nguoi: {luong} {{u}}");',
  derive=lambda r: dict(big=int(r["base"]) * int(r["m"]), small=int(r["base"]) * int(r["m"]) // int(r["d"]), x1=int(r["q"]) * int(r["m"]), x2=int(r["q"]) * int(r["m"]) // int(r["d"])),
  rows=[
    dict(what="bánh bông lan", base="4", q="200", u="g bot", m="3", d="2"),
    dict(what="nồi canh chua", base="2", q="300", u="g ca", m="4", d="2"),
    dict(what="nước chanh", base="5", q="6", u="qua chanh", m="2", d="5"),
    dict(what="cơm chiên", base="3", q="450", u="g com", m="4", d="3"),
    dict(what="sinh tố bơ", base="2", q="2", u="qua bo", m="5", d="2"),
    dict(what="phở gà", base="4", q="800", u="g banh pho", m="3", d="4"),
    dict(what="chè đậu đỏ", base="6", q="300", u="g dau", m="2", d="3"),
  ])

T("r3b.8", "fix", "t3b", "Sửa =+ và =-: {{what}}", 2,
  task="Chương trình cập nhật {{what}} chạy được nhưng ra **sai số**, vì gõ nhầm `=+` / `=-` thay cho `+=` / `-=`. Tìm và sửa.",
  starter='int {{v}} = {{s}};\n{{v}} =+ {{a}};\n{{v}} =- {{b}};\nConsole.WriteLine($"{{label}}: {{{v}}}");',
  expect="{{label}}: {{e}}",
  hints=["`x =+ 5` thực ra là `x = +5` (gán bằng 5), không phải cộng thêm."],
  sol='int {{v}} = {{s}};\n{{v}} += {{a}};\n{{v}} -= {{b}};\nConsole.WriteLine($"{{label}}: {{{v}}}");',
  derive=lambda r: dict(e=int(r["s"]) + int(r["a"]) - int(r["b"])),
  rows=[dict(what=w, v=v, s=s, a=a, b=b, label=l) for w, v, s, a, b, l in [
    ("điểm tích lũy", "diem", "320", "150", "80", "Diem"), ("số sách trong kho", "soSach", "75", "40", "22", "So sach"),
    ("tiền quỹ lớp", "quy", "1200000", "500000", "350000", "Quy lop"), ("số follower", "follower", "980", "245", "37", "Follower"),
    ("lượng nước trong bể", "nuoc", "500", "250", "125", "Nuoc (lit)"), ("số vé còn lại", "ve", "60", "20", "45", "Ve con"),
    ("cân nặng kiện hàng", "kg", "18", "7", "5", "Kg")]])

# ============ Tong hop Level 3 ============
def bill(r):
    sub = int(r["qty"]) * int(r["price"])
    disc = sub * int(r["pct"]) // 100
    after = sub - disc
    return dict(sub=sub, disc=disc, after=after, ppl=fmt(round(after / int(r["n"]), 2)))

T("r3x.1", "code", "t2b+t3a+t3b", "Tổng hợp L3 · Chia hóa đơn {{what}}", 3,
  task=("Nhóm `{{n}}` người đi {{what}}: gọi `{{qty}}` phần, mỗi phần `{{price}}` đồng, được giảm `{{pct}}`%. Tính và in:\n"
        "- Tạm tính = số phần × giá\n- Giảm = tạm tính × {{pct}} / 100 (chia nguyên)\n- Phải trả = tạm tính − giảm\n"
        "- Mỗi người = phải trả / số người, làm tròn 2 chữ số bằng `Math.Round`."),
  expect="Tam tinh: {{sub}}\nGiam {{pct}}%: {{disc}}\nPhai tra: {{after}}\nMoi nguoi: {{ppl}}",
  hints=["Tính giảm: `tamTinh * {{pct}} / 100` — nhân trước để không bị chia nguyên ra 0.", "Mỗi người: `Math.Round((double)phaiTra / soNguoi, 2)`."],
  sol=('int soNguoi = {{n}};\nint soPhan = {{qty}};\nint gia = {{price}};\nconst int PhanTramGiam = {{pct}};\nint tamTinh = soPhan * gia;\nint giam = tamTinh * PhanTramGiam / 100;\nint phaiTra = tamTinh - giam;\n'
       'Console.WriteLine($"Tam tinh: {tamTinh}");\nConsole.WriteLine($"Giam {PhanTramGiam}%: {giam}");\nConsole.WriteLine($"Phai tra: {phaiTra}");\nConsole.WriteLine($"Moi nguoi: {Math.Round((double)phaiTra / soNguoi, 2)}");'),
  derive=bill,
  rows=[
    dict(what="ăn lẩu", n="3", qty="4", price="129000", pct="10"),
    dict(what="uống cà phê", n="7", qty="7", price="45000", pct="15"),
    dict(what="ăn buffet", n="6", qty="6", price="299000", pct="20"),
    dict(what="hát karaoke", n="9", qty="3", price="250000", pct="5"),
    dict(what="ăn pizza", n="4", qty="3", price="189000", pct="12"),
    dict(what="ăn nướng", n="7", qty="9", price="85000", pct="8"),
    dict(what="xem phim", n="3", qty="5", price="95000", pct="25"),
  ])

def shift(r):
    m = int(r["mins"]); over = max(0, m - 480)
    return dict(h=m // 60, mm=m % 60, over=over, pay=over * int(r["rate"]) // 60)

T("r3x.2", "code", "t3a+t3b", "Tổng hợp L3 · Bảng công {{who}}", 3,
  task=("{{who}} làm 3 ca trong ngày: `{{a}}`, `{{b}}`, `{{c}}` phút. Dùng `+=` cộng dồn vào một biến `tongPhut`, rồi in:\n"
        "- Tổng thời gian dạng giờ và phút\n- Số phút tăng ca = tổng − 480, nhưng không âm (dùng `Math.Max(0, ...)`)\n"
        "- Tiền tăng ca = phút tăng ca × `{{rate}}` / 60 (chia nguyên)"),
  expect="Tong: {{h}} gio {{mm}} phut\nTang ca: {{over}} phut\nTien tang ca: {{pay}}",
  hints=["`int tangCa = Math.Max(0, tongPhut - 480);`"],
  sol=('int tongPhut = 0;\ntongPhut += {{a}};\ntongPhut += {{b}};\ntongPhut += {{c}};\nint tangCa = Math.Max(0, tongPhut - 480);\n'
       'Console.WriteLine($"Tong: {tongPhut / 60} gio {tongPhut % 60} phut");\nConsole.WriteLine($"Tang ca: {tangCa} phut");\nConsole.WriteLine($"Tien tang ca: {tangCa * {{rate}} / 60}");'),
  derive=lambda r: shift(dict(r, mins=int(r["a"]) + int(r["b"]) + int(r["c"]))),
  rows=[
    dict(who="Anh Nam", a="180", b="200", c="155", rate="45000"),
    dict(who="Chi Hoa", a="240", b="180", c="30", rate="50000"),
    dict(who="Ban Tuan", a="210", b="210", c="120", rate="40000"),
    dict(who="Co Lien", a="150", b="160", c="95", rate="38000"),
    dict(who="Anh Duc", a="300", b="185", c="70", rate="60000"),
    dict(who="Chi Vy", a="245", b="235", c="45", rate="42000"),
    dict(who="Ban Khang", a="190", b="200", c="135", rate="36000"),
  ])
