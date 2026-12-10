"""Level 5 - Re nhanh: t5a (if/else, so sanh, && || !), t5b (switch, switch expression, toan tu ba ngoi)"""
from lib import T

def tier(v, cuts, labels):
    for c, l in zip(cuts, labels):
        if v >= c: return l
    return labels[-1]

# ============ t5a ============
T("r5a.1", "code", "t5a", "Phân loại theo mốc: {{what}}", 1,
  task=("Hỏi {{what}} (số nguyên) rồi phân loại bằng `if / else if / else`:\n"
        "- từ `{{c1}}` trở lên: `{{l1}}`\n- từ `{{c2}}` trở lên: `{{l2}}`\n- từ `{{c3}}` trở lên: `{{l3}}`\n- còn lại: `{{l4}}`"),
  expect="{{p}}: [[{{v}}]]\nKet qua: {{res}}",
  hints=["Xét từ mốc **cao nhất** xuống: nhánh đúng đầu tiên sẽ được chọn."],
  sol=('Console.Write("{{p}}: ");\nint x = int.Parse(Console.ReadLine());\nstring kq;\nif (x >= {{c1}})\n{\n    kq = "{{l1}}";\n}\nelse if (x >= {{c2}})\n{\n    kq = "{{l2}}";\n}\n'
       'else if (x >= {{c3}})\n{\n    kq = "{{l3}}";\n}\nelse\n{\n    kq = "{{l4}}";\n}\nConsole.WriteLine($"Ket qua: {kq}");'),
  derive=lambda r: dict(res=tier(int(r["v"]), [int(r["c1"]), int(r["c2"]), int(r["c3"])], [r["l1"], r["l2"], r["l3"], r["l4"]])),
  rows=[
    dict(what="điểm thi (thang 100)", p="Diem", c1="85", l1="Gioi", c2="70", l2="Kha", c3="50", l3="Trung binh", l4="Yeu", v="73"),
    dict(what="điểm tích lũy thành viên", p="Diem tich luy", c1="5000", l1="Kim cuong", c2="2000", l2="Vang", c3="500", l3="Bac", l4="Thuong", v="2600"),
    dict(what="chỉ số chất lượng không khí AQI", p="AQI", c1="200", l1="Rat xau", c2="150", l2="Xau", c3="100", l3="Kem", l4="Tot", v="164"),
    dict(what="phần trăm pin", p="Pin (%)", c1="80", l1="Day", c2="40", l2="Binh thuong", c3="15", l3="Yeu", l4="Can sac ngay", v="9"),
    dict(what="số bước chân trong ngày", p="So buoc", c1="12000", l1="Xuat sac", c2="8000", l2="Tot", c3="4000", l3="Tam on", l4="Qua it", v="8000"),
    dict(what="tốc độ mạng (Mbps)", p="Toc do", c1="100", l1="Rat nhanh", c2="50", l2="Nhanh", c3="10", l3="Cham", l4="Rat cham", v="35"),
    dict(what="nhiệt độ ngoài trời", p="Nhiet do", c1="35", l1="Nang nong", c2="28", l2="Am ap", c3="20", l3="Mat me", l4="Lanh", v="19"),
    dict(what="số giờ ngủ", p="So gio ngu", c1="9", l1="Ngu nhieu", c2="7", l2="Du giac", c3="5", l3="Hoi thieu", l4="Thieu ngu", v="6"),
  ])

T("r5a.2", "code", "t5a", "Chẵn lẻ, âm dương: {{what}}", 1,
  task="Hỏi {{what}}. In số đó **chẵn hay lẻ**, và **dương, âm hay bằng 0** (hai câu `if` riêng).",
  expect="{{p}}: [[{{v}}]]\n{{v}} la so {{pl}}\n{{v}} la so {{sign}}",
  hints=["Chẵn khi `x % 2 == 0`.", "Ba trường hợp dấu: `> 0`, `< 0`, còn lại là 0."],
  sol=('Console.Write("{{p}}: ");\nint x = int.Parse(Console.ReadLine());\nif (x % 2 == 0)\n    Console.WriteLine($"{x} la so chan");\nelse\n    Console.WriteLine($"{x} la so le");\n'
       'if (x > 0)\n    Console.WriteLine($"{x} la so duong");\nelse if (x < 0)\n    Console.WriteLine($"{x} la so am");\nelse\n    Console.WriteLine($"{x} la so khong");'),
  derive=lambda r: dict(pl="chan" if int(r["v"]) % 2 == 0 else "le", sign="duong" if int(r["v"]) > 0 else "am" if int(r["v"]) < 0 else "khong"),
  rows=[dict(what=w, p=p, v=v) for w, p, v in [
    ("nhiệt độ lúc nửa đêm", "Nhiet do", "-7"), ("số dư tài khoản (nghìn)", "So du", "1250"), ("lãi/lỗ hôm nay (nghìn)", "Lai lo", "-340"),
    ("số tầng thang máy đang đứng (âm là hầm)", "Tang", "-2"), ("chênh lệch điểm", "Chenh lech", "0"), ("số km còn lại", "So km", "37"), ("độ cao so với mặt biển (m)", "Do cao", "-15")]])

