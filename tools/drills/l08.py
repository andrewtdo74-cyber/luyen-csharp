"""Level 8 - Chuoi va ky tu: t8a (phuong thuc string), t8b (char, StringBuilder)"""
from lib import T, esc

# ============ t8a ============
T("r8a.1", "code", "t8a", "Chuẩn hóa tên: {{what}}", 1,
  task="Người dùng gõ {{what}} có thừa khoảng trắng hai đầu. Hỏi chuỗi, dùng `Trim()` và `ToUpper()` để chuẩn hóa, in kèm độ dài trước và sau khi Trim.",
  expect="{{p}}: [[{{raw}}]]\nChuan hoa: {{up}}\nDo dai truoc: {{l1}}\nDo dai sau: {{l2}}",
  hints=["`string s = Console.ReadLine(); string t = s.Trim();` — `s.Length` khác `t.Length`."],
  sol='Console.Write("{{p}}: ");\nstring s = Console.ReadLine();\nstring t = s.Trim();\nConsole.WriteLine($"Chuan hoa: {t.ToUpper()}");\nConsole.WriteLine($"Do dai truoc: {s.Length}");\nConsole.WriteLine($"Do dai sau: {t.Length}");',
  derive=lambda r: dict(up=r["raw"].strip().upper(), l1=len(r["raw"]), l2=len(r["raw"].strip())),
  flags="nopaste",
  rows=[dict(what=w, p=p, raw=x) for w, p, x in [
    ("họ tên", "Ho ten", "  nguyen van an"), ("mã giảm giá", "Ma", " sale50   "), ("tên thành phố", "Thanh pho", "   da nang"), ("biển số xe", "Bien so", "  59x1-23456"),
    ("mã sinh viên", "MSSV", " cs2026abc"), ("tên sản phẩm", "San pham", "  ban phim co"), ("tên đội", "Doi", "    team rocket")]])

T("r8a.2", "code", "t8a", "Tách CSV: {{what}}", 1,
  task="Chuỗi {{what}}: `\"{{csv}}\"`. Dùng `Split(',')` tách ra, in từng phần có số thứ tự, rồi nối lại bằng `string.Join(\" | \", ...)`.",
  expect="{{lines}}\n{{joined}}",
  hints=["`string[] parts = s.Split(',');` rồi `for` với chỉ số."],
  sol='string s = "{{csv}}";\nstring[] parts = s.Split(\',\');\nfor (int i = 0; i < parts.Length; i++)\n{\n    Console.WriteLine($"{i + 1}. {parts[i]}");\n}\nConsole.WriteLine(string.Join(" | ", parts));',
  derive=None, rows=[])

T("r8a.3", "code", "t8a", "Kiểm duyệt từ: {{what}}", 1,
  task="Bình luận {{what}}: `\"{{text}}\"`. Nếu chứa từ `{{bad}}` (`Contains`) thì in `Co tu cam` và in bình luận sau khi thay bằng `***` (`Replace`); ngược lại in `Hop le`.",
  expect="{{out}}",
  hints=["`if (s.Contains(\"{{bad}}\")) { ... s.Replace(\"{{bad}}\", \"***\") ... }`"],
  sol='string s = "{{text}}";\nif (s.Contains("{{bad}}"))\n{\n    Console.WriteLine("Co tu cam");\n    Console.WriteLine(s.Replace("{{bad}}", "***"));\n}\nelse\n{\n    Console.WriteLine("Hop le");\n}',
  derive=None, rows=[])

