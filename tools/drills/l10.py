"""Level 10 - Collections: t10a (List<T>), t10b (Dictionary, HashSet, Queue, Stack)"""
from lib import T

def fmt(x):
    if float(x).is_integer(): return str(int(x))
    return repr(float(x))

def strs(s): return [x.strip() for x in s.split(",")]
def q(lst): return ", ".join(f'"{x}"' for x in lst)

# ============ t10a ============
def ops(r):
    L = strs(r["init"])
    L.append(r["add"]); L.insert(0, r["ins"]); L.remove(r["rem"]); L.pop(1)
    return dict(initC=q(strs(r["init"])), final=", ".join(L), cnt=len(L), has=str(r["chk"] in L))

T("r10a.1", "code", "t10a", "Thêm, chèn, xóa: {{what}}", 1,
  task=("Danh sách {{what}}: `new List<string> { ... }` gồm {{init}}. Lần lượt:\n"
        "1. `Add(\"{{add}}\")`\n2. `Insert(0, \"{{ins}}\")`\n3. `Remove(\"{{rem}}\")`\n4. `RemoveAt(1)`\n\n"
        "In danh sách cuối (`string.Join`), số phần tử (`Count`) và có chứa `{{chk}}` không (`Contains`)."),
  expect="Danh sach: {{final}}\nSo luong: {{cnt}}\nCo {{chk}}: {{has}}",
  hints=["Sau mỗi thao tác, vị trí các phần tử thay đổi — viết ra giấy danh sách sau từng bước."],
  sol='var ds = new List<string> { {{initC}} };\nds.Add("{{add}}");\nds.Insert(0, "{{ins}}");\nds.Remove("{{rem}}");\nds.RemoveAt(1);\nConsole.WriteLine("Danh sach: " + string.Join(", ", ds));\nConsole.WriteLine($"So luong: {ds.Count}");\nConsole.WriteLine($"Co {{chk}}: {ds.Contains("{{chk}}")}");',
  derive=ops,
  rows=[dict(what=w, init=i, add=a, ins=n, rem=m, chk=c) for w, i, a, n, m, c in [
    ("hàng chờ khám", "Lan, Minh, Hoa", "Tuan", "Cu Ba", "Minh", "Lan"), ("món đã gọi", "Pho, Bun cha, Nem", "Tra da", "Goi cuon", "Nem", "Pho"),
    ("playlist", "Bai 1, Bai 2, Bai 3, Bai 4", "Bai 5", "Intro", "Bai 3", "Bai 2"), ("việc cần làm", "Email, Hop, Bao cao", "Hoc C#", "Uong ca phe", "Hop", "Email"),
    ("khách mời", "Anh Tuan, Chi Vy, Ban Khoa", "Co Lan", "Sep", "Chi Vy", "Ban Khoa"), ("giỏ hàng", "But, Vo, Thuoc ke", "Tay", "Cap sach", "Vo", "But"),
    ("trạm dừng", "Ben Thanh, Nha Tho, Cho Lon", "Phu My Hung", "San bay", "Nha Tho", "Ben Thanh"), ("đội hình", "Nam, Phuc, Dat, Khang", "Son", "Hung", "Dat", "Nam")]])

