"""Level 1 - In chu ra man hinh: t1a (WriteLine), t1b (Write), t1c (ky tu dac biet)"""
from lib import T, frame, esc

# ============ t1a: Console.WriteLine ============
def lines_sol(keys):
    return "\n".join(f'Console.WriteLine("{{{{{k}}}}}");' for k in keys)

T("r1a.1", "code", "t1a", "In bảng: {{what}}", 1,
  task="In {{what}} đúng 5 dòng như dưới, mỗi dòng một lệnh `Console.WriteLine`.",
  expect="{{l1}}\n{{l2}}\n{{l3}}\n{{l4}}\n{{l5}}",
  hints=["Mỗi dòng trong kết quả là một lệnh `Console.WriteLine(\"...\");`, viết theo đúng thứ tự từ trên xuống."],
  sol=lines_sol(["l1", "l2", "l3", "l4", "l5"]),
  rows=[
    dict(what="giờ mở cửa thư viện", l1="THU VIEN QUAN 3", l2="Thu 2 - Thu 6: 8h - 20h", l3="Thu 7: 8h - 17h", l4="Chu nhat: nghi", l5="Lien he: 028 3930 1234"),
    dict(what="lịch tập gym", l1="LICH TAP TUAN NAY", l2="Thu 2: Nguc va tay", l3="Thu 4: Chan", l4="Thu 6: Lung va vai", l5="Chu nhat: Chay bo 5km"),
    dict(what="thông báo cúp điện", l1="THONG BAO CUP DIEN", l2="Khu vuc: Phuong 7", l3="Ngay: 15/12", l4="Tu 7h30 den 16h00", l5="Xin loi vi su bat tien"),
    dict(what="nội quy hồ bơi", l1="NOI QUY HO BOI", l2="1. Tam sach truoc khi xuong ho", l3="2. Doi mu boi", l4="3. Khong chay nhay tren bo", l5="4. Tre em phai co nguoi lon di kem"),
    dict(what="danh sách đi chợ", l1="DI CHO CUOI TUAN", l2="- 1kg thit ba chi", l3="- 2 bo rau muong", l4="- 1 khay trung", l5="- 1 chai nuoc mam"),
    dict(what="lịch chiếu phim", l1="RAP SAO MAI - HOM NAY", l2="Phong 1: 09:30", l3="Phong 1: 13:15", l4="Phong 2: 18:00", l5="Phong 2: 21:45"),
    dict(what="thời khóa biểu thứ Hai", l1="THU HAI", l2="Tiet 1: Toan", l3="Tiet 2: Van", l4="Tiet 3: Tieng Anh", l5="Tiet 4: Tin hoc"),
    dict(what="thực đơn trà sữa", l1="TRA SUA MOC", l2="Tra sua tran chau: 35k", l3="Tra dao cam sa: 40k", l4="Hong tra kem cheese: 45k", l5="Topping them: 5k"),
  ])

T("r1a.2", "code", "t1a", "Hai nhóm thông tin: {{what}}", 1,
  task="In {{what}} thành **hai nhóm**, giữa hai nhóm có **một dòng trống**. Dòng trống in bằng `Console.WriteLine();`.",
  expect="{{h1}}\n{{a1}}\n{{a2}}\n\n{{h2}}\n{{b1}}\n{{b2}}",
  hints=["Dòng trống không cần chữ: viết `Console.WriteLine();` (cặp ngoặc rỗng) ở giữa hai nhóm."],
  sol=lines_sol(["h1", "a1", "a2"]) + "\nConsole.WriteLine();\n" + lines_sol(["h2", "b1", "b2"]),
  rows=[
    dict(what="món ăn và đồ uống của quán", h1="MON AN", a1="Com tam suon", a2="Bun bo Hue", h2="DO UONG", b1="Tra da", b2="Nuoc mia"),
    dict(what="việc buổi sáng và buổi chiều", h1="BUOI SANG", a1="Hop nhom luc 9h", a2="Gui bao cao", h2="BUOI CHIEU", b1="Goi khach hang", b2="Hoc C# 30 phut"),
    dict(what="đồ cần mang khi đi biển", h1="QUAN AO", a1="Do boi", a2="Mu rong vanh", h2="VAT DUNG", b1="Kem chong nang", b2="Khan tam"),
    dict(what="thông tin người gửi và người nhận", h1="NGUOI GUI", a1="Tran Minh", a2="0901 111 222", h2="NGUOI NHAN", b1="Le Hoa", b2="0912 333 444"),
    dict(what="đội hình hai đội bóng", h1="DOI XANH", a1="Thu mon: Nam", a2="Tien dao: Phuc", h2="DOI DO", b1="Thu mon: Khoa", b2="Tien dao: Dat"),
    dict(what="giờ làm ngày thường và cuối tuần", h1="NGAY THUONG", a1="Mo cua: 7h", a2="Dong cua: 22h", h2="CUOI TUAN", b1="Mo cua: 8h", b2="Dong cua: 23h"),
    dict(what="ưu điểm và nhược điểm của căn hộ", h1="UU DIEM", a1="Gan cho", a2="Co thang may", h2="NHUOC DIEM", b1="Hoi on", b2="Phi giu xe cao"),
  ])