T("r8a.4", "code", "t8a", "Cắt chuỗi theo vị trí: {{what}}", 2,
  task="{{what}}: `\"{{s}}\"`. Dùng `IndexOf('{{sep}}')` tìm dấu `{{sep}}`, rồi `Substring` lấy **phần trước** và **phần sau** dấu đó.",
  expect="Truoc: {{a}}\nSau: {{b}}",
  hints=["`int k = s.IndexOf('{{sep}}');` → `s.Substring(0, k)` và `s.Substring(k + 1)`."],
  sol="string s = \"{{s}}\";\nint k = s.IndexOf('{{sep}}');\nConsole.WriteLine($\"Truoc: {s.Substring(0, k)}\");\nConsole.WriteLine($\"Sau: {s.Substring(k + 1)}\");",
  derive=lambda r: (lambda k: dict(a=r["s"][:k], b=r["s"][k + 1:]))(r["s"].index(r["sep"])),
  rows=[dict(what=w, s=s, sep=c) for w, s, c in [
    ("Email", "andrew@technologymag.net", "@"), ("Giờ hẹn", "19:45", ":"), ("Mã sản phẩm", "SP-20261", "-"), ("Tên file", "bao-cao_thang12.xlsx", "_"),
    ("Tọa độ", "10.77;106.70", ";"), ("Cặp tài khoản", "admin=matkhau123", "="), ("Đường dẫn web", "luyen-csharp.vercel.app/hoc", "/")]])

T("r8a.5", "code", "t8a", "Đếm ký tự: {{what}}", 1,
  task="Câu {{what}}: `\"{{s}}\"`. Duyệt từng ký tự bằng `foreach (char c in s)` để đếm có bao nhiêu ký tự `'{{ch}}'`, rồi in vị trí xuất hiện đầu tiên (`IndexOf`, đếm từ 0).",
  expect="So lan '{{ch}}': {{n}}\nVi tri dau tien: {{first}}",
  hints=["`if (c == '{{ch}}') dem++;`"],
  sol="string s = \"{{s}}\";\nint dem = 0;\nforeach (char c in s)\n{\n    if (c == '{{ch}}') dem++;\n}\nConsole.WriteLine($\"So lan '{{ch}}': {dem}\");\nConsole.WriteLine($\"Vi tri dau tien: {s.IndexOf('{{ch}}')}\");",
  derive=lambda r: dict(n=r["s"].count(r["ch"]), first=r["s"].find(r["ch"])),
  rows=[dict(what=w, s=s, ch=c) for w, s, c in [
    ("khẩu hiệu", "hoc lap trinh moi ngay", "a"), ("địa chỉ", "12 Le Loi, Quan 1, TP HCM", ","), ("tên miền", "www.technologymag.net", "."), ("câu đố", "banana and papaya", "a"),
    ("mã vạch", "1010011101", "1"), ("đoạn chat", "ok ok ok, hen gap!", "o"), ("ngày tháng", "11/12/2026", "/")]])

T("r8a.6", "code", "t8a", "Kiểm tra đuôi file: {{what}}", 1,
  task="Hỏi tên file {{what}}. Dùng `EndsWith` để phân loại: `.{{e1}}` → `{{t1}}`, `.{{e2}}` → `{{t2}}`, còn lại `Khong ho tro`. Dùng `StartsWith(\"{{pre}}\")` để in thêm `File tam` nếu đúng.",
  expect="Ten file: [[{{f}}]]\n{{res}}{{tmp}}",
  hints=["Hai câu `if` riêng: một cho đuôi file, một cho tiền tố."],
  sol=('Console.Write("Ten file: ");\nstring f = Console.ReadLine();\nif (f.EndsWith(".{{e1}}"))\n    Console.WriteLine("{{t1}}");\nelse if (f.EndsWith(".{{e2}}"))\n    Console.WriteLine("{{t2}}");\nelse\n    Console.WriteLine("Khong ho tro");\n'
       'if (f.StartsWith("{{pre}}"))\n    Console.WriteLine("File tam");'),
  derive=lambda r: dict(res=r["t1"] if r["f"].endswith("." + r["e1"]) else r["t2"] if r["f"].endswith("." + r["e2"]) else "Khong ho tro", tmp="\u0000" if False else ""),
  rows=[], )