T("r10a.2", "code", "t10a", "Lọc vào List: {{what}}", 1,
  task="Từ mảng {{what}} `int[] a = { {{arr}} };`, dùng `foreach` đưa các phần tử **{{cond_t}}** vào một `List<int>` mới, rồi in danh sách và `Count`.",
  expect="{{lst}}\nCo {{cnt}} phan tu",
  hints=["`var kq = new List<int>(); foreach (int x in a) if ({{cond}}) kq.Add(x);`"],
  sol='int[] a = { {{arr}} };\nvar kq = new List<int>();\nforeach (int x in a)\n{\n    if ({{cond}}) kq.Add(x);\n}\nConsole.WriteLine(string.Join(", ", kq));\nConsole.WriteLine($"Co {kq.Count} phan tu");',
  derive=lambda r: (lambda k: dict(lst=", ".join(map(str, k)), cnt=len(k)))([int(x) for x in r["arr"].split(",") if eval(r["cond"].replace("&&", " and ").replace("||", " or "), {}, dict(x=int(x)))]),
  rows=[dict(what=w, arr=a, cond=c, cond_t=t) for w, a, c, t in [
    ("điểm", "45, 78, 92, 50, 33, 67", "x >= 50", "≥ 50"), ("giá (nghìn)", "120, 350, 99, 480, 250", "x < 300", "< 300"), ("số bước", "9500, 12000, 7800, 10000, 15300", "x >= 10000", "≥ 10000"),
    ("số chẵn", "3, 8, 11, 14, 20, 7, 6", "x % 2 == 0", "chẵn"), ("tuổi", "12, 18, 25, 16, 40, 17", "x >= 18", "≥ 18"), ("nhiệt độ", "28, 35, 31, 37, 30, 36", "x > 34", "> 34"),
    ("số đơn mỗi ngày", "15, 42, 8, 33, 50, 27", "x >= 20 && x <= 45", "từ 20 đến 45")]])

T("r10a.3", "code", "t10a", "Không thêm trùng: {{what}}", 2,
  task="{{what}}: lần lượt thêm các món `{{seq}}` vào `List<string>`, nhưng **chỉ thêm nếu chưa có** (`Contains`). Món trùng thì in `Da co: <mon>`. Cuối cùng in danh sách.",
  expect="{{lines}}",
  hints=["Duyệt mảng các món cần thêm; `if (ds.Contains(m)) ... else ds.Add(m);`"],
  sol='string[] them = { {{seqC}} };\nvar ds = new List<string>();\nforeach (string m in them)\n{\n    if (ds.Contains(m))\n        Console.WriteLine($"Da co: {m}");\n    else\n        ds.Add(m);\n}\nConsole.WriteLine("Danh sach: " + string.Join(", ", ds));',
  derive=None, rows=[])

T("r10a.4", "code", "t10a", "Top 3 sau khi sắp xếp: {{what}}", 1,
  task="Danh sách {{what}} `new List<int> { {{arr}} }`. Dùng `Sort()` rồi `Reverse()` để in **3 giá trị lớn nhất** (dùng `for` với chỉ số 0, 1, 2).",
  expect="Top 1: {{t1}}\nTop 2: {{t2}}\nTop 3: {{t3}}",
  hints=["`ds.Sort(); ds.Reverse();` — sau đó `ds[0]` là lớn nhất."],
  sol='var ds = new List<int> { {{arr}} };\nds.Sort();\nds.Reverse();\nfor (int i = 0; i < 3; i++)\n{\n    Console.WriteLine($"Top {i + 1}: {ds[i]}");\n}',
  derive=lambda r: (lambda a: dict(t1=a[0], t2=a[1], t3=a[2]))(sorted([int(x) for x in r["arr"].split(",")], reverse=True)),
  rows=[dict(what=w, arr=a) for w, a in [
    ("điểm game", "1500, 2300, 980, 1750, 3100, 2050"), ("doanh số nhân viên", "120, 85, 140, 98, 133"), ("lượt xem video", "9800, 12400, 7300, 15100, 8600"),
    ("chiều cao (cm)", "168, 175, 159, 182, 171"), ("số like", "56, 102, 31, 88, 140, 77"), ("thời gian (giây) — lâu nhất", "312, 298, 345, 330, 287"), ("số bàn thắng", "7, 11, 9, 4, 13, 6")]])