T("r1a.3", "fix", "t1a", "Sửa lỗi: {{what}}", 1,
  task="Chương trình in {{what}} nhưng Rider báo lỗi, không chạy được. Có **3 chỗ sai**, mỗi dòng một chỗ. Sửa để in đúng kết quả.",
  starter='Console.WriteLine("{{l1}}")\nconsole.WriteLine("{{l2}}");\nConsole.Writeline("{{l3}}");',
  expect="{{l1}}\n{{l2}}\n{{l3}}",
  hints=["Dòng 1: cuối lệnh thiếu gì?", "C# phân biệt chữ hoa, chữ thường: so `console` với `Console`, `Writeline` với `WriteLine`."],
  sol=lines_sol(["l1", "l2", "l3"]),
  rows=[
    dict(what="lời chào khách", l1="Chao mung quy khach", l2="Moi vao ben trong", l3="Chuc mot ngay vui ve"),
    dict(what="biển báo bãi xe", l1="BAI GIU XE", l2="Xe may: 5.000d", l3="O to: 30.000d"),
    dict(what="lời nhắn cho đồng nghiệp", l1="Gui chi Lan", l2="Em da gui file bao gia", l3="Chi kiem tra giup em nhe"),
    dict(what="kết quả trận đấu", l1="KET QUA", l2="Viet Nam 2 - 1 Thai Lan", l3="Ban thang phut 89"),
    dict(what="thông tin chuyến bay", l1="Chuyen bay VN123", l2="Ha Noi - Da Nang", l3="Cat canh: 14:05"),
    dict(what="mật khẩu wifi quán", l1="WIFI: Cafe Nha", l2="Mat khau: caphesua", l3="Cam on quy khach"),
    dict(what="lời chúc sinh nhật", l1="Chuc mung sinh nhat!", l2="Tuoi moi that nhieu suc khoe", l3="Code it bug hon nhe"),
  ])

T("r1a.4", "fix", "t1a", "Sắp lại thứ tự: {{what}}", 1,
  task="Chương trình in các bước {{what}} nhưng **sai thứ tự**. Chỉ được đổi chỗ các dòng lệnh (không sửa chữ) để in đúng thứ tự Buoc 1 → Buoc 4.",
  starter='Console.WriteLine("Buoc 3: {{s3}}");\nConsole.WriteLine("Buoc 1: {{s1}}");\nConsole.WriteLine("Buoc 4: {{s4}}");\nConsole.WriteLine("Buoc 2: {{s2}}");',
  expect="Buoc 1: {{s1}}\nBuoc 2: {{s2}}\nBuoc 3: {{s3}}\nBuoc 4: {{s4}}",
  hints=["Máy chạy từ trên xuống: lệnh in \"Buoc 1\" phải nằm trên cùng."],
  sol='Console.WriteLine("Buoc 1: {{s1}}");\nConsole.WriteLine("Buoc 2: {{s2}}");\nConsole.WriteLine("Buoc 3: {{s3}}");\nConsole.WriteLine("Buoc 4: {{s4}}");',
  rows=[
    dict(what="pha cà phê phin", s1="Tran phin bang nuoc soi", s2="Cho 2 muong ca phe", s3="Rot nuoc soi, cho 5 phut", s4="Them sua va da"),
    dict(what="nấu mì gói", s1="Dun soi 400ml nuoc", s2="Cho mi vao", s3="Cho goi gia vi", s4="Doi 3 phut roi an"),
    dict(what="rút tiền ATM", s1="Dua the vao may", s2="Nhap ma PIN", s3="Chon so tien", s4="Nhan tien va the"),
    dict(what="gửi email xin nghỉ", s1="Mo hop thu", s2="Bam Soan thu", s3="Nhap nguoi nhan va noi dung", s4="Bam Gui"),
    dict(what="trồng cây con", s1="Chuan bi chau va dat", s2="Dao mot lo nho", s3="Dat cay vao va lap dat", s4="Tuoi nuoc"),
    dict(what="chạy chương trình trong Rider", s1="Mo solution HocCSharp", s2="Mo file Program.cs", s3="Sua code", s4="Bam Run"),
    dict(what="giặt đồ bằng máy", s1="Bo quan ao vao long may", s2="Cho nuoc giat", s3="Chon che do giat nhanh", s4="Bam Start"),
    dict(what="đặt xe công nghệ", s1="Mo ung dung", s2="Nhap diem den", s3="Chon loai xe", s4="Bam Dat xe"),
  ])

def fr(r):
    b, m = frame(r["text"])
    return dict(border=b, mid=m)

T("r1a.5", "code", "t1a", "Đóng khung: {{text}}", 1,
  task="In dòng chữ `{{text}}` nằm trong khung như dưới (3 dòng). Đếm kỹ số dấu `-` cho bằng chiều dài dòng giữa.",
  expect="{{border}}\n{{mid}}\n{{border}}",
  hints=["Dòng trên và dòng dưới giống hệt nhau, nên chép lại lệnh in dòng trên.", "Dòng giữa bắt đầu bằng `| ` và kết thúc bằng ` |` (có khoảng trắng bên trong)."],
  sol='Console.WriteLine("{{border}}");\nConsole.WriteLine("{{mid}}");\nConsole.WriteLine("{{border}}");',
  derive=fr,
  rows=[dict(text=t) for t in ["TIEM BANH MAI", "PHONG HOP 2", "KHUYEN MAI 50%", "HOC C# MOI NGAY", "QUAY THU NGAN", "BAN 07", "XIN CHAO ANDREW", "CUA HANG SO 9"]])

T("r1a.6", "fix", "t1a", "Tắt bớt dòng bằng chú thích: {{what}}", 1,
  task="Chương trình đang in 5 dòng {{what}}. Hãy biến **2 dòng lệnh** thành chú thích (thêm `//` ở đầu, không xóa) để chỉ còn in đúng 3 dòng như kết quả cần đạt.",
  starter=lines_sol(["a", "x", "b", "y", "c"]),
  expect="{{a}}\n{{b}}\n{{c}}",
  hints=["So từng dòng kết quả cần đạt với 5 lệnh: dòng nào không có trong kết quả thì thêm `//` trước lệnh đó."],
  sol='Console.WriteLine("{{a}}");\n// Console.WriteLine("{{x}}");\nConsole.WriteLine("{{b}}");\n// Console.WriteLine("{{y}}");\nConsole.WriteLine("{{c}}");',
  rows=[
    dict(what="trong thông báo", a="THONG BAO", x="(ban nhap - chua duyet)", b="Hop luc 15h", y="TODO: hoi lai sep", c="Phong 302"),
    dict(what="danh sách khách mời", a="KHACH MOI", x="Anh Tuan (da huy)", b="Chi Mai", y="Anh Long (da huy)", c="Ban Ngoc"),
    dict(what="menu hôm nay", a="MENU HOM NAY", x="Ca kho (het)", b="Ga nuong", y="Bo luc lac (het)", c="Canh chua"),
    dict(what="log chương trình", a="Bat dau", x="DEBUG: x = 5", b="Dang xu ly", y="DEBUG: xong vong 1", c="Hoan tat"),
    dict(what="lịch học", a="LICH HOC", x="Thu 3: nghi le", b="Thu 5: C# co ban", y="Thu 6: doi lich", c="Thu 7: Lam bai tap"),
    dict(what="bảng giá", a="BANG GIA", x="Gia cu: 50k", b="Ao thun: 120k", y="Gia cu: 90k", c="Quan jean: 250k"),
    dict(what="lời bài phát biểu", a="Kinh thua quy vi", x="(ngung 2 giay)", b="Cam on moi nguoi da den", y="(nhin ve phia khan gia)", c="Xin chuc moi nguoi vui ve"),
  ])