T("r8a.7", "code", "t8a", "So khớp không phân biệt hoa thường: {{what}}", 2,
  task="Đáp án {{what}} là `\"{{ans}}\"`. Hỏi người dùng, so với đáp án **không phân biệt hoa thường** bằng `string.Equals(a, b, StringComparison.OrdinalIgnoreCase)` (nhớ `Trim()` trước).",
  expect="{{p}}: [[{{typed}}]]\n{{res}}",
  hints=["`string.Equals(nhap.Trim(), \"{{ans}}\", StringComparison.OrdinalIgnoreCase)`"],
  sol='Console.Write("{{p}}: ");\nstring nhap = Console.ReadLine();\nbool dung = string.Equals(nhap.Trim(), "{{ans}}", StringComparison.OrdinalIgnoreCase);\nConsole.WriteLine(dung ? "{{ok}}" : "{{no}}");',
  derive=lambda r: dict(res=r["ok"] if r["typed"].strip().lower() == r["ans"].lower() else r["no"]),
  flags="nopaste",
  rows=[dict(what=w, ans=a, p=p, typed=t, ok=o, no=n) for w, a, p, t, o, n in [
    ("câu đố thủ đô Nhật Bản", "Tokyo", "Thu do Nhat Ban", "tokyo", "Chinh xac!", "Sai roi"), ("mã xác nhận", "XN2026", "Ma xac nhan", " xn2026 ", "Xac nhan thanh cong", "Ma khong dung"),
    ("tên ngôn ngữ đang học", "CSharp", "Ngon ngu", "Java", "Dung roi", "Chua dung"), ("mật khẩu phòng (không phân biệt hoa)", "Mochi", "Mat khau", "MOCHI", "Mo cua", "Sai mat khau"),
    ("màu cờ Việt Nam", "Do", "Mau nen", "do", "Chuan!", "Khong phai"), ("tên hành tinh đỏ", "Sao Hoa", "Hanh tinh do", "sao hoa", "Gioi lam", "Thu lai"),
    ("đơn vị đo điện trở", "Ohm", "Don vi", "volt", "Dung", "Sai")]])

# r8a.2 rows (4 phan tu) va r8a.3, r8a.6 rows
import lib
for t in lib.TEMPLATES:
    if t["id"] == "r8a.2":
        t["expect"] = "1. {{a}}\n2. {{b}}\n3. {{c}}\n4. {{d}}\n{{joined}}"
        t["derive"] = lambda r: (lambda p: dict(a=p[0], b=p[1], c=p[2], d=p[3], joined=" | ".join(p)))(r["csv"].split(","))
        t["rows"] = [dict(what=w, csv=c) for w, c in [
            ("đơn hàng", "DH001,Ban phim,2,890000"), ("học viên", "Mai,24,CSharp,Ha Noi"), ("thời tiết", "Hue,27,Mua,85%"), ("chuyến bay", "VN123,SGN,HAN,07:30"),
            ("sách", "Sapiens,Harari,512,2011"), ("nhân viên", "NV07,Tuan,Ky thuat,18000000"), ("sản phẩm", "SP99,Tai nghe,Sony,1290000"), ("địa chỉ", "12,Le Loi,Quan 1,TP HCM")]]
    if t["id"] == "r8a.3":
        t["expect"] = "{{o1}}{{nl}}{{o2}}"
    if t["id"] == "r8a.6":
        pass

# viet lai r8a.3 va r8a.6 cho ro: so dong output co dinh
lib.TEMPLATES[:] = [t for t in lib.TEMPLATES if t["id"] not in ("r8a.3", "r8a.6")]

T("r8a.3", "code", "t8a", "Kiểm duyệt từ: {{what}}", 1,
  task="Bình luận {{what}}: `\"{{text}}\"`. Dùng `Contains` kiểm tra từ `{{bad}}`, in `True/False`; rồi in bình luận sau khi thay `{{bad}}` bằng `***` (`Replace` — không có từ đó thì chuỗi giữ nguyên).",
  expect="Co tu cam: {{has}}\n{{clean}}",
  hints=["`Console.WriteLine($\"Co tu cam: {s.Contains(\\\"{{bad}}\\\")}\");` — hoặc lưu `bool co = s.Contains(...)` trước."],
  sol='string s = "{{text}}";\nbool co = s.Contains("{{bad}}");\nConsole.WriteLine($"Co tu cam: {co}");\nConsole.WriteLine(s.Replace("{{bad}}", "***"));',
  derive=lambda r: dict(has=str(r["bad"] in r["text"]), clean=r["text"].replace(r["bad"], "***")),
  rows=[dict(what=w, text=t, bad=b) for w, t, b in [
    ("dưới video", "video nay do qua, do that", "do"), ("đánh giá sản phẩm", "hang tot, giao nhanh", "te"), ("góp ý quán", "phuc vu cham, do an nguoi", "nguoi"),
    ("chat game", "noob qua di, noob that", "noob"), ("bình luận bài viết", "bai viet hay, cam on", "spam"), ("tin nhắn nhóm", "ai lam bai chua? lam bieng qua", "lam bieng"),
    ("phản hồi khách", "nhan vien thai do te, rat te", "te")]])