T("r10a.5", "code", "t10a", "Tổng và trung bình List: {{what}}", 1,
  task="Tạo `List<double>` {{what}} gồm `{{arr}}` bằng cách `Add` từng phần tử (dùng `foreach` trên một mảng). In số phần tử, tổng và trung bình.",
  expect="So luong: {{n}}\nTong: {{s}}\nTrung binh: {{avg}}",
  hints=["`foreach (double x in ds) tong += x;` — trung bình = `tong / ds.Count`."],
  sol='double[] nguon = { {{arr}} };\nvar ds = new List<double>();\nforeach (double x in nguon) ds.Add(x);\ndouble tong = 0;\nforeach (double x in ds) tong += x;\nConsole.WriteLine($"So luong: {ds.Count}");\nConsole.WriteLine($"Tong: {tong}");\nConsole.WriteLine($"Trung binh: {tong / ds.Count}");',
  derive=lambda r: (lambda a: (lambda s: dict(n=len(a), s=fmt(s), avg=fmt(s / len(a))))(sum_seq(a)))([float(x) for x in r["arr"].split(",")]),
  rows=[dict(what=w, arr=a) for w, a in [
    ("cân nặng các kiện (kg)", "2.5, 4, 1.5, 6"), ("km chạy mỗi buổi", "5, 7.5, 6, 10, 8.5"), ("giờ học mỗi ngày", "1.5, 2, 0.5, 3"), ("lít xăng mỗi lần đổ", "4, 3.5, 5, 4.5"),
    ("điểm đánh giá", "4.5, 5, 3.5, 4, 5, 4"), ("chiều dài tấm gỗ (m)", "1.25, 2.5, 0.75, 1.5"), ("giá cổ phiếu (nghìn)", "25, 26.5, 24, 27.5")]])

def sum_seq(a):
    s = 0.0
    for x in a: s += x
    return s

T("r10a.6", "code", "t10a", "Nhập đến dòng trống: {{what}}", 2,
  task="Dùng `while (true)` đọc {{what}}, mỗi dòng một mục, thêm vào `List<string>`; gặp **dòng trống** thì dừng. In danh sách có số thứ tự.",
  expect="{{p}}: [[{{a}}]]\n{{p}}: [[{{b}}]]\n{{p}}: [[{{c}}]]\n{{p}}: [[]]\n1. {{a}}\n2. {{b}}\n3. {{c}}",
  hints=["`string s = Console.ReadLine(); if (string.IsNullOrEmpty(s)) break;`"],
  sol='var ds = new List<string>();\nwhile (true)\n{\n    Console.Write("{{p}}: ");\n    string s = Console.ReadLine();\n    if (string.IsNullOrEmpty(s)) break;\n    ds.Add(s);\n}\nfor (int i = 0; i < ds.Count; i++)\n{\n    Console.WriteLine($"{i + 1}. {ds[i]}");\n}',
  rows=[dict(what=w, p=p, a=a, b=b, c=c) for w, p, a, b, c in [
    ("việc cần làm", "Viec", "Tra email", "Hoc C#", "Di cho"), ("món cần mua", "Mon", "Trung", "Sua", "Banh mi"), ("tên khách", "Khach", "Anh Minh", "Chi Lan", "Co Ba"),
    ("phim muốn xem", "Phim", "Mat Biec", "Bo Gia", "Lat Mat 7"), ("sách muốn đọc", "Sach", "Sapiens", "Deep Work", "Nha Gia Kim"), ("địa điểm du lịch", "Dia diem", "Da Lat", "Hoi An", "Phu Quoc"),
    ("kỹ năng muốn học", "Ky nang", "C#", "SQL", "Git")]])

T("r10a.7", "fix", "t10a", "Sửa lỗi List: {{what}}", 1,
  task="Chương trình quản lý {{what}} không chạy được: `List` không có `Length`, và lệnh xóa dùng nhầm hàm. Sửa để in đúng.",
  starter='var ds = new List<string> { {{initC}} };\nds.RemoveAt("{{rem}}");\nConsole.WriteLine($"Con {ds.Length} muc: " + string.Join(", ", ds));',
  expect="Con {{n}} muc: {{rest}}",
  hints=["Đếm phần tử List dùng `Count`.", "Xóa theo **giá trị** dùng `Remove`, `RemoveAt` nhận **vị trí**."],
  sol='var ds = new List<string> { {{initC}} };\nds.Remove("{{rem}}");\nConsole.WriteLine($"Con {ds.Count} muc: " + string.Join(", ", ds));',
  derive=lambda r: (lambda L: dict(initC=q(L), n=len(L) - 1, rest=", ".join(x for x in L if x != r["rem"])))(strs(r["init"])),
  rows=[dict(what=w, init=i, rem=m) for w, i, m in [
    ("hàng tồn", "Ao, Quan, Mu, Giay", "Mu"), ("học viên", "An, Binh, Chi", "Binh"), ("tab đang mở", "Gmail, YouTube, GitHub, Docs", "YouTube"), ("nhắc việc", "Uong nuoc, Tap the duc, Doc sach", "Doc sach"),
    ("bạn bè", "Khoa, Linh, Phuc, Quan", "Khoa"), ("phòng trống", "101, 102, 205, 310", "205"), ("ứng dụng", "Zalo, Rider, Chrome", "Zalo")]])