T("r1a.7", "code", "t1a", "Danh sách thụt lề: {{what}}", 1,
  task="In {{what}} như dưới. Các dòng con **thụt vào 2 khoảng trắng** (khoảng trắng nằm bên trong nháy kép).",
  expect="{{t}}\n  {{a}}\n  {{b}}\n{{u}}\n  {{c}}\n  {{d}}",
  hints=["Dòng con viết như `Console.WriteLine(\"  ...\");` — hai khoảng trắng đứng ngay sau dấu nháy mở."],
  sol='Console.WriteLine("{{t}}");\nConsole.WriteLine("  {{a}}");\nConsole.WriteLine("  {{b}}");\nConsole.WriteLine("{{u}}");\nConsole.WriteLine("  {{c}}");\nConsole.WriteLine("  {{d}}");',
  rows=[
    dict(what="mục lục sách", t="Chuong 1: Bat dau", a="1.1 Cai dat", b="1.2 Chuong trinh dau tien", u="Chuong 2: Bien", c="2.1 Kieu du lieu", d="2.2 Dat ten bien"),
    dict(what="cây thư mục dự án", t="HocCSharp", a="Program.cs", b="HocCSharp.csproj", u="TaiLieu", c="ghi-chu.txt", d="bai-tap.txt"),
    dict(what="phòng ban công ty", t="Phong Kinh doanh", a="Anh Hung", b="Chi Thao", u="Phong Ky thuat", c="Anh Son", d="Ban Vy"),
    dict(what="lịch trình du lịch", t="Ngay 1 - Da Lat", a="Ho Xuan Huong", b="Cho dem", u="Ngay 2 - Da Lat", c="Thung lung Tinh Yeu", d="Doi che Cau Dat"),
    dict(what="thực đơn theo nhóm", t="Khai vi", a="Goi cuon", b="Cha gio", u="Mon chinh", c="Lau thai", d="Ga nuong muoi ot"),
    dict(what="danh mục sản phẩm", t="Dien thoai", a="Samsung A55", b="iPhone 15", u="Laptop", c="Dell Inspiron", d="MacBook Air"),
    dict(what="việc theo ưu tiên", t="Can lam ngay", a="Tra loi email khach", b="Nop bao cao thang", u="Lam sau", c="Don ban lam viec", d="Doc sach"),
  ])

T("r1a.8", "fix", "t1a", "Sửa lỗi dấu nháy và ngoặc: {{what}}", 1,
  task="Chương trình in {{what}} bị lỗi cú pháp ở cả 3 dòng: thiếu dấu nháy kép hoặc thiếu ngoặc. Sửa cho chạy đúng.",
  starter='Console.WriteLine("{{l1}});\nConsole.WriteLine "{{l2}}");\nConsole.WriteLine("{{l3}}";',
  expect="{{l1}}\n{{l2}}\n{{l3}}",
  hints=["Mỗi chuỗi cần đủ **cặp** nháy kép `\" \"`, mỗi lệnh cần đủ **cặp** ngoặc `( )`."],
  sol=lines_sol(["l1", "l2", "l3"]),
  rows=[
    dict(what="phiếu gửi xe", l1="PHIEU GUI XE", l2="So: 0425", l3="Gio vao: 08:12"),
    dict(what="hóa đơn điện", l1="HOA DON DIEN", l2="Thang 11", l3="So tien: 450.000d"),
    dict(what="lời nhắc uống nước", l1="Da 2 tieng roi", l2="Uong mot ly nuoc nhe", l3="Dung day di bo 5 phut"),
    dict(what="thông tin phòng khách sạn", l1="Phong 1208", l2="Tang 12", l3="Check-out truoc 12h"),
    dict(what="kết quả thi", l1="KET QUA THI", l2="Toan: 8.5", l3="Tieng Anh: 9.0"),
    dict(what="lời mời họp", l1="Moi hop giao ban", l2="Thu 2 luc 8h30", l3="Phong hop tang 3"),
    dict(what="thẻ thành viên", l1="THE THANH VIEN", l2="Hang: Vang", l3="Diem: 1250"),
  ])