T("r8a.6", "code", "t8a", "Kiểm tra tên file: {{what}}", 1,
  task="Tên file {{what}}: `\"{{f}}\"`. In 3 dòng `True/False`: có đuôi `.{{ext}}` không (`EndsWith`), có bắt đầu bằng `{{pre}}` không (`StartsWith`), và tên file viết thường (`ToLower()`).",
  expect="Duoi .{{ext}}: {{e}}\nBat dau {{pre}}: {{s}}\nViet thuong: {{low}}",
  hints=["`f.EndsWith(\".{{ext}}\")` trả về `bool`, in ra `True`/`False`."],
  sol='string f = "{{f}}";\nConsole.WriteLine($"Duoi .{{ext}}: {f.EndsWith(".{{ext}}")}");\nConsole.WriteLine($"Bat dau {{pre}}: {f.StartsWith("{{pre}}")}");\nConsole.WriteLine($"Viet thuong: {f.ToLower()}");',
  derive=lambda r: dict(e=str(r["f"].endswith("." + r["ext"])), s=str(r["f"].startswith(r["pre"])), low=r["f"].lower()),
  rows=[dict(what=w, f=f, ext=e, pre=p) for w, f, e, p in [
    ("báo cáo", "BaoCao_Thang12.xlsx", "xlsx", "BaoCao"), ("ảnh", "IMG_2026.JPG", "png", "IMG"), ("tạm", "~tmp_draft.docx", "docx", "~"),
    ("sao lưu", "Backup-DB.zip", "zip", "backup"), ("code", "Program.cs", "cs", "Prog"), ("video", "Bai_1_2.MP4", "mp4", "Bai"), ("tài liệu", "HopDong-ABC.pdf", "pdf", "HopDong")]])

# ============ t8b ============
T("r8b.1", "code", "t8b", "Đếm loại ký tự: {{what}}", 1,
  task="Chuỗi {{what}}: `\"{{s}}\"`. Duyệt từng ký tự, dùng `char.IsLetter`, `char.IsDigit`, `char.IsWhiteSpace` để đếm chữ, số, khoảng trắng; còn lại là ký tự khác.",
  expect="Chu: {{a}}\nSo: {{d}}\nKhoang trang: {{w}}\nKhac: {{o}}",
  hints=["Dùng `if / else if / else` trong `foreach (char c in s)`."],
  sol='string s = "{{s}}";\nint chu = 0, so = 0, trang = 0, khac = 0;\nforeach (char c in s)\n{\n    if (char.IsLetter(c)) chu++;\n    else if (char.IsDigit(c)) so++;\n    else if (char.IsWhiteSpace(c)) trang++;\n    else khac++;\n}\nConsole.WriteLine($"Chu: {chu}");\nConsole.WriteLine($"So: {so}");\nConsole.WriteLine($"Khoang trang: {trang}");\nConsole.WriteLine($"Khac: {khac}");',
  derive=lambda r: (lambda s: dict(a=sum(c.isalpha() for c in s), d=sum(c.isdigit() for c in s), w=sum(c.isspace() for c in s), o=sum(not (c.isalpha() or c.isdigit() or c.isspace()) for c in s)))(r["s"]),
  rows=[dict(what=w, s=s) for w, s in [
    ("mật khẩu", "Andrew@2026 ok!"), ("địa chỉ", "So 12, Le Loi Q1"), ("biển số", "59X1-234.56"), ("tin nhắn", "Hen 7h30 nhe :)"), ("mã đơn", "DH-0042 / 2026"),
    ("email", "lan.anh99@mail.com"), ("tiêu đề", "Top 10 meo hoc C# 2026!")]])