# ============ t10b ============
T("r10b.1", "code", "t10b", "Kho hàng bằng Dictionary: {{what}}", 1,
  task="Kho {{what}}: `Dictionary<string, int>` gồm {{init_t}}. Lần lượt: bán 1 `{{sell}}` (giảm 1 nếu `ContainsKey`), nhập mới `{{newk}}` = `{{newv}}`, rồi in toàn bộ bằng `foreach (var kv in kho)`.",
  expect="{{lines}}",
  hints=["Thêm/ghi đè: `kho[\"{{newk}}\"] = {{newv}};`", "`foreach (var kv in kho) Console.WriteLine($\"{kv.Key}: {kv.Value}\");`"],
  sol='var kho = new Dictionary<string, int> { {{initC}} };\nif (kho.ContainsKey("{{sell}}")) kho["{{sell}}"]--;\nkho["{{newk}}"] = {{newv}};\nforeach (var kv in kho)\n{\n    Console.WriteLine($"{kv.Key}: {kv.Value}");\n}',
  derive=None, rows=[])

T("r10b.2", "code", "t10b", "Đếm tần suất từ: {{what}}", 2,
  task="Câu {{what}}: `\"{{s}}\"`. Dùng `Split(' ')` và `Dictionary<string, int>` để đếm mỗi từ xuất hiện mấy lần, in theo thứ tự gặp lần đầu.",
  expect="{{lines}}",
  hints=["`if (dem.ContainsKey(tu)) dem[tu]++; else dem[tu] = 1;`"],
  sol='string s = "{{s}}";\nvar dem = new Dictionary<string, int>();\nforeach (string tu in s.Split(\' \'))\n{\n    if (dem.ContainsKey(tu)) dem[tu]++;\n    else dem[tu] = 1;\n}\nforeach (var kv in dem)\n{\n    Console.WriteLine($"{kv.Key}: {kv.Value}");\n}',
  derive=None, rows=[])

T("r10b.3", "code", "t10b", "Tra cứu bằng TryGetValue: {{what}}", 1,
  task="{{what}}: `Dictionary<string, string>` gồm {{init_t}}. Hỏi tên cần tra, dùng `TryGetValue` để in kết quả hoặc `Khong co trong danh ba`.",
  expect="Tra: [[{{key}}]]\n{{res}}",
  hints=["`if (db.TryGetValue(ten, out string giaTri)) ... else ...`"],
  sol='var db = new Dictionary<string, string> { {{initC}} };\nConsole.Write("Tra: ");\nstring ten = Console.ReadLine();\nif (db.TryGetValue(ten, out string giaTri))\n    Console.WriteLine($"{ten}: {giaTri}");\nelse\n    Console.WriteLine("Khong co trong danh ba");',
  derive=None, rows=[])