# ============ t1b: Write va WriteLine ============
T("r1b.1", "code", "t1b", "Thẻ thông tin: {{what}}", 1,
  task="In {{what}} 3 dòng như dưới. Mỗi dòng dùng **một lệnh `Write`** cho phần nhãn (có dấu `: `) và **một lệnh `WriteLine`** cho phần giá trị.",
  expect="{{k1}}: {{v1}}\n{{k2}}: {{v2}}\n{{k3}}: {{v3}}",
  hints=["Dòng đầu: `Console.Write(\"{{k1}}: \");` rồi `Console.WriteLine(\"{{v1}}\");`"],
  sol='Console.Write("{{k1}}: ");\nConsole.WriteLine("{{v1}}");\nConsole.Write("{{k2}}: ");\nConsole.WriteLine("{{v2}}");\nConsole.Write("{{k3}}: ");\nConsole.WriteLine("{{v3}}");',
  rows=[
    dict(what="thẻ sản phẩm", k1="San pham", v1="Ban phim co", k2="Gia", v2="890.000d", k3="Con hang", v3="12 cai"),
    dict(what="thẻ sinh viên", k1="Ho ten", v1="Nguyen Van Binh", k2="MSSV", v2="22110345", k3="Nganh", v3="Cong nghe thong tin"),
    dict(what="vé xem phim", k1="Phim", v1="Hanh tinh cat", k2="Phong", v2="05", k3="Ghe", v3="H12"),
    dict(what="thông tin sách", k1="Ten sach", v1="Clean Code", k2="Tac gia", v2="Robert C. Martin", k3="So trang", v3="464"),
    dict(what="đơn giao hàng", k1="Ma don", v1="DH20231", k2="Nguoi nhan", v2="Pham Thu", k3="Trang thai", v3="Dang giao"),
    dict(what="thông tin xe", k1="Bien so", v1="59X1-234.56", k2="Hieu xe", v2="Honda Vision", k3="Mau", v3="Trang"),
    dict(what="hồ sơ thú cưng", k1="Ten", v1="Mochi", k2="Loai", v2="Meo Anh long ngan", k3="Tuoi", v3="2"),
    dict(what="thời tiết hôm nay", k1="Thanh pho", v1="Da Nang", k2="Nhiet do", v2="27 do C", k3="Troi", v3="Co mua rao"),
  ])

T("r1b.2", "fix", "t1b", "Sửa xuống dòng sai: {{what}}", 1,
  task="Chương trình in {{what}} nhưng sai vị trí xuống dòng và chữ bị dính. Chỉ được **đổi `Write` ↔ `WriteLine`** và **thêm khoảng trắng** trong chuỗi, không thêm lệnh mới.",
  starter='Console.WriteLine("{{a}}");\nConsole.Write("{{b}}");\nConsole.Write("{{c}}");',
  expect="{{a}} {{b}}\n{{c}}",
  hints=["`{{a}}` và `{{b}}` phải cùng dòng: lệnh in `{{a}}` không được xuống dòng.", "Giữa hai phần cùng dòng cần một khoảng trắng; sau `{{b}}` phải xuống dòng."],
  sol='Console.Write("{{a}} ");\nConsole.WriteLine("{{b}}");\nConsole.WriteLine("{{c}}");',
  rows=[
    dict(what="lời chào", a="Xin chao", b="Andrew", c="Chuc ban hoc tot"),
    dict(what="tên món và giá", a="Banh mi thit", b="20.000d", c="Het hang luc 10h"),
    dict(what="giờ hẹn", a="Hen gap luc", b="19h30", c="Tai quan Gio Bien"),
    dict(what="điểm số", a="Diem cua ban:", b="95", c="Xep hang: 3"),
    dict(what="trạng thái đơn", a="Don hang", b="DH778", c="Da giao thanh cong"),
    dict(what="tiêu đề và tác giả", a="Bai viet:", b="Hoc C# trong 30 ngay", c="Tac gia: Minh"),
    dict(what="nhiệt độ", a="Nhiet do hien tai:", b="31 do C", c="Do am 70%"),
  ])

T("r1b.3", "code", "t1b", "Ghép câu từng mảnh: {{what}}", 1,
  task="In câu về {{what}} trên **một dòng** bằng đúng **3 lệnh `Write`** rồi **1 lệnh `WriteLine`** (mỗi lệnh in một mảnh). Sau đó in thêm dòng thứ hai bằng một `WriteLine`.",
  expect="{{p1}}{{p2}}{{p3}}{{p4}}\n{{l2}}",
  hints=["Chia câu thành 4 mảnh: `{{p1}}` / `{{p2}}` / `{{p3}}` / `{{p4}}`. Để ý khoảng trắng nằm ở cuối mảnh nào."],
  sol='Console.Write("{{p1}}");\nConsole.Write("{{p2}}");\nConsole.Write("{{p3}}");\nConsole.WriteLine("{{p4}}");\nConsole.WriteLine("{{l2}}");',
  rows=[
    dict(what="việc học hôm nay", p1="Hom nay ", p2="toi hoc ", p3="C# trong ", p4="30 phut.", l2="Ngay mai hoc tiep."),
    dict(what="đơn hàng", p1="Ban da dat ", p2="2 ly ", p3="tra sua ", p4="size L.", l2="Vui long doi 10 phut."),
    dict(what="chuyến tàu", p1="Tau SE1 ", p2="khoi hanh ", p3="luc 19h ", p4="tu ga Sai Gon.", l2="Chuc quy khach thuong lo binh an."),
    dict(what="lịch họp", p1="Cuoc hop ", p2="bat dau ", p3="luc 9h ", p4="o phong 4.", l2="Mang theo laptop."),
    dict(what="cân nặng", p1="Thang nay ", p2="toi da ", p3="giam ", p4="2kg.", l2="Co len!"),
    dict(what="điểm thưởng", p1="Ban vua ", p2="nhan ", p3="duoc 50 ", p4="diem thuong.", l2="Tong diem: 320."),
    dict(what="sách mượn", p1="Sach ", p2="cua ban ", p3="het han ", p4="ngay 20/12.", l2="Hay tra dung han nhe."),
    dict(what="thời tiết", p1="Chieu nay ", p2="co the ", p3="co mua ", p4="lon.", l2="Nho mang ao mua."),
  ])