T("r8b.2", "code", "t8b", "Viết hoa chữ đầu mỗi từ: {{what}}", 2,
  task="Chuỗi {{what}} viết thường: `\"{{s}}\"`. Dùng `StringBuilder` và `char.ToUpper` để viết hoa chữ cái đầu mỗi từ (chữ đứng đầu chuỗi hoặc ngay sau dấu cách).",
  expect="{{res}}",
  hints=["Duyệt theo chỉ số: `if (i == 0 || s[i - 1] == ' ') sb.Append(char.ToUpper(s[i])); else sb.Append(s[i]);`", "Nhớ `using System.Text;` ở dòng đầu."],
  sol='using System.Text;\n\nstring s = "{{s}}";\nvar sb = new StringBuilder();\nfor (int i = 0; i < s.Length; i++)\n{\n    if (i == 0 || s[i - 1] == \' \')\n        sb.Append(char.ToUpper(s[i]));\n    else\n        sb.Append(s[i]);\n}\nConsole.WriteLine(sb.ToString());',
  derive=lambda r: dict(res="".join(c.upper() if i == 0 or r["s"][i - 1] == " " else c for i, c in enumerate(r["s"]))),
  rows=[dict(what=w, s=s) for w, s in [("họ tên", "nguyen thi minh khai"), ("tên sách", "nha gia kim"), ("tên đường", "duong le van sy"), ("tiêu đề", "hoc csharp moi ngay"),
                                       ("tên phim", "lat mat nha co khach"), ("tên công ty", "cong ty phuong bac"), ("tên món", "bun bo hue dac biet")]])

T("r8b.3", "code", "t8b", "Mật mã dịch chữ: {{what}}", 3,
  task="Mã hóa {{what}} `\"{{s}}\"` (chỉ chữ thường và dấu cách) bằng cách **dịch mỗi chữ cái lên {{k}} vị trí** trong bảng chữ cái (quay vòng `z` → `a`), dấu cách giữ nguyên. Dùng `StringBuilder`.",
  expect="Ma hoa: {{enc}}",
  hints=["Vị trí chữ: `c - 'a'`; chữ mới: `(char)('a' + (c - 'a' + {{k}}) % 26)`."],
  sol='using System.Text;\n\nstring s = "{{s}}";\nvar sb = new StringBuilder();\nforeach (char c in s)\n{\n    if (c == \' \')\n        sb.Append(c);\n    else\n        sb.Append((char)(\'a\' + (c - \'a\' + {{k}}) % 26));\n}\nConsole.WriteLine($"Ma hoa: {sb}");',
  derive=lambda r: dict(enc="".join(c if c == " " else chr(97 + (ord(c) - 97 + int(r["k"])) % 26) for c in r["s"])),
  rows=[dict(what=w, s=s, k=k) for w, s, k in [("lời nhắn", "hen gap luc bay gio", "3"), ("mật khẩu", "zebra xyz", "2"), ("câu bí mật", "hoc chuyen code", "5"), ("mật lệnh", "tan cong", "13"),
                                               ("tên", "andrew", "1"), ("khẩu hiệu", "khong bo cuoc", "7"), ("thư", "yeu c sharp", "10")]])