T("r10b.4", "code", "t10b", "Lọc trùng bằng HashSet: {{what}}", 1,
  task="{{what}}: `{{arr}}` (có trùng). Thêm lần lượt vào `HashSet<{{ty}}>`, đếm số lần `Add` trả về `false` (bị trùng). In số phần tử khác nhau, số lần trùng và danh sách.",
  expect="Khac nhau: {{u}}\nBi trung: {{d}}\nDanh sach: {{lst}}",
  hints=["`if (!tap.Add(x)) trung++;` — `Add` trả về `false` nếu đã có."],
  sol='{{ty}}[] a = { {{arrC}} };\nvar tap = new HashSet<{{ty}}>();\nint trung = 0;\nforeach (var x in a)\n{\n    if (!tap.Add(x)) trung++;\n}\nConsole.WriteLine($"Khac nhau: {tap.Count}");\nConsole.WriteLine($"Bi trung: {trung}");\nConsole.WriteLine("Danh sach: " + string.Join(", ", tap));',
  derive=lambda r: (lambda a: (lambda uniq: dict(arrC=(q(a) if r["ty"] == "string" else ", ".join(a)), u=len(uniq), d=len(a) - len(uniq), lst=", ".join(uniq)))(list(dict.fromkeys(a))))(strs(r["arr"])),
  rows=[dict(what=w, arr=a, ty=t) for w, a, t in [
    ("Email đăng ký", "an@mail.com, binh@mail.com, an@mail.com, chi@mail.com, binh@mail.com", "string"), ("Mã đơn quét được", "101, 102, 101, 103, 104, 102, 101", "int"),
    ("Thành phố khách đến", "Ha Noi, Hue, Ha Noi, Da Nang, Hue, Can Tho", "string"), ("Số vé đã soát", "5, 8, 5, 12, 8, 3", "int"), ("Tag bài viết", "csharp, dotnet, csharp, linq, dotnet, async", "string"),
    ("Số phòng đã dọn", "201, 202, 201, 305, 202, 410, 305", "int"), ("Tên người check-in", "Lan, Minh, Lan, Hoa, Minh, Lan", "string")]])

T("r10b.5", "code", "t10b", "Hàng đợi Queue: {{what}}", 1,
  task="{{what}}: `Enqueue` lần lượt {{seq}}. Phục vụ 2 người (`Dequeue`, in tên), rồi in người kế tiếp (`Peek`) và số người còn chờ (`Count`).",
  expect="Phuc vu: {{a}}\nPhuc vu: {{b}}\nKe tiep: {{c}}\nCon cho: {{left}}",
  hints=["Queue: vào trước ra trước (FIFO)."],
  sol='var hang = new Queue<string>();\n{{enq}}\nConsole.WriteLine($"Phuc vu: {hang.Dequeue()}");\nConsole.WriteLine($"Phuc vu: {hang.Dequeue()}");\nConsole.WriteLine($"Ke tiep: {hang.Peek()}");\nConsole.WriteLine($"Con cho: {hang.Count}");',
  derive=lambda r: (lambda L: dict(enq=" ".join(f'hang.Enqueue("{x}");' for x in L), a=L[0], b=L[1], c=L[2], left=len(L) - 2))(strs(r["seq"])),
  rows=[dict(what=w, seq=s) for w, s in [
    ("Quầy thu ngân", "Lan, Minh, Hoa, Tuan"), ("Phòng khám", "Ba Nam, Co Thu, Anh Duc, Be Na, Chu Sau"), ("Máy in văn phòng", "bao-cao.pdf, hop-dong.docx, anh.png"),
    ("Tổng đài", "Khach 01, Khach 02, Khach 03, Khach 04"), ("Hàng chờ xe buýt", "An, Binh, Chi, Dung, Em"), ("Đơn bếp", "Pho bo, Com ga, Bun cha, Mi xao"), ("Hàng chờ tải file", "video1.mp4, video2.mp4, video3.mp4, video4.mp4")]])