T("r1b.4", "code", "t1b", "Thanh tiến trình: {{verb}}", 1,
  task="Mô phỏng thanh tiến trình: dòng 1 gồm chữ `{{verb}}` và **4 dấu chấm in bằng 4 lệnh `Write(\".\")` riêng**, cuối dòng là ` {{done}}`. Dòng 2 in `{{after}}`.",
  expect="{{verb}}.... {{done}}\n{{after}}",
  hints=["`Console.Write(\"{{verb}}\");` rồi 4 lần `Console.Write(\".\");`, sau đó `Console.WriteLine(\" {{done}}\");`"],
  sol='Console.Write("{{verb}}");\nConsole.Write(".");\nConsole.Write(".");\nConsole.Write(".");\nConsole.Write(".");\nConsole.WriteLine(" {{done}}");\nConsole.WriteLine("{{after}}");',
  rows=[
    dict(verb="Dang tai", done="xong!", after="Da tai 100%"),
    dict(verb="Dang luu file", done="OK", after="File: bao-cao.docx"),
    dict(verb="Dang ket noi wifi", done="thanh cong", after="Toc do: 50 Mbps"),
    dict(verb="Dang in hoa don", done="xong", after="Cam on quy khach"),
    dict(verb="Dang cap nhat", done="hoan tat", after="Phien ban moi: 2.1"),
    dict(verb="Dang gui email", done="da gui", after="Nguoi nhan: sep@congty.vn"),
    dict(verb="Dang sac pin", done="day", after="Pin: 100%"),
  ])

T("r1b.5", "code", "t1b", "Bảng giá một dòng mỗi món: {{what}}", 1,
  task="In {{what}}: mỗi dòng gồm tên món (in bằng `Write`), dấu ` - ` (in bằng `Write`) và giá (in bằng `WriteLine`). Tổng cộng 3 dòng, 9 lệnh.",
  expect="{{a}} - {{pa}}\n{{b}} - {{pb}}\n{{c}} - {{pc}}",
  hints=["Mỗi dòng: `Write(\"tên\")`, `Write(\" - \")`, `WriteLine(\"giá\")`."],
  sol='Console.Write("{{a}}");\nConsole.Write(" - ");\nConsole.WriteLine("{{pa}}");\nConsole.Write("{{b}}");\nConsole.Write(" - ");\nConsole.WriteLine("{{pb}}");\nConsole.Write("{{c}}");\nConsole.Write(" - ");\nConsole.WriteLine("{{pc}}");',
  rows=[
    dict(what="giá trái cây", a="Xoai cat", pa="45k/kg", b="Sau rieng", pb="120k/kg", c="Thanh long", pc="25k/kg"),
    dict(what="giá vé xe buýt", a="Ve luot", pa="7.000d", b="Ve thang", pb="200.000d", c="Ve sinh vien", pc="100.000d"),
    dict(what="giá phòng khách sạn", a="Phong don", pa="500k", b="Phong doi", pb="750k", c="Phong gia dinh", pc="1.200k"),
    dict(what="giá khóa học", a="C# co ban", pa="1.5 trieu", b="C# nang cao", pb="2.5 trieu", c="Unity 2D", pc="3 trieu"),
    dict(what="giá dịch vụ giặt ủi", a="Giat say", pa="15k/kg", b="Ui", pb="5k/cai", c="Giat chan", pc="60k/cai"),
    dict(what="giá xăng hôm nay", a="RON 95", pa="23.450d", b="E5 RON 92", pb="22.300d", c="Dau DO", pc="20.100d"),
    dict(what="giá cắt tóc", a="Cat nam", pa="60k", b="Goi dau", pb="40k", c="Nhuom", pc="250k"),
  ])

T("r1b.6", "fix", "t1b", "Chữ bị dính: {{what}}", 1,
  task="Chương trình in {{what}} nhưng các từ bị dính vào nhau. Chỉ được **thêm khoảng trắng** bên trong chuỗi (không đổi lệnh) để in đúng.",
  starter='Console.Write("{{a}}");\nConsole.Write("{{b}}");\nConsole.WriteLine("{{c}}");\nConsole.Write("{{d}}");\nConsole.WriteLine("{{e}}");',
  expect="{{a}} {{b}} {{c}}\n{{d}} {{e}}",
  hints=["Mỗi lệnh `Write` mà ngay sau nó còn chữ trên cùng dòng thì cần một khoảng trắng ở cuối chuỗi."],
  sol='Console.Write("{{a}} ");\nConsole.Write("{{b}} ");\nConsole.WriteLine("{{c}}");\nConsole.Write("{{d}} ");\nConsole.WriteLine("{{e}}");',
  rows=[
    dict(what="lời giới thiệu", a="Toi", b="ten la", c="Andrew", d="Rat vui", e="duoc gap ban"),
    dict(what="tin nhắn giao hàng", a="Shipper", b="dang den", c="nha ban", d="Vui long", e="nghe may"),
    dict(what="khẩu hiệu", a="Hoc", b="moi ngay", c="mot chut", d="Tien bo", e="moi ngay"),
    dict(what="thông báo bàn", a="Ban so", b="12", c="da duoc dat", d="Gio den:", e="19h"),
    dict(what="lời cảm ơn", a="Cam on", b="ban rat", c="nhieu", d="Hen gap", e="lan sau"),
    dict(what="ghi chú", a="Nho", b="mua sua", c="cho be", d="Truoc", e="6h chieu"),
    dict(what="thông tin phòng", a="Phong", b="hop", c="tang 5", d="Suc chua:", e="20 nguoi"),
  ])

T("r1b.7", "code", "t1b", "Hai câu hỏi một dòng: {{what}}", 1,
  task="In phiếu {{what}}: mỗi dòng là câu hỏi in bằng `Write` và câu trả lời in bằng `WriteLine`; dòng cuối là `WriteLine` riêng. Kết quả đúng như dưới.",
  expect="{{q1}} {{a1}}\n{{q2}} {{a2}}\n{{end}}",
  hints=["Câu hỏi kết thúc bằng khoảng trắng: `Console.Write(\"{{q1}} \");`"],
  sol='Console.Write("{{q1}} ");\nConsole.WriteLine("{{a1}}");\nConsole.Write("{{q2}} ");\nConsole.WriteLine("{{a2}}");\nConsole.WriteLine("{{end}}");',
  rows=[
    dict(what="khảo sát", q1="Ban bao nhieu tuoi?", a1="28", q2="Ban thich mon gi?", a2="Pho", end="Cam on ban da tra loi!"),
    dict(what="đăng ký khóa học", q1="Khoa hoc?", a1="C# co ban", q2="Lich hoc?", a2="Toi thu 3, 5", end="Da dang ky."),
    dict(what="đặt bàn", q1="So nguoi?", a1="4", q2="Gio den?", a2="18h30", end="Hen gap quy khach."),
    dict(what="phỏng vấn", q1="Vi tri ung tuyen?", a1="Lap trinh vien", q2="Kinh nghiem?", a2="1 nam", end="Chung toi se lien he lai."),
    dict(what="đổi trả hàng", q1="Ma don?", a1="DH5521", q2="Ly do?", a2="Sai kich co", end="Yeu cau da duoc ghi nhan."),
    dict(what="khám bệnh", q1="Trieu chung?", a1="Ho, sot nhe", q2="Tu khi nao?", a2="2 ngay", end="Moi ban vao phong 3."),
    dict(what="thuê xe", q1="Loai xe?", a1="Xe so", q2="So ngay?", a2="3", end="Vui long mang CCCD."),
  ])