T("r8b.4", "code", "t8b", "Ghép dãy bằng StringBuilder: {{what}}", 2,
  task="Dùng `for` và `StringBuilder` ghép {{what}}: các số từ `{{a}}` đến `{{b}}` bước `{{st}}`, mỗi số theo sau là `{{sep}}`; cuối cùng **bỏ ký tự phân cách cuối** (`sb.Length -= {{L}}`) rồi in.",
  expect="{{res}}",
  hints=["`sb.Append(i).Append(\"{{sep}}\");` trong vòng lặp, sau vòng lặp `sb.Length -= {{L}};`"],
  sol='using System.Text;\n\nvar sb = new StringBuilder();\nfor (int i = {{a}}; i <= {{b}}; i += {{st}})\n{\n    sb.Append(i).Append("{{sep}}");\n}\nsb.Length -= {{L}};\nConsole.WriteLine(sb.ToString());',
  derive=lambda r: dict(res=r["sep"].join(str(i) for i in range(int(r["a"]), int(r["b"]) + 1, int(r["st"]))), L=len(r["sep"])),
  rows=[dict(what=w, a=a, b=b, st=s, sep=p) for w, a, b, s, p in [
    ("số trang cần in", "1", "15", "2", ","), ("các mốc km", "0", "42", "7", " - "), ("số ghế chẵn", "2", "20", "2", ";"), ("năm Olympic", "2000", "2032", "4", ", "),
    ("phút nhắc nhở", "5", "60", "5", "|"), ("mã phòng", "101", "110", "1", " "), ("mốc tiết kiệm (triệu)", "10", "100", "15", " -> ")]])

T("r8b.5", "code", "t8b", "Đảo chuỗi: {{what}}", 1,
  task="Đảo ngược {{what}} `\"{{s}}\"` bằng vòng `for` chạy từ cuối về đầu và `StringBuilder`, rồi kiểm tra chuỗi có đối xứng (đọc xuôi ngược như nhau) không.",
  expect="Dao nguoc: {{rev}}\nDoi xung: {{pal}}",
  hints=["`for (int i = s.Length - 1; i >= 0; i--) sb.Append(s[i]);` rồi so `sb.ToString() == s`."],
  sol='using System.Text;\n\nstring s = "{{s}}";\nvar sb = new StringBuilder();\nfor (int i = s.Length - 1; i >= 0; i--)\n{\n    sb.Append(s[i]);\n}\nstring dao = sb.ToString();\nConsole.WriteLine($"Dao nguoc: {dao}");\nConsole.WriteLine($"Doi xung: {dao == s}");',
  derive=lambda r: dict(rev=r["s"][::-1], pal=str(r["s"] == r["s"][::-1])),
  rows=[dict(what=w, s=s) for w, s in [("mã số", "12321"), ("từ", "level"), ("tên", "andrew"), ("biển số", "51G12345"), ("câu", "ana"), ("mã vé", "AB2026BA"), ("số", "1001"), ("tên sông", "racecar")]])

T("r8b.6", "code", "t8b", "Viết tắt từ họ tên: {{what}}", 2,
  task="Từ {{what}} `\"{{s}}\"`, dùng `Split(' ')` rồi lấy chữ cái đầu mỗi phần (viết hoa bằng `char.ToUpper`) ghép bằng `StringBuilder` thành chữ viết tắt.",
  expect="Viet tat: {{ab}}",
  hints=["`foreach (string tu in s.Split(' ')) sb.Append(char.ToUpper(tu[0]));`"],
  sol='using System.Text;\n\nstring s = "{{s}}";\nvar sb = new StringBuilder();\nforeach (string tu in s.Split(\' \'))\n{\n    sb.Append(char.ToUpper(tu[0]));\n}\nConsole.WriteLine($"Viet tat: {sb}");',
  derive=lambda r: dict(ab="".join(w[0].upper() for w in r["s"].split(" "))),
  rows=[dict(what=w, s=s) for w, s in [("họ tên", "nguyen van an"), ("tên công ty", "cong ty trach nhiem huu han"), ("tên trường", "dai hoc bach khoa"), ("tên tổ chức", "world health organization"),
                                       ("tên dự án", "luyen c sharp moi ngay"), ("tên môn học", "lap trinh huong doi tuong"), ("tên thành phố", "thanh pho ho chi minh")]])