T("r10b.6", "code", "t10b", "Hoàn tác bằng Stack: {{what}}", 1,
  task="{{what}}: `Push` lần lượt các thao tác {{seq}}. Hoàn tác 2 lần (`Pop`, in thao tác bị hủy), rồi in thao tác hiện tại (`Peek`) và số thao tác còn (`Count`).",
  expect="Hoan tac: {{a}}\nHoan tac: {{b}}\nHien tai: {{c}}\nCon lai: {{left}}",
  hints=["Stack: vào sau ra trước (LIFO) — Pop lấy phần tử Push gần nhất."],
  sol='var lichSu = new Stack<string>();\n{{push}}\nConsole.WriteLine($"Hoan tac: {lichSu.Pop()}");\nConsole.WriteLine($"Hoan tac: {lichSu.Pop()}");\nConsole.WriteLine($"Hien tai: {lichSu.Peek()}");\nConsole.WriteLine($"Con lai: {lichSu.Count}");',
  derive=lambda r: (lambda L: dict(push=" ".join(f'lichSu.Push("{x}");' for x in L), a=L[-1], b=L[-2], c=L[-3], left=len(L) - 2))(strs(r["seq"])),
  rows=[dict(what=w, seq=s) for w, s in [
    ("Trình soạn thảo", "Go chu, In dam, Doi mau, Xoa dong"), ("Trình duyệt", "Google, GitHub, Docs, YouTube, Gmail"), ("Vẽ hình", "Ve tron, Ve vuong, To mau"),
    ("Chỉnh ảnh", "Cat anh, Tang sang, Loc mau, Them chu"), ("Game cờ", "Nuoc 1, Nuoc 2, Nuoc 3, Nuoc 4, Nuoc 5"), ("Excel", "Nhap so, Ke bang, Them cong thuc, Doi font"),
    ("Chồng đĩa", "Dia 1, Dia 2, Dia 3, Dia 4")]])

T("r10b.7", "code", "t10b", "Kiểm tra ngoặc bằng Stack: {{what}}", 3,
  task="Biểu thức {{what}}: `\"{{s}}\"`. Dùng `Stack<char>`: gặp `(` `[` `{` thì `Push`; gặp ngoặc đóng thì `Pop` và kiểm tra khớp. Cuối cùng stack phải rỗng. In `Hop le` hoặc `Khong hop le`.",
  expect="{{res}}",
  hints=["Gặp ngoặc đóng mà stack rỗng hoặc ngoặc mở không khớp → không hợp lệ (dùng biến `bool ok` và `break`)."],
  sol=('string s = "{{s}}";\nvar st = new Stack<char>();\nbool ok = true;\nforeach (char c in s)\n{\n    if (c == \'(\' || c == \'[\' || c == \'{\')\n        st.Push(c);\n    else if (c == \')\' || c == \']\' || c == \'}\')\n    {\n'
       '        if (st.Count == 0) { ok = false; break; }\n        char mo = st.Pop();\n        if ((c == \')\' && mo != \'(\') || (c == \']\' && mo != \'[\') || (c == \'}\' && mo != \'{\'))\n        {\n            ok = false;\n            break;\n        }\n    }\n}\n'
       'if (st.Count > 0) ok = false;\nConsole.WriteLine(ok ? "Hop le" : "Khong hop le");'),
  derive=lambda r: dict(res="Hop le" if balanced(r["s"]) else "Khong hop le"),
  rows=[dict(what=w, s=s) for w, s in [("toán học", "(a + b) * [c - d]"), ("code", "if (x[0] == 1) { y(); }"), ("lỗi", "(a + b]"), ("thiếu đóng", "((x + 1) * 2"),
                                       ("lồng nhau", "{[()()]}"), ("thừa đóng", "a + b)"), ("JSON", "{ \\\"a\\\": [1, 2] }"), ("đảo thứ tự", "([)]")]])

def balanced(s):
    st = []
    pair = {")": "(", "]": "[", "}": "{"}
    for c in s:
        if c in "([{": st.append(c)
        elif c in ")]}":
            if not st or st.pop() != pair[c]: return False
    return not st