# ============ t1c: ky tu dac biet ============
T("r1c.1", "code", "t1c", "Trích lời và đường dẫn: {{who}}", 2,
  task="In 2 dòng sau, chính xác từng ký tự (có dấu nháy kép và dấu `\\`):\n```text\n{{who}} noi: \"{{quote}}\"\nFile: {{path}}\n```",
  expect='{{who}} noi: "{{quote}}"\nFile: {{path}}',
  hints=["Dấu nháy kép bên trong chuỗi viết là `\\\"`.", "Mỗi dấu `\\` trong đường dẫn viết thành `\\\\`, hoặc đặt `@` trước chuỗi."],
  sol='Console.WriteLine("{{who}} noi: \\"{{quote}}\\"");\nConsole.WriteLine("File: {{pathEsc}}");',
  derive=lambda r: dict(pathEsc=esc(r["path"])),
  rows=[
    dict(who="Sep", quote="Gui bao cao truoc 5h", path="D:\\BaoCao\\thang11.xlsx"),
    dict(who="Co giao", quote="Lam bai tap ve nha", path="C:\\Hoc\\bai-tap.docx"),
    dict(who="Me", quote="Nho an sang", path="E:\\Anh\\gia-dinh.jpg"),
    dict(who="Khach hang", quote="Giao hang nhanh qua", path="D:\\DonHang\\danh-gia.txt"),
    dict(who="Andrew", quote="Code moi ngay", path="C:\\Projects\\HocCSharp\\Program.cs"),
    dict(who="Bac si", quote="Ngu du 8 tieng", path="D:\\SucKhoe\\lich-kham.pdf"),
    dict(who="HLV", quote="Chay them 1 vong", path="E:\\TheThao\\lich-tap.xlsx"),
    dict(who="Thu thu", quote="Giu yen lang", path="C:\\ThuVien\\noi-quy.txt"),
  ])

T("r1c.2", "code", "t1c", "Một lệnh, nhiều dòng: {{what}}", 2,
  task="Dùng **đúng một lệnh** `Console.WriteLine` để in {{what}} 4 dòng như dưới (dùng `\\n` để xuống dòng).",
  expect="{{a}}\n{{b}}\n{{c}}\n{{d}}",
  hints=["Ghép 4 dòng vào một chuỗi, giữa các dòng đặt `\\n`: `\"{{a}}\\n{{b}}...\"`"],
  sol='Console.WriteLine("{{a}}\\n{{b}}\\n{{c}}\\n{{d}}");',
  rows=[
    dict(what="danh sách việc", a="VIEC HOM NAY", b="1. Hoc C#", c="2. Tap the duc", d="3. Doc sach"),
    dict(what="địa chỉ giao hàng", a="Nguoi nhan: Lan", b="So 12, duong Le Loi", c="Quan 1, TP HCM", d="SDT: 0903 456 789"),
    dict(what="bài thơ tự làm", a="Code chay roi", b="Bug lai den", c="Sua mot dong", d="Them muoi dong"),
    dict(what="biên lai", a="BIEN LAI", b="Phi gui xe: 5.000d", c="Ngay: 10/12", d="Cam on!"),
    dict(what="chỉ đường", a="Di thang 200m", b="Re trai o nga tu", c="Qua cau", d="Nha thu 3 ben phai"),
    dict(what="thông báo lớp", a="LOP C# TOI THU 5", b="Doi sang phong 204", c="Bat dau luc 19h", d="Mang theo laptop"),
    dict(what="bảng điểm", a="BANG DIEM", b="Nam: 9", c="Hoa: 8", d="Binh: 10"),
  ])

T("r1c.3", "fix", "t1c", "Sửa lỗi đường dẫn: {{what}}", 2,
  task="Rider báo lỗi (hoặc in sai) ở các đường dẫn {{what}}. Sửa để in đúng y nguyên đường dẫn.",
  starter='Console.WriteLine("{{p1}}");\nConsole.WriteLine("{{p2}}");',
  expect="{{p1}}\n{{p2}}",
  hints=["Trong chuỗi, `\\` báo hiệu ký tự đặc biệt (`\\n`, `\\t`...). Muốn in đúng một dấu `\\` thì viết `\\\\`.", "Cách khác: đặt `@` trước chuỗi, ví dụ `@\"C:\\Temp\"`."],
  sol='Console.WriteLine("{{e1}}");\nConsole.WriteLine("{{e2}}");',
  derive=lambda r: dict(e1=esc(r["p1"]), e2=esc(r["p2"])),
  rows=[
    dict(what="thư mục ảnh", p1="D:\\Photos\\Dalat", p2="D:\\Photos\\Hue"),
    dict(what="file kế toán", p1="C:\\KeToan\\Quy4", p2="C:\\KeToan\\Thue"),
    dict(what="dự án Unity", p1="E:\\Games\\ZombieTown", p2="E:\\Games\\Assets"),
    dict(what="tài liệu học", p1="D:\\Hoc\\CSharp", p2="D:\\Hoc\\SQL"),
    dict(what="nhạc", p1="C:\\Music\\Pop", p2="C:\\Music\\Rock"),
    dict(what="sao lưu", p1="F:\\Backup\\Data", p2="F:\\Backup\\Mail"),
    dict(what="hóa đơn", p1="D:\\HoaDon\\Dien", p2="D:\\HoaDon\\Nuoc"),
  ])