T("r8b.7", "code", "t8b", "Che bớt ký tự: {{what}}", 2,
  task="Che {{what}} `\"{{s}}\"`: giữ nguyên **{{k}} ký tự cuối**, các ký tự **chữ hoặc số** phía trước thay bằng `*` (ký tự khác như dấu cách, gạch ngang giữ nguyên). Dùng `StringBuilder` và `char.IsLetterOrDigit`.",
  expect="{{masked}}",
  hints=["Ký tự ở vị trí `i` được giữ khi `i >= s.Length - {{k}}`."],
  sol='using System.Text;\n\nstring s = "{{s}}";\nvar sb = new StringBuilder();\nfor (int i = 0; i < s.Length; i++)\n{\n    if (i >= s.Length - {{k}} || !char.IsLetterOrDigit(s[i]))\n        sb.Append(s[i]);\n    else\n        sb.Append(\'*\');\n}\nConsole.WriteLine(sb.ToString());',
  derive=lambda r: dict(masked="".join(c if i >= len(r["s"]) - int(r["k"]) or not c.isalnum() else "*" for i, c in enumerate(r["s"]))),
  rows=[dict(what=w, s=s, k=k) for w, s, k in [
    ("số điện thoại", "0903 456 789", "3"), ("số thẻ", "4111-2222-3333-4444", "4"), ("email", "andrew@mail.com", "9"), ("CCCD", "079090001234", "4"),
    ("mã đơn", "DH-2026-00871", "5"), ("tài khoản", "0071000123456", "3"), ("biển số", "59X1-234.56", "5")]])

# ============ Tong hop Level 8 ============
def parse_scores(r):
    items = [x.split(":") for x in r["data"].split(";")]
    names = [n.strip() for n, _ in items]; sc = [int(v) for _, v in items]
    best = max(range(len(sc)), key=lambda i: (sc[i], -i))
    return dict(n=len(sc), tot=sum(sc), best=names[best].upper(), bs=sc[best], init="".join(n[0].upper() for n in names))

T("r8x.1", "code", "t6a+t7a+t8a+t8b", "Tổng hợp L8 · Đọc dữ liệu {{what}}", 3,
  task=("Dữ liệu {{what}} dạng chuỗi: `\"{{data}}\"` (các mục cách nhau `;`, tên và số cách nhau `:`). Dùng `Split` hai lần để tách, `int.Parse` phần số. In:\n"
        "- Số mục và tổng\n- Tên có số lớn nhất (viết HOA) và số đó\n- Chuỗi chữ cái đầu của mọi tên (dùng `StringBuilder`, viết hoa)"),
  expect="So muc: {{n}}\nTong: {{tot}}\nCao nhat: {{best}} ({{bs}})\nChu cai dau: {{init}}",
  hints=["`foreach (string muc in s.Split(';')) { string[] p = muc.Split(':'); ... }`"],
  sol=('using System.Text;\n\nstring s = "{{data}}";\nstring[] muc = s.Split(\';\');\nint tong = 0, max = -1;\nstring tenMax = "";\nvar sb = new StringBuilder();\nforeach (string m in muc)\n{\n    string[] p = m.Split(\':\');\n    string ten = p[0];\n    int so = int.Parse(p[1]);\n'
       '    tong += so;\n    if (so > max)\n    {\n        max = so;\n        tenMax = ten;\n    }\n    sb.Append(char.ToUpper(ten[0]));\n}\nConsole.WriteLine($"So muc: {muc.Length}");\nConsole.WriteLine($"Tong: {tong}");\nConsole.WriteLine($"Cao nhat: {tenMax.ToUpper()} ({max})");\nConsole.WriteLine($"Chu cai dau: {sb}");'),
  derive=parse_scores,
  rows=[dict(what=w, data=d) for w, d in [
    ("điểm thi", "an:78;binh:92;chi:85;dung:60"), ("doanh số", "lan:120;minh:95;tuan:140"), ("số bước", "hoa:8200;khoa:12000;linh:9500;nam:11000;oanh:7600"),
    ("lượt xem", "intro:1500;bai1:3200;bai2:2800"), ("tồn kho", "but:120;vo:85;thuoc:40;tay:15"), ("bàn thắng", "quang:7;tien:11;van:9;hung:4"), ("giờ học", "mai:12;phuc:9;quan:15")]])