# r10a.3, r10b.1-3: so dong output thay doi theo boi canh -> ghep o derive bang cac bien co dinh
import lib
for t in lib.TEMPLATES:
    if t["id"] == "r10a.3":
        t["expect"] = "Da co: {{d1}}\nDa co: {{d2}}\nDanh sach: {{lst}}"
        t["derive"] = lambda r: (lambda L: (lambda seen, dups: dict(seqC=q(L), d1=dups[0], d2=dups[1], lst=", ".join(seen)))(*dedup(L)))(strs(r["seq"]))
        t["rows"] = [dict(what=w, seq=s) for w, s in [
            ("Giỏ hàng", "Sua, Banh mi, Sua, Trung, Banh mi"), ("Danh sách khách mời", "Lan, Minh, Hoa, Lan, Minh"), ("Thẻ tag", "csharp, linq, csharp, async, linq"),
            ("Phòng đã đặt", "101, 205, 101, 310, 205"), ("Từ vựng mới", "apple, book, apple, cat, book"), ("Bài hát yêu thích", "Bai A, Bai B, Bai C, Bai A, Bai B"), ("Mã giảm giá đã dùng", "SALE10, FREESHIP, SALE10, VIP, FREESHIP")]]
    if t["id"] == "r10b.1":
        t["expect"] = "{{k1}}: {{v1n}}\n{{k2}}: {{v2n}}\n{{k3}}: {{v3n}}\n{{newk}}: {{newv}}"
        t["derive"] = lambda r: dict(init_t=f'{r["k1"]} = {r["v1"]}, {r["k2"]} = {r["v2"]}, {r["k3"]} = {r["v3"]}',
                                     initC=", ".join(f'["{r[k]}"] = {r[v]}' for k, v in (("k1", "v1"), ("k2", "v2"), ("k3", "v3"))),
                                     **{f"v{i}n": int(r[f"v{i}"]) - (1 if r[f"k{i}"] == r["sell"] else 0) for i in (1, 2, 3)})
        t["rows"] = [dict(what=w, k1=a, v1=x, k2=b, v2=y, k3=c, v3=z, sell=s, newk=n, newv=v) for w, a, x, b, y, c, z, s, n, v in [
            ("trái cây", "tao", "10", "cam", "5", "chuoi", "8", "cam", "xoai", "12"), ("văn phòng phẩm", "but", "120", "vo", "45", "thuoc", "8", "vo", "keo", "30"),
            ("đồ uống", "tra", "24", "ca phe", "18", "nuoc ngot", "36", "tra", "sua", "20"), ("áo thun", "S", "6", "M", "14", "L", "9", "M", "XL", "4"),
            ("linh kiện", "chuot", "15", "ban phim", "7", "tai nghe", "11", "ban phim", "webcam", "5"), ("sách", "Sapiens", "3", "Deep Work", "5", "Atomic", "2", "Atomic", "Dune", "6"),
            ("vé", "thuong", "200", "VIP", "40", "doi", "60", "VIP", "tre em", "80")]]
    if t["id"] == "r10b.2":
        t["expect"] = "{{l1}}\n{{l2}}\n{{l3}}\n{{l4}}"
        t["derive"] = lambda r: (lambda d: dict(**{f"l{i + 1}": f"{k}: {v}" for i, (k, v) in enumerate(d.items())}))(count_words(r["s"]))
        t["rows"] = [dict(what=w, s=s) for w, s in [
            ("tập luyện", "chay chay boi chay ta boi nhay"), ("ăn uống", "pho com pho bun com pho banh"), ("thời tiết", "nang mua nang gio nang mua lanh"),
            ("học tập", "doc viet doc nghe noi doc nghe"), ("màu sắc", "do xanh do vang xanh do tim"), ("thú cưng", "meo cho meo ca cho meo chim"), ("ngôn ngữ", "csharp java csharp go java csharp python")]]
    if t["id"] == "r10b.3":
        t["derive"] = lambda r: dict(init_t=", ".join(f'{r[f"k{i}"]} → {r[f"v{i}"]}' for i in (1, 2, 3)),
                                     initC=", ".join(f'["{r[f"k{i}"]}"] = "{r[f"v{i}"]}"' for i in (1, 2, 3)),
                                     res=next((f'{r["key"]}: {r[f"v{i}"]}' for i in (1, 2, 3) if r[f"k{i}"] == r["key"]), "Khong co trong danh ba"))
        t["rows"] = [dict(what=w, k1=a, v1=x, k2=b, v2=y, k3=c, v3=z, key=k) for w, a, x, b, y, c, z, k in [
            ("Danh bạ", "Me", "0901 111 222", "Bo", "0902 333 444", "Sep", "0903 555 666", "Sep"), ("Mã sân bay", "SGN", "Tan Son Nhat", "HAN", "Noi Bai", "DAD", "Da Nang", "HUI"),
            ("Từ điển", "apple", "qua tao", "book", "quyen sach", "cat", "con meo", "book"), ("Phòng ban", "Lan", "Ke toan", "Minh", "Ky thuat", "Hoa", "Nhan su", "Lan"),
            ("Biển số tỉnh", "29", "Ha Noi", "43", "Da Nang", "51", "TP HCM", "65"), ("Mã màu", "do", "#FF0000", "xanh", "#00FF00", "lam", "#0000FF", "lam"),
            ("Giờ mở cửa", "Thu vien", "8h-20h", "Ho boi", "6h-21h", "Gym", "5h-22h", "Gym")]]