T("r1c.4", "code", "t1c", "Vẽ hình có dấu \\ : {{what}}", 2,
  task="In hình {{what}} 3 dòng như dưới, giữ đúng khoảng trắng. Hình có dấu `\\` nên phải viết đúng trong chuỗi.\n```text\n{{a}}\n{{b}}\n{{c}}\n```",
  expect="{{a}}\n{{b}}\n{{c}}",
  hints=["Mỗi dấu `\\` trong hình viết thành `\\\\` trong code. Dấu `/` thì viết bình thường."],
  sol='Console.WriteLine("{{ea}}");\nConsole.WriteLine("{{eb}}");\nConsole.WriteLine("{{ec}}");',
  derive=lambda r: dict(ea=esc(r["a"]), eb=esc(r["b"]), ec=esc(r["c"])),
  rows=[
    dict(what="mái nhà", a="  /\\", b=" /  \\", c="/____\\"),
    dict(what="mặt mèo", a=" /\\_/\\", b="( o.o )", c=" > ^ <"),
    dict(what="ngọn núi", a="   /\\", b="  /  \\/\\", c=" /      \\"),
    dict(what="cái ô", a="  ____", b=" /    \\", c="   |"),
    dict(what="mũi tên xuống", a="\\    /", b=" \\  /", c="  \\/"),
    dict(what="vương miện", a="\\/\\/\\/", b="|    |", c="|____|"),
    dict(what="con cá", a="  /\\", b="><  >", c="  \\/"),
  ])

T("r1c.5", "code", "t1c", "Tab cho thẳng cột: {{what}}", 2,
  task="In {{what}} 3 dòng, giữa hai cột là **một ký tự tab** (`\\t`). Mỗi dòng dùng một lệnh `WriteLine`.",
  expect="{{h1}}\t{{h2}}\n{{a1}}\t{{a2}}\n{{b1}}\t{{b2}}",
  hints=["Viết `\\t` ở giữa hai cột trong cùng một chuỗi: `\"{{h1}}\\t{{h2}}\"`."],
  sol='Console.WriteLine("{{h1}}\\t{{h2}}");\nConsole.WriteLine("{{a1}}\\t{{a2}}");\nConsole.WriteLine("{{b1}}\\t{{b2}}");',
  flags="nopaste",
  rows=[
    dict(what="bảng tên và tuổi", h1="Ten", h2="Tuoi", a1="An", a2="25", b1="Binh", b2="31"),
    dict(what="bảng món và giá", h1="Mon", h2="Gia", a1="Pho", a2="50k", b1="Bun", b2="40k"),
    dict(what="bảng điểm", h1="Mon", h2="Diem", a1="Toan", a2="9", b1="Ly", b2="7"),
    dict(what="lịch làm việc", h1="Ngay", h2="Ca", a1="T2", a2="Sang", b1="T3", b2="Chieu"),
    dict(what="bảng tồn kho", h1="Hang", h2="SL", a1="But", a2="120", b1="Vo", b2="85"),
    dict(what="danh bạ", h1="Ten", h2="SDT", a1="Me", a2="0901", b1="Bo", b2="0902"),
    dict(what="bảng nhiệt độ", h1="TP", h2="Do C", a1="HN", a2="18", b1="HCM", b2="32"),
  ])

T("r1c.6", "code", "t1c", "Lời thoại có nháy kép: {{what}}", 2,
  task="In đoạn hội thoại {{what}} 3 dòng như dưới, lời nói nằm trong dấu nháy kép.",
  expect='{{n1}}: "{{s1}}"\n{{n2}}: "{{s2}}"\n{{n1}}: "{{s3}}"',
  hints=["Mỗi dấu `\"` bên trong chuỗi phải viết là `\\\"`."],
  sol='Console.WriteLine("{{n1}}: \\"{{s1}}\\"");\nConsole.WriteLine("{{n2}}: \\"{{s2}}\\"");\nConsole.WriteLine("{{n1}}: \\"{{s3}}\\"");',
  rows=[
    dict(what="ở quán cà phê", n1="Khach", s1="Cho minh mot ly bac xiu", n2="Nhan vien", s2="Da, size nao a?", s3="Size vua nhe"),
    dict(what="gọi điện hỏi giờ", n1="Lan", s1="May gio hop?", n2="Minh", s2="9h sang mai", s3="Ok, cam on"),
    dict(what="hỏi đường", n1="Du khach", s1="Cho Ben Thanh o dau?", n2="Ban", s2="Di thang 500m", s3="Cam on ban"),
    dict(what="phỏng vấn", n1="HR", s1="Ban biet C# chua?", n2="Ung vien", s2="Em dang hoc moi ngay", s3="Tot lam"),
    dict(what="trong lớp", n1="Thay", s1="Ai lam xong bai?", n2="Hoa", s2="Em xong roi a", s3="Gioi lam"),
    dict(what="mua hàng online", n1="Khach", s1="Con size M khong?", n2="Shop", s2="Con 2 cai a", s3="Chot don nhe"),
    dict(what="ở phòng khám", n1="Bac si", s1="Ban bi lau chua?", n2="Benh nhan", s2="Ba ngay roi", s3="Uong thuoc dung gio nhe"),
  ])