T("r5a.3", "code", "t5a", "Đủ điều kiện với &&: {{what}}", 2,
  task="Xét {{what}}: đủ điều kiện khi **{{c1t}} ≥ {{c1}}** **và** **{{c2t}} ≥ {{c2}}**. Hỏi hai giá trị rồi in kết quả.",
  expect="{{c1t}}: [[{{a}}]]\n{{c2t}}: [[{{b}}]]\n{{res}}",
  hints=["Ghép hai điều kiện bằng `&&`: `if (a >= {{c1}} && b >= {{c2}})`."],
  sol=('Console.Write("{{c1t}}: ");\nint a = int.Parse(Console.ReadLine());\nConsole.Write("{{c2t}}: ");\nint b = int.Parse(Console.ReadLine());\n'
       'if (a >= {{c1}} && b >= {{c2}})\n{\n    Console.WriteLine("{{ok}}");\n}\nelse\n{\n    Console.WriteLine("{{no}}");\n}'),
  derive=lambda r: dict(res=r["ok"] if int(r["a"]) >= int(r["c1"]) and int(r["b"]) >= int(r["c2"]) else r["no"]),
  rows=[
    dict(what="thi bằng lái xe máy", c1t="Tuoi", c1="18", c2t="Diem ly thuyet", c2="21", a="19", b="23", ok="Duoc thi thuc hanh", no="Chua du dieu kien"),
    dict(what="vay mua laptop trả góp", c1t="Tuoi", c1="20", c2t="Thu nhap (trieu)", c2="5", a="22", b="4", ok="Duyet ho so", no="Tu choi ho so"),
    dict(what="lên tàu lượn", c1t="Chieu cao (cm)", c1="140", c2t="Tuoi", c2="10", a="145", b="12", ok="Moi len tau", no="Xin loi, chua du"),
    dict(what="nhận học bổng", c1t="Diem TB (x10)", c1="80", c2t="Diem ren luyen", c2="85", a="83", b="90", ok="Nhan hoc bong", no="Chua dat"),
    dict(what="miễn phí giao hàng", c1t="Gia tri don (nghin)", c1="300", c2t="So mon", c2="2", a="450", b="1", ok="Mien phi giao hang", no="Phi giao 30.000d"),
    dict(what="chạy giải 21 km", c1t="Tuoi", c1="16", c2t="So km da chay thang nay", c2="60", a="30", b="75", ok="Dang ky thanh cong", no="Hay luyen them"),
    dict(what="lên hạng nhân viên", c1t="So nam lam viec", c1="3", c2t="Diem KPI", c2="85", a="2", b="95", ok="Duoc len hang", no="Chua duoc len hang"),
  ])