def dedup(L):
    seen, dups = [], []
    for x in L:
        if x in seen: dups.append(x)
        else: seen.append(x)
    return seen, dups

def count_words(s):
    d = {}
    for w in s.split(" "): d[w] = d.get(w, 0) + 1
    return d

# ============ Tong hop Level 10 ============
T("r10x.1", "code", "t9a+t10a+t10b", "Tổng hợp L10 · Quản lý điểm danh {{what}}", 3,
  task=("{{what}}: danh sách lượt quẹt thẻ (có quẹt trùng) `{{seq}}`. Viết chương trình:\n"
        "- `Dictionary<string, int>` đếm số lần quẹt của mỗi người\n- `List<string>` những người quẹt **từ 2 lần trở lên** (theo thứ tự gặp lần đầu)\n"
        "- Hàm `static string NguoiNhieuNhat(Dictionary<string, int> d)` trả về người quẹt nhiều nhất (bằng nhau lấy người gặp trước)\n"
        "In số người khác nhau, danh sách quẹt nhiều lần và người nhiều nhất."),
  expect="So nguoi: {{n}}\nQuet nhieu lan: {{multi}}\nNhieu nhat: {{top}}",
  hints=["Duyệt `foreach (var kv in d)` và dùng `>` (không phải `>=`) để giữ người gặp trước khi bằng nhau."],
  sol=('string[] quet = { {{seqC}} };\nvar dem = new Dictionary<string, int>();\nforeach (string t in quet)\n{\n    if (dem.ContainsKey(t)) dem[t]++;\n    else dem[t] = 1;\n}\nvar nhieuLan = new List<string>();\nforeach (var kv in dem)\n{\n    if (kv.Value >= 2) nhieuLan.Add(kv.Key);\n}\n'
       'Console.WriteLine($"So nguoi: {dem.Count}");\nConsole.WriteLine("Quet nhieu lan: " + string.Join(", ", nhieuLan));\nConsole.WriteLine($"Nhieu nhat: {NguoiNhieuNhat(dem)}");\n\n'
       'static string NguoiNhieuNhat(Dictionary<string, int> d)\n{\n    string ten = "";\n    int max = 0;\n    foreach (var kv in d)\n    {\n        if (kv.Value > max)\n        {\n            max = kv.Value;\n            ten = kv.Key;\n        }\n    }\n    return ten;\n}'),
  derive=lambda r: (lambda L: (lambda d: dict(seqC=q(L), n=len(d), multi=", ".join(k for k, v in d.items() if v >= 2), top=max(d.items(), key=lambda kv: kv[1])[0]))(count_words(" ".join(x.replace(" ", "_") for x in L))))(strs(r["seq"])),
  rows=[dict(what=w, seq=s) for w, s in [
    ("Phòng gym", "Lan, Minh, Lan, Hoa, Minh, Lan, Tuan"), ("Thư viện", "An, Binh, Chi, An, Dung, Binh"), ("Văn phòng", "Khoa, Linh, Phuc, Linh, Khoa, Linh, Quan"),
    ("Hồ bơi", "Vy, Nam, Vy, Nam, Oanh"), ("Lớp học", "Hung, Ngoc, Son, Hung, Ngoc, Hung, Ngoc"), ("Nhà xe", "Bao, Cuong, Dat, Bao, Giang, Cuong, Bao"), ("Phòng lab", "Tam, Uyen, Tam, Xuan, Uyen, Yen")]])