T("r1c.7", "code", "t1c", "Dùng @ cho đường dẫn: {{what}}", 2,
  task="In 2 đường dẫn {{what}} như dưới. Yêu cầu: dòng 1 dùng cách viết `\\\\`, dòng 2 dùng chuỗi có `@` phía trước.",
  expect="{{p1}}\n{{p2}}",
  hints=["Chuỗi `@\"...\"` in nguyên dấu `\\`, không cần nhân đôi."],
  sol='Console.WriteLine("{{e1}}");\nConsole.WriteLine(@"{{p2}}");',
  derive=lambda r: dict(e1=esc(r["p1"])),
  rows=[
    dict(what="hai ổ đĩa", p1="C:\\Windows\\System32", p2="D:\\DuLieu\\CaNhan"),
    dict(what="thư mục công việc", p1="D:\\CongViec\\2026", p2="D:\\CongViec\\HopDong"),
    dict(what="game", p1="E:\\Steam\\Games", p2="E:\\Steam\\Mods"),
    dict(what="ảnh và video", p1="F:\\Media\\Anh", p2="F:\\Media\\Video"),
    dict(what="code", p1="C:\\Code\\WebApp", p2="C:\\Code\\ConsoleApp"),
    dict(what="tài liệu", p1="D:\\Docs\\HopDong", p2="D:\\Docs\\HoaDon"),
    dict(what="tải về", p1="C:\\Users\\An\\Downloads", p2="C:\\Users\\An\\Desktop"),
  ])

# ============ Tong hop Level 1 ============
def card(r):
    b, m = frame(r["title"], ch="=", corner="+")
    return dict(border=b, mid=m)

T("r1x.1", "code", "t1a+t1b+t1c", "Tổng hợp L1 · Thiệp: {{title}}", 2,
  task=("Làm tấm thiệp gồm 7 dòng như dưới, yêu cầu:\n"
        "- Khung trên và dưới in bằng `WriteLine`.\n"
        "- Dòng `Gui: ...` in nhãn bằng `Write`, tên bằng `WriteLine`.\n"
        "- Lời chúc nằm trong dấu nháy kép.\n"
        "- Có một dòng trống trước dòng ký tên."),
  expect='{{border}}\n{{mid}}\n{{border}}\nGui: {{to}}\n"{{wish}}"\n\nTu: {{frm}}',
  hints=["Dòng trống: `Console.WriteLine();`", "Dấu nháy kép trong chuỗi: `\\\"`."],
  sol='Console.WriteLine("{{border}}");\nConsole.WriteLine("{{mid}}");\nConsole.WriteLine("{{border}}");\nConsole.Write("Gui: ");\nConsole.WriteLine("{{to}}");\nConsole.WriteLine("\\"{{wish}}\\"");\nConsole.WriteLine();\nConsole.WriteLine("Tu: {{frm}}");',
  derive=card,
  rows=[
    dict(title="CHUC MUNG SINH NHAT", to="Chi Hai", wish="Tuoi moi ruc ro", frm="Em Andrew"),
    dict(title="MUNG NAM MOI", to="Gia dinh bac Tu", wish="An khang thinh vuong", frm="Chau Minh"),
    dict(title="CAM ON THAY CO", to="Co Thu", wish="Cam on co da day em", frm="Hoc tro Lan"),
    dict(title="CHUC MUNG TOT NGHIEP", to="Ban Khoa", wish="Chuc ban som co viec tot", frm="Nhom C#"),
    dict(title="MUNG KHAI TRUONG", to="Tiem banh Mai", wish="Buon may ban dat", frm="Hang xom"),
    dict(title="CHUC MUNG DAM CUOI", to="Anh Tuan va chi Vy", wish="Tram nam hanh phuc", frm="Dong nghiep"),
    dict(title="CHUC MUNG THANG CHUC", to="Anh Duc", wish="Cang ngay cang thanh cong", frm="Team Marketing"),
  ])

T("r1x.2", "code", "t1a+t1b+t1c", "Tổng hợp L1 · Hóa đơn: {{shop}}", 2,
  task=("In hóa đơn 7 dòng như dưới:\n"
        "- Dòng tên cửa hàng và dòng kẻ dùng `WriteLine`.\n"
        "- Mỗi dòng món: tên món in bằng `Write`, giữa tên và giá là một **tab** (`\\t`), giá in bằng `WriteLine`.\n"
        "- Dòng cuối có đường dẫn lưu hóa đơn (có dấu `\\`)."),
  expect="{{shop}}\n--------------------\n{{a}}\t{{pa}}\n{{b}}\t{{pb}}\n--------------------\nTong\t{{total}}\nLuu tai: {{path}}",
  hints=["`Console.Write(\"{{a}}\\t\");` rồi `Console.WriteLine(\"{{pa}}\");`", "Đường dẫn: mỗi `\\` viết thành `\\\\`."],
  sol='Console.WriteLine("{{shop}}");\nConsole.WriteLine("--------------------");\nConsole.Write("{{a}}\\t");\nConsole.WriteLine("{{pa}}");\nConsole.Write("{{b}}\\t");\nConsole.WriteLine("{{pb}}");\nConsole.WriteLine("--------------------");\nConsole.Write("Tong\\t");\nConsole.WriteLine("{{total}}");\nConsole.WriteLine("Luu tai: {{pathEsc}}");',
  derive=lambda r: dict(pathEsc=esc(r["path"])),
  flags="nopaste",
  rows=[
    dict(shop="CAFE GIO", a="Bac xiu", pa="29k", b="Tra dao", pb="35k", total="64k", path="D:\\HoaDon\\cafe.txt"),
    dict(shop="TIEM SACH AN", a="Sach C#", pa="150k", b="But bi", pb="10k", total="160k", path="D:\\HoaDon\\sach.txt"),
    dict(shop="PHO HONG", a="Pho bo", pa="55k", b="Quay", pb="10k", total="65k", path="C:\\Bills\\pho.txt"),
    dict(shop="TIEM HOA LY", a="Hoa hong", pa="200k", b="Thiep", pb="20k", total="220k", path="E:\\Shop\\hoa.txt"),
    dict(shop="TAP HOA SAU", a="Gao", pa="80k", b="Trung", pb="35k", total="115k", path="D:\\ChiTieu\\taphoa.txt"),
    dict(shop="GIAT UI SACH", a="Giat", pa="45k", b="Ui", pb="15k", total="60k", path="C:\\HoaDon\\giat.txt"),
    dict(shop="NHA THUOC AN", a="Vitamin C", pa="60k", b="Khau trang", pb="25k", total="85k", path="D:\\SucKhoe\\thuoc.txt"),
  ])