T("r5a.4", "code", "t5a", "Giảm giá khi đúng một trong hai điều kiện: {{what}}", 2,
  task="{{what}}: được giảm `{{pct}}`% nếu **{{c1t}}** **hoặc** **{{c2t}}**. Hỏi hai giá trị, in giá phải trả (giá gốc `{{price}}`, tính số nguyên).",
  expect="{{p1}}: [[{{a}}]]\n{{p2}}: [[{{b}}]]\nPhai tra: {{pay}}",
  hints=["Dùng `||`: chỉ cần một điều kiện đúng.", "Giá sau giảm: `gia - gia * {{pct}} / 100`."],
  sol=('const int Gia = {{price}};\nConsole.Write("{{p1}}: ");\nint a = int.Parse(Console.ReadLine());\nConsole.Write("{{p2}}: ");\nint b = int.Parse(Console.ReadLine());\n'
       'int phaiTra = Gia;\nif ({{cond}})\n{\n    phaiTra = Gia - Gia * {{pct}} / 100;\n}\nConsole.WriteLine($"Phai tra: {phaiTra}");'),
  derive=lambda r: dict(pay=int(r["price"]) - int(r["price"]) * int(r["pct"]) // 100 if eval(r["cond"].replace("||", "or").replace("&&", "and"), {}, dict(a=int(r["a"]), b=int(r["b"]))) else int(r["price"])),
  rows=[
    dict(what="Vé xem phim", pct="20", c1t="tuổi dưới 12", c2t="tuổi từ 60", cond="a < 12 || a >= 60", p1="Tuoi", p2="So ve", price="95000", a="65", b="2"),
    dict(what="Vé bơi", pct="30", c1t="là thứ 2 (ngày = 2)", c2t="đi từ 4 người", cond="a == 2 || b >= 4", p1="Thu (2-8)", p2="So nguoi", price="60000", a="5", b="4"),
    dict(what="Gói gym tháng", pct="15", c1t="là sinh viên (mã 1)", c2t="đăng ký từ 6 tháng", cond="a == 1 || b >= 6", p1="Sinh vien (1/0)", p2="So thang", price="500000", a="0", b="3"),
    dict(what="Đơn cà phê", pct="10", c1t="trước 9 giờ", c2t="mua từ 5 ly", cond="a < 9 || b >= 5", p1="Gio", p2="So ly", price="45000", a="8", b="1"),
    dict(what="Phòng khách sạn", pct="25", c1t="là thứ 2 đến thứ 5", c2t="ở từ 3 đêm", cond="(a >= 2 && a <= 5) || b >= 3", p1="Thu (2-8)", p2="So dem", price="800000", a="7", b="1"),
    dict(what="Khóa học", pct="40", c1t="mã giới thiệu 2026", c2t="đã học từ 2 khóa", cond="a == 2026 || b >= 2", p1="Ma gioi thieu", p2="So khoa da hoc", price="2500000", a="1234", b="3"),
    dict(what="Vé tàu", pct="50", c1t="tuổi dưới 6", c2t="là thương binh (mã 9)", cond="a < 6 || b == 9", p1="Tuoi", p2="Ma uu tien", price="420000", a="35", b="0"),
  ])

T("r5a.5", "code", "t5a", "Lớn nhất trong ba: {{what}}", 2,
  task="Hỏi {{what}} của 3 {{who}}. Dùng `if` (không dùng `Math.Max`) để tìm giá trị lớn nhất và in ra.",
  expect="{{n1}}: [[{{a}}]]\n{{n2}}: [[{{b}}]]\n{{n3}}: [[{{c}}]]\nCao nhat: {{mx}}",
  hints=["Đặt `max = a`, rồi `if (b > max) max = b;` và tương tự với `c`."],
  sol=('Console.Write("{{n1}}: ");\nint a = int.Parse(Console.ReadLine());\nConsole.Write("{{n2}}: ");\nint b = int.Parse(Console.ReadLine());\nConsole.Write("{{n3}}: ");\nint c = int.Parse(Console.ReadLine());\n'
       'int max = a;\nif (b > max) max = b;\nif (c > max) max = c;\nConsole.WriteLine($"Cao nhat: {max}");'),
  derive=lambda r: dict(mx=max(int(r["a"]), int(r["b"]), int(r["c"]))),
  rows=[
    dict(what="điểm", who="ban", n1="An", n2="Binh", n3="Chi", a="78", b="91", c="85"),
    dict(what="doanh số", who="chi nhanh", n1="Quan 1", n2="Quan 3", n3="Thu Duc", a="420", b="380", c="455"),
    dict(what="giá thầu", who="nha thau", n1="Cong ty A", n2="Cong ty B", n3="Cong ty C", a="1500", b="1500", c="1320"),
    dict(what="lượt xem", who="video", n1="Video 1", n2="Video 2", n3="Video 3", a="9800", b="12400", c="7300"),
    dict(what="chiều cao", who="cay", n1="Cay bang", n2="Cay phuong", n3="Cay sao", a="1200", b="950", c="2100"),
    dict(what="số bàn thắng", who="cau thu", n1="Quang Hai", n2="Tien Linh", n3="Van Toan", a="7", b="11", c="9"),
    dict(what="nhiệt độ", who="thanh pho", n1="Ha Noi", n2="Da Nang", n3="Can Tho", a="31", b="34", c="33"),
  ])

T("r5a.6", "fix", "t5a", "Sửa thứ tự mốc: {{what}}", 2,
  task="Chương trình xếp loại {{what}} chạy được nhưng **luôn ra mốc thấp** vì xét điều kiện sai thứ tự. Sửa lại (giữ nguyên các mốc và nhãn).",
  starter=('Console.Write("{{p}}: ");\nint x = int.Parse(Console.ReadLine());\nif (x >= {{c3}})\n    Console.WriteLine("{{l3}}");\nelse if (x >= {{c2}})\n    Console.WriteLine("{{l2}}");\n'
           'else if (x >= {{c1}})\n    Console.WriteLine("{{l1}}");\nelse\n    Console.WriteLine("{{l4}}");'),
  expect="{{p}}: [[{{v}}]]\n{{res}}",
  hints=["Các nhánh xét từ trên xuống, gặp nhánh đúng đầu tiên là dừng. Mốc nào phải xét trước?"],
  sol=('Console.Write("{{p}}: ");\nint x = int.Parse(Console.ReadLine());\nif (x >= {{c1}})\n    Console.WriteLine("{{l1}}");\nelse if (x >= {{c2}})\n    Console.WriteLine("{{l2}}");\n'
       'else if (x >= {{c3}})\n    Console.WriteLine("{{l3}}");\nelse\n    Console.WriteLine("{{l4}}");'),
  derive=lambda r: dict(res=tier(int(r["v"]), [int(r["c1"]), int(r["c2"]), int(r["c3"])], [r["l1"], r["l2"], r["l3"], r["l4"]])),
  rows=[
    dict(what="hạng thẻ tín dụng", p="Chi tieu (trieu)", c1="200", l1="Platinum", c2="100", l2="Gold", c3="30", l3="Classic", l4="Chua xep hang", v="150"),
    dict(what="huy chương", p="Diem", c1="90", l1="Vang", c2="80", l2="Bac", c3="70", l3="Dong", l4="Khong co", v="95"),
    dict(what="mức thưởng Tết", p="So thang lam", c1="12", l1="1 thang luong", c2="6", l2="Nua thang", c3="3", l3="1 trieu", l4="Qua Tet", v="8"),
    dict(what="cấp độ game", p="Kinh nghiem", c1="10000", l1="Huyen thoai", c2="5000", l2="Cao thu", c3="1000", l3="Tap su", l4="Moi choi", v="12500"),
    dict(what="mức phí ship", p="Khoang cach (km)", c1="20", l1="50.000d", c2="10", l2="30.000d", c3="3", l3="15.000d", l4="Mien phi", v="12"),
    dict(what="xếp loại sức bền", p="So cai hit dat", c1="40", l1="Xuat sac", c2="25", l2="Tot", c3="10", l3="Dat", l4="Can co gang", v="27"),
    dict(what="cảnh báo mực nước", p="Muc nuoc (cm)", c1="350", l1="Bao dong 3", c2="300", l2="Bao dong 2", c3="250", l3="Bao dong 1", l4="Binh thuong", v="320"),
  ])

T("r5a.7", "code", "t5a", "Phí vận chuyển theo bậc: {{what}}", 2,
  task="{{what}}: hỏi giá trị đơn hàng (nghìn đồng). Phí ship: dưới `{{x}}` → `{{f1}}`; từ `{{x}}` đến dưới `{{y}}` → `{{f2}}`; từ `{{y}}` trở lên → miễn phí. In phí và tổng phải trả.",
  expect="Gia tri don: [[{{v}}]]\nPhi ship: {{fee}}\nTong: {{tot}}",
  hints=["`if (don < {{x}}) ... else if (don < {{y}}) ... else ...`"],
  sol=('Console.Write("Gia tri don: ");\nint don = int.Parse(Console.ReadLine());\nint phi;\nif (don < {{x}})\n    phi = {{f1}};\nelse if (don < {{y}})\n    phi = {{f2}};\nelse\n    phi = 0;\n'
       'Console.WriteLine($"Phi ship: {phi}");\nConsole.WriteLine($"Tong: {don + phi}");'),
  derive=lambda r: (lambda v: dict(fee=int(r["f1"]) if v < int(r["x"]) else int(r["f2"]) if v < int(r["y"]) else 0, tot=v + (int(r["f1"]) if v < int(r["x"]) else int(r["f2"]) if v < int(r["y"]) else 0)))(int(r["v"])),
  rows=[dict(what=w, x=x, y=y, f1=f1, f2=f2, v=v) for w, x, y, f1, f2, v in [
    ("Shop quần áo", "200", "500", "35", "20", "350"), ("Tiệm sách", "150", "300", "25", "15", "90"), ("Siêu thị online", "300", "700", "40", "20", "720"),
    ("Cửa hàng điện máy", "1000", "3000", "100", "50", "2500"), ("Tiệm bánh", "100", "250", "20", "10", "250"), ("Nhà thuốc", "80", "200", "15", "8", "79"),
    ("Shop mỹ phẩm", "250", "600", "30", "15", "600")]])

T("r5a.8", "code", "t5a", "Năm nhuận: {{what}}", 2,
  task="{{what}}: hỏi năm. Năm nhuận khi **chia hết cho 4 nhưng không chia hết cho 100**, **hoặc** chia hết cho 400. In năm đó có bao nhiêu ngày.",
  expect="Nam: [[{{y}}]]\n{{y}} co {{d}} ngay",
  hints=["`(y % 4 == 0 && y % 100 != 0) || y % 400 == 0`"],
  sol='Console.Write("Nam: ");\nint y = int.Parse(Console.ReadLine());\nbool nhuan = (y % 4 == 0 && y % 100 != 0) || y % 400 == 0;\nif (nhuan)\n    Console.WriteLine($"{y} co 366 ngay");\nelse\n    Console.WriteLine($"{y} co 365 ngay");',
  derive=lambda r: dict(d=366 if (int(r["y"]) % 4 == 0 and int(r["y"]) % 100 != 0) or int(r["y"]) % 400 == 0 else 365),
  rows=[dict(what=w, y=y) for w, y in [("Lịch đặt phòng", "2028"), ("Kế hoạch năm", "2100"), ("Lịch sử", "2000"), ("Năm tốt nghiệp", "2026"), ("Năm sinh của bố", "1964"), ("Năm Olympic", "2032"), ("Năm thế kỷ", "1900")]])

# ============ t5b ============
T("r5b.1", "code", "t5b", "Menu chọn số: {{what}}", 1,
  task="Hiện menu {{what}} rồi hỏi lựa chọn. Dùng `switch` (có `case 1:` ... `default:`) để in món đã chọn; chọn số khác in `Lua chon khong hop le`.",
  expect="1. {{a}}\n2. {{b}}\n3. {{c}}\nChon: [[{{v}}]]\n{{res}}",
  hints=["Mỗi `case` kết thúc bằng `break;`."],
  sol=('Console.WriteLine("1. {{a}}");\nConsole.WriteLine("2. {{b}}");\nConsole.WriteLine("3. {{c}}");\nConsole.Write("Chon: ");\nint chon = int.Parse(Console.ReadLine());\n'
       'switch (chon)\n{\n    case 1: Console.WriteLine("Ban chon: {{a}}"); break;\n    case 2: Console.WriteLine("Ban chon: {{b}}"); break;\n    case 3: Console.WriteLine("Ban chon: {{c}}"); break;\n    default: Console.WriteLine("Lua chon khong hop le"); break;\n}'),
  derive=lambda r: dict(res={"1": "Ban chon: " + r["a"], "2": "Ban chon: " + r["b"], "3": "Ban chon: " + r["c"]}.get(r["v"], "Lua chon khong hop le")),
  rows=[dict(what=w, a=a, b=b, c=c, v=v) for w, a, b, c, v in [
    ("đồ uống", "Ca phe", "Tra dao", "Sinh to bo", "2"), ("phương thức thanh toán", "Tien mat", "The ngan hang", "Vi dien tu", "3"),
    ("ngôn ngữ", "Tieng Viet", "English", "Nihongo", "1"), ("loại vé", "Ve thuong", "Ve VIP", "Ve doi", "5"),
    ("size áo", "Size S", "Size M", "Size L", "2"), ("chế độ chơi", "De", "Trung binh", "Kho", "3"), ("phòng ban", "Ke toan", "Nhan su", "Ky thuat", "0"),
    ("điểm đến", "Da Lat", "Nha Trang", "Phu Quoc", "1")]])

T("r5b.2", "code", "t5b", "Switch expression: {{what}}", 2,
  task="Hỏi {{what}} (một chữ cái in hoa). Dùng **switch expression** (`=>`, `_` cho mặc định) để đổi ra ý nghĩa rồi in.",
  expect="{{p}}: [[{{v}}]]\n{{res}}",
  hints=["`string kq = ma switch { \"{{k1}}\" => \"{{m1}}\", ..., _ => \"{{md}}\" };`"],
  sol=('Console.Write("{{p}}: ");\nstring ma = Console.ReadLine();\nstring kq = ma switch\n{\n    "{{k1}}" => "{{m1}}",\n    "{{k2}}" => "{{m2}}",\n    "{{k3}}" => "{{m3}}",\n    _ => "{{md}}"\n};\nConsole.WriteLine(kq);'),
  derive=lambda r: dict(res={r["k1"]: r["m1"], r["k2"]: r["m2"], r["k3"]: r["m3"]}.get(r["v"], r["md"])),
  rows=[
    dict(what="hạng ghế máy bay", p="Hang ghe", k1="F", m1="Hang nhat", k2="C", m2="Thuong gia", k3="Y", m3="Pho thong", md="Khong ro hang", v="C"),
    dict(what="loại phòng", p="Loai phong", k1="S", m1="Phong don", k2="D", m2="Phong doi", k3="F", m3="Phong gia dinh", md="Khong co loai nay", v="F"),
    dict(what="xếp loại", p="Xep loai", k1="A", m1="Xuat sac", k2="B", m2="Kha", k3="C", m3="Dat", md="Can lam lai", v="D"),
    dict(what="trạng thái đơn", p="Trang thai", k1="P", m1="Dang xu ly", k2="S", m2="Dang giao", k3="D", m3="Da giao", md="Ma khong hop le", v="S"),
    dict(what="hướng đi", p="Huong", k1="N", m1="Bac", k2="S", m2="Nam", k3="E", m3="Dong", md="Tay hoac khong ro", v="E"),
    dict(what="nhóm máu", p="Nhom mau", k1="A", m1="Nhom A", k2="B", m2="Nhom B", k3="O", m3="Nhom O", md="Nhom AB hoac khac", v="O"),
    dict(what="cỡ ly", p="Co ly", k1="S", m1="Nho - 350ml", k2="M", m2="Vua - 500ml", k3="L", m3="Lon - 700ml", md="Khong co co nay", v="X"),
  ])

T("r5b.3", "code", "t5b", "Toán tử ba ngôi: {{what}}", 1,
  task="Hỏi {{what}}. Dùng **toán tử ba ngôi** `dieuKien ? a : b` (không dùng `if`) để chọn câu và in ra.",
  expect="{{p}}: [[{{v}}]]\n{{res}}",
  hints=["`string kq = x {{op}} {{t}} ? \"{{yes}}\" : \"{{no}}\";`"],
  sol='Console.Write("{{p}}: ");\nint x = int.Parse(Console.ReadLine());\nstring kq = x {{op}} {{t}} ? "{{yes}}" : "{{no}}";\nConsole.WriteLine(kq);',
  derive=lambda r: dict(res=r["yes"] if eval(f'{r["v"]} {r["op"]} {r["t"]}') else r["no"]),
  rows=[
    dict(what="điểm thi", p="Diem", op=">=", t="50", yes="Dau", no="Rot", v="48"),
    dict(what="số hàng tồn", p="Ton kho", op=">", t="0", yes="Con hang", no="Het hang", v="3"),
    dict(what="tuổi", p="Tuoi", op=">=", t="18", yes="Nguoi lon", no="Tre vi thanh nien", v="17"),
    dict(what="giờ hiện tại", p="Gio", op="<", t="12", yes="Chao buoi sang", no="Chao buoi chieu", v="9"),
    dict(what="số dư (nghìn)", p="So du", op=">=", t="100", yes="Du tien thanh toan", no="Khong du tien", v="85"),
    dict(what="tốc độ (km/h)", p="Toc do", op=">", t="60", yes="Qua toc do", no="Toc do an toan", v="72"),
    dict(what="số người đăng ký", p="So nguoi", op=">=", t="10", yes="Mo lop", no="Hoan lop", v="10"),
  ])

T("r5b.4", "code", "t5b", "Gộp case: {{what}}", 2,
  task="Hỏi tháng (1–12). Dùng `switch` với **nhiều `case` chung một khối** để in {{what}}.",
  expect="Thang: [[{{m}}]]\n{{res}}",
  hints=["`case 1: case 3: case 5: ... Console.WriteLine(...); break;`"],
  sol=('Console.Write("Thang: ");\nint m = int.Parse(Console.ReadLine());\nswitch (m)\n{\n    {{cases1}}\n        Console.WriteLine("{{l1}}"); break;\n    {{cases2}}\n        Console.WriteLine("{{l2}}"); break;\n'
       '    {{cases3}}\n        Console.WriteLine("{{l3}}"); break;\n    default:\n        Console.WriteLine("Thang khong hop le"); break;\n}'),
  derive=lambda r: (lambda g: dict(cases1=" ".join(f"case {x}:" for x in g[0]), cases2=" ".join(f"case {x}:" for x in g[1]), cases3=" ".join(f"case {x}:" for x in g[2]),
                                   res=r["l1"] if int(r["m"]) in g[0] else r["l2"] if int(r["m"]) in g[1] else r["l3"] if int(r["m"]) in g[2] else "Thang khong hop le"))(r["groups"]),
  rows=[
    dict(what="số ngày của tháng (năm thường)", groups=([1, 3, 5, 7, 8, 10, 12], [4, 6, 9, 11], [2]), l1="31 ngay", l2="30 ngay", l3="28 ngay", m="9"),
    dict(what="quý của tháng (chỉ quý 1–3)", groups=([1, 2, 3], [4, 5, 6], [7, 8, 9]), l1="Quy 1", l2="Quy 2", l3="Quy 3", m="5"),
    dict(what="mùa ở miền Nam", groups=([5, 6, 7, 8, 9, 10], [11, 12, 1, 2], [3, 4]), l1="Mua mua", l2="Mua kho mat", l3="Mua kho nong", m="3"),
    dict(what="học kỳ", groups=([9, 10, 11, 12], [1, 2, 3, 4, 5], [6, 7, 8]), l1="Hoc ky 1", l2="Hoc ky 2", l3="Nghi he", m="7"),
    dict(what="mùa du lịch Đà Lạt", groups=([12, 1, 2, 3], [4, 5, 6, 7, 8], [9, 10, 11]), l1="Mua cao diem", l2="Mua he", l3="Mua thap diem", m="1"),
    dict(what="mùa cao điểm bán hàng", groups=([11, 12, 1], [6, 7, 8], [2, 3, 4, 5, 9, 10]), l1="Cao diem Tet", l2="Cao diem he", l3="Binh thuong", m="12"),
    dict(what="mùa ở miền Bắc", groups=([12, 1, 2], [6, 7, 8], [3, 4, 5, 9, 10, 11]), l1="Mua dong", l2="Mua he", l3="Xuan hoac thu", m="13"),
  ])

T("r5b.5", "code", "t5b", "Máy tính bằng switch: {{what}}", 2,
  task="{{what}}: hỏi số thứ nhất, phép tính (`+ - * /`) và số thứ hai. Dùng `switch` theo phép tính; phép khác in `Phep tinh khong ho tro`. Phép chia dùng chia nguyên.",
  expect="So thu nhat: [[{{a}}]]\nPhep tinh: [[{{op}}]]\nSo thu hai: [[{{b}}]]\n{{res}}",
  hints=["Đọc phép tính là `string`: `string op = Console.ReadLine();` rồi `switch (op) { case \"+\": ... }`."],
  sol=('Console.Write("So thu nhat: ");\nint a = int.Parse(Console.ReadLine());\nConsole.Write("Phep tinh: ");\nstring op = Console.ReadLine();\nConsole.Write("So thu hai: ");\nint b = int.Parse(Console.ReadLine());\n'
       'switch (op)\n{\n    case "+": Console.WriteLine($"{a} + {b} = {a + b}"); break;\n    case "-": Console.WriteLine($"{a} - {b} = {a - b}"); break;\n    case "*": Console.WriteLine($"{a} * {b} = {a * b}"); break;\n'
       '    case "/": Console.WriteLine($"{a} / {b} = {a / b}"); break;\n    default: Console.WriteLine("Phep tinh khong ho tro"); break;\n}'),
  derive=lambda r: dict(res=f'{r["a"]} {r["op"]} {r["b"]} = {eval(r["a"] + r["op"].replace("/", "//") + r["b"])}' if r["op"] in "+-*/" and len(r["op"]) == 1 else "Phep tinh khong ho tro"),
  rows=[dict(what=w, a=a, op=o, b=b) for w, a, o, b in [
    ("Tính tiền thối", "500", "-", "287"), ("Tính tổng hóa đơn", "125", "+", "348"), ("Tính tiền 6 vé", "95", "*", "6"), ("Chia đều quà", "50", "/", "7"),
    ("Thử phép lũy thừa", "2", "^", "8"), ("Tính diện tích", "24", "*", "15"), ("Chia nhóm", "100", "/", "12")]])

T("r5b.6", "fix", "t5b", "Sửa switch thiếu break: {{what}}", 1,
  task="Chương trình đổi mã {{what}} không chạy được: Rider báo lỗi \"Control cannot fall through\". Sửa để chạy đúng.",
  starter=('Console.Write("Ma: ");\nint ma = int.Parse(Console.ReadLine());\nswitch (ma)\n{\n    case 1:\n        Console.WriteLine("{{a}}");\n    case 2:\n        Console.WriteLine("{{b}}");\n'
           '    case 3:\n        Console.WriteLine("{{c}}");\n        break;\n    default:\n        Console.WriteLine("Khong ro");\n        break;\n}'),
  expect="Ma: [[{{v}}]]\n{{res}}",
  hints=["Trong C#, mỗi `case` có lệnh bên trong phải kết thúc bằng `break;`."],
  sol=('Console.Write("Ma: ");\nint ma = int.Parse(Console.ReadLine());\nswitch (ma)\n{\n    case 1:\n        Console.WriteLine("{{a}}");\n        break;\n    case 2:\n        Console.WriteLine("{{b}}");\n        break;\n'
       '    case 3:\n        Console.WriteLine("{{c}}");\n        break;\n    default:\n        Console.WriteLine("Khong ro");\n        break;\n}'),
  derive=lambda r: dict(res={"1": r["a"], "2": r["b"], "3": r["c"]}.get(r["v"], "Khong ro")),
  rows=[dict(what=w, a=a, b=b, c=c, v=v) for w, a, b, c, v in [
    ("đèn giao thông", "Den do: dung lai", "Den vang: cham lai", "Den xanh: di", "2"), ("mức cay", "Khong cay", "Cay vua", "Rat cay", "3"),
    ("tầng", "Tang 1: Sanh", "Tang 2: Nha hang", "Tang 3: Ho boi", "1"), ("ca làm", "Ca sang", "Ca chieu", "Ca dem", "2"),
    ("hình thức nhận hàng", "Giao tan noi", "Nhan tai cua hang", "Gui buu dien", "3"), ("độ khó", "De", "Vua", "Kho", "4"), ("phương tiện", "Xe buyt", "Tau dien", "Xe dap", "1")]])

T("r5b.7", "code", "t5b", "Ba ngôi trong câu: {{what}}", 2,
  task="{{what}}: hỏi số {{u}} còn và tổng tiền. Dùng **toán tử ba ngôi** (không dùng `if`) để chọn trạng thái hàng (còn > 0) và phí giao (miễn phí khi tổng từ `{{free}}`, ngược lại `{{fee}}d`), rồi in 2 dòng.",
  expect="So {{u}} con: [[{{n}}]]\nTong tien: [[{{t}}]]\nTrang thai: {{s1}}\nGiao hang: {{s2}}",
  hints=["`string trangThai = con > 0 ? \"Con hang\" : \"Het hang\";`"],
  sol=('Console.Write("So {{u}} con: ");\nint con = int.Parse(Console.ReadLine());\nConsole.Write("Tong tien: ");\nint tong = int.Parse(Console.ReadLine());\n'
       'string trangThai = con > 0 ? "Con hang" : "Het hang";\nstring giao = tong >= {{free}} ? "Mien phi" : "{{fee}}d";\nConsole.WriteLine($"Trang thai: {trangThai}");\nConsole.WriteLine($"Giao hang: {giao}");'),
  derive=lambda r: dict(s1="Con hang" if int(r["n"]) > 0 else "Het hang", s2="Mien phi" if int(r["t"]) >= int(r["free"]) else r["fee"] + "d"),
  rows=[dict(what=w, u=u, n=n, t=t, free=f, fee=fe) for w, u, n, t, f, fe in [
    ("Shop giày", "doi", "4", "850000", "500000", "30000"), ("Tiệm sách", "cuon", "0", "120000", "300000", "20000"), ("Shop điện thoại", "may", "12", "9990000", "1000000", "50000"),
    ("Cửa hàng trà", "hop", "0", "450000", "400000", "25000"), ("Shop đồ chơi", "bo", "2", "199000", "250000", "15000"), ("Tiệm hoa", "bo", "7", "300000", "300000", "40000"),
    ("Cửa hàng gạo", "bao", "25", "180000", "200000", "35000")]])

# ============ Tong hop Level 5 ============
T("r5x.1", "code", "t4b+t5a+t5b", "Tổng hợp L5 · Tính tiền điện {{who}}", 3,
  task=("Tính tiền điện cho {{who}} theo bậc: 50 số đầu `{{p1}}`đ/số, 50 số tiếp `{{p2}}`đ/số, phần trên 100 số `{{p3}}`đ/số.\n"
        "- Đọc số điện bằng `int.TryParse`; nhập sai (hoặc âm) in 2 dòng `So dien khong hop le` và `Vui long nhap lai` rồi thôi (dùng `if/else`).\n"
        "- In tiền điện có `:N0`, rồi xếp mức bằng **switch expression** trên `soDien / 100`: 0 → `Tiet kiem`, 1 → `Binh thuong`, còn lại → `Cao`."),
  expect="So dien (kWh): [[{{kwh}}]]\n{{o1}}\n{{o2}}",
  hints=["Tính bậc: `if (soDien <= 50) ... else if (soDien <= 100) ... else ...`.", "Ví dụ 130 số: 50×p1 + 50×p2 + 30×p3."],
  sol=('const int P1 = {{p1}}, P2 = {{p2}}, P3 = {{p3}};\nConsole.Write("So dien (kWh): ");\nbool ok = int.TryParse(Console.ReadLine(), out int soDien);\nif (!ok || soDien < 0)\n{\n    Console.WriteLine("So dien khong hop le");\n    Console.WriteLine("Vui long nhap lai");\n}\nelse\n{\n'
       '    int tien;\n    if (soDien <= 50)\n        tien = soDien * P1;\n    else if (soDien <= 100)\n        tien = 50 * P1 + (soDien - 50) * P2;\n    else\n        tien = 50 * P1 + 50 * P2 + (soDien - 100) * P3;\n'
       '    string muc = (soDien / 100) switch\n    {\n        0 => "Tiet kiem",\n        1 => "Binh thuong",\n        _ => "Cao"\n    };\n    Console.WriteLine($"Tien dien: {tien:N0} dong");\n    Console.WriteLine($"Muc su dung: {muc}");\n}'),
  derive=lambda r: (lambda k: dict(o1="So dien khong hop le", o2="Vui long nhap lai") if k is None or k < 0 else dict(
        o1=f"Tien dien: {(k * int(r['p1']) if k <= 50 else 50 * int(r['p1']) + (k - 50) * int(r['p2']) if k <= 100 else 50 * int(r['p1']) + 50 * int(r['p2']) + (k - 100) * int(r['p3'])):,} dong",
        o2=f"Muc su dung: {['Tiet kiem', 'Binh thuong'][k // 100] if k // 100 < 2 else 'Cao'}"))(int(r["kwh"]) if r["kwh"].lstrip("-").isdigit() else None),
  rows=[
    dict(who="nhà Andrew", kwh="130", p1="1893", p2="1956", p3="2271"),
    dict(who="phòng trọ", kwh="45", p1="1893", p2="1956", p3="2271"),
    dict(who="tiệm cà phê", kwh="320", p1="1893", p2="1956", p3="2271"),
    dict(who="nhà bác Tư", kwh="mot tram", p1="1893", p2="1956", p3="2271"),
    dict(who="căn hộ", kwh="100", p1="1806", p2="1866", p3="2167"),
    dict(who="văn phòng nhỏ", kwh="215", p1="1806", p2="1866", p3="2167"),
    dict(who="nhà kho", kwh="-20", p1="1806", p2="1866", p3="2167"),
  ])
