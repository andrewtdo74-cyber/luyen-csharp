"""Level 2 - Bien va kieu du lieu: t2a (bien), t2b (ghep bien vao cau, var, const)"""
from lib import T, frame, esc

# ============ t2a: bien ============
T("r2a.1", "code", "t2a", "Bốn biến cho {{what}}", 1,
  task=("Tạo 4 biến lưu thông tin {{what}}:\n"
        "- `{{n1}}` kiểu `string` = `\"{{v1}}\"`\n- `{{n2}}` kiểu `int` = `{{v2}}`\n"
        "- `{{n3}}` kiểu `double` = `{{v3}}`\n- `{{n4}}` kiểu `bool` = `{{v4}}`\n\n"
        "In mỗi biến một dòng: nhãn in bằng `Write`, giá trị in bằng `WriteLine(tenBien)` (không nháy kép)."),
  expect="{{k1}}: {{v1}}\n{{k2}}: {{v2}}\n{{k3}}: {{v3}}\n{{k4}}: {{V4}}",
  hints=["Khai báo: `string {{n1}} = \"{{v1}}\";` — chuỗi có nháy kép, số và bool thì không.", "`bool` in ra là `True`/`False` (chữ đầu viết hoa)."],
  sol=('string {{n1}} = "{{v1}}";\nint {{n2}} = {{v2}};\ndouble {{n3}} = {{v3}};\nbool {{n4}} = {{v4}};\n'
       'Console.Write("{{k1}}: ");\nConsole.WriteLine({{n1}});\nConsole.Write("{{k2}}: ");\nConsole.WriteLine({{n2}});\n'
       'Console.Write("{{k3}}: ");\nConsole.WriteLine({{n3}});\nConsole.Write("{{k4}}: ");\nConsole.WriteLine({{n4}});'),
  derive=lambda r: dict(V4=r["v4"].capitalize()),
  rows=[
    dict(what="một quyển sách", n1="tenSach", v1="Dac Nhan Tam", k1="Ten sach", n2="soTrang", v2="320", k2="So trang", n3="danhGia", v3="4.5", k3="Danh gia", n4="conHang", v4="true", k4="Con hang"),
    dict(what="một học viên", n1="hoTen", v1="Tran Thi Mai", k1="Ho ten", n2="tuoi", v2="24", k2="Tuoi", n3="diemTB", v3="8.25", k3="Diem TB", n4="daDongHocPhi", v4="false", k4="Da dong hoc phi"),
    dict(what="một căn hộ", n1="duAn", v1="Sky Garden", k1="Du an", n2="tang", v2="15", k2="Tang", n3="dienTich", v3="68.5", k3="Dien tich", n4="coBanCong", v4="true", k4="Co ban cong"),
    dict(what="một chuyến bay", n1="soHieu", v1="VJ135", k1="So hieu", n2="soGhe", v2="180", k2="So ghe", n3="thoiGianBay", v3="1.75", k3="Gio bay", n4="biTre", v4="false", k4="Bi tre"),
    dict(what="một món ăn", n1="tenMon", v1="Bun cha", k1="Mon", n2="calo", v2="550", k2="Calo", n3="danhGia", v3="4.8", k3="Danh gia", n4="cay", v4="false", k4="Cay"),
    dict(what="một chiếc xe", n1="hangXe", v1="Toyota Vios", k1="Hang xe", n2="namSanXuat", v2="2021", k2="Nam SX", n3="tieuThu", v3="5.7", k3="Lit/100km", n4="xeSoTuDong", v4="true", k4="So tu dong"),
    dict(what="một bộ phim", n1="tenPhim", v1="Mat Biec", k1="Phim", n2="thoiLuong", v2="117", k2="Phut", n3="diemIMDb", v3="7.1", k3="IMDb", n4="coPhuDe", v4="true", k4="Co phu de"),
    dict(what="một nhân viên", n1="tenNV", v1="Le Van Hung", k1="Nhan vien", n2="soNgayPhep", v2="12", k2="Ngay phep", n3="heSoLuong", v3="2.34", k3="He so luong", n4="lamTuXa", v4="false", k4="Lam tu xa"),
  ])

T("r2a.2", "code", "t2a", "Đổi giá trị biến: {{what}}", 1,
  task=("Tạo biến `{{name}}` kiểu `int` với giá trị `{{a}}`, in ra. Sau đó **gán lại** `{{name}}` thành `{{b}}` ({{why}}) rồi in lần nữa.\n"
        "Nhãn in bằng `Write`, giá trị in bằng `WriteLine({{name}})`."),
  expect="{{k}} luc dau: {{a}}\n{{k}} luc sau: {{b}}",
  hints=["Gán lại không cần ghi kiểu nữa: `{{name}} = {{b}};`"],
  sol='int {{name}} = {{a}};\nConsole.Write("{{k}} luc dau: ");\nConsole.WriteLine({{name}});\n{{name}} = {{b}};\nConsole.Write("{{k}} luc sau: ");\nConsole.WriteLine({{name}});',
  rows=[
    dict(what="tồn kho", name="tonKho", a="40", b="28", why="đã bán 12 cái", k="Ton kho"),
    dict(what="điểm thi", name="diem", a="6", b="8", why="phúc khảo được cộng", k="Diem"),
    dict(what="số khách", name="soKhach", a="15", b="22", why="có thêm khách đến", k="So khach"),
    dict(what="nhiệt độ phòng", name="nhietDo", a="30", b="25", why="đã bật máy lạnh", k="Nhiet do"),
    dict(what="số trang đã đọc", name="trangDaDoc", a="45", b="120", why="đọc thêm cuối tuần", k="Trang da doc"),
    dict(what="cân nặng", name="canNang", a="72", b="69", why="sau 1 tháng tập", k="Can nang"),
    dict(what="số bước chân", name="soBuoc", a="3500", b="10200", why="sau khi đi bộ buổi tối", k="So buoc"),
  ])

T("r2a.3", "code", "t2a", "Hoán đổi: {{what}}", 2,
  task=("Hai biến `string` đang để nhầm: `{{n1}} = \"{{v2}}\"` và `{{n2}} = \"{{v1}}\"`. "
        "Dùng thêm một biến tạm để **hoán đổi** giá trị hai biến, rồi in ra (nhãn bằng `Write`, giá trị bằng `WriteLine`)."),
  expect="{{k1}}: {{v1}}\n{{k2}}: {{v2}}",
  hints=["Ba bước: `string tam = {{n1}};` → `{{n1}} = {{n2}};` → `{{n2}} = tam;`"],
  sol='string {{n1}} = "{{v2}}";\nstring {{n2}} = "{{v1}}";\nstring tam = {{n1}};\n{{n1}} = {{n2}};\n{{n2}} = tam;\nConsole.Write("{{k1}}: ");\nConsole.WriteLine({{n1}});\nConsole.Write("{{k2}}: ");\nConsole.WriteLine({{n2}});',
  rows=[
    dict(what="hai ly nước", n1="lyTrai", n2="lyPhai", v1="Ca phe", v2="Tra sua", k1="Ly trai", k2="Ly phai"),
    dict(what="ca trực", n1="caSang", n2="caToi", v1="Anh Nam", v2="Chi Ha", k1="Ca sang", k2="Ca toi"),
    dict(what="thủ môn và tiền đạo", n1="thuMon", n2="tienDao", v1="Dung", v2="Quang", k1="Thu mon", k2="Tien dao"),
    dict(what="hai phòng họp", n1="phongA", n2="phongB", v1="Team Sales", v2="Team IT", k1="Phong A", k2="Phong B"),
    dict(what="món chính và tráng miệng", n1="monChinh", n2="trangMieng", v1="Ga nuong", v2="Che khuc bach", k1="Mon chinh", k2="Trang mieng"),
    dict(what="người lái và người dẫn đường", n1="taiXe", n2="danDuong", v1="Bo", v2="Me", k1="Tai xe", k2="Dan duong"),
    dict(what="file chính và file dự phòng", n1="fileChinh", n2="fileDuPhong", v1="bao-cao-v2.docx", v2="bao-cao-v1.docx", k1="File chinh", k2="File du phong"),
  ])

T("r2a.4", "fix", "t2a", "Sửa sai kiểu dữ liệu: {{what}}", 1,
  task="Chương trình lưu thông tin {{what}} nhưng Rider báo lỗi ở cả 3 dòng khai báo. Sửa **kiểu dữ liệu hoặc cách viết giá trị** cho đúng (không đổi tên biến, không đổi giá trị) để in đúng kết quả.",
  starter='int {{n1}} = {{v1}};\nstring {{n2}} = {{v2}};\nbool {{n3}} = "true";\nConsole.WriteLine({{n1}});\nConsole.WriteLine({{n2}});\nConsole.WriteLine({{n3}});',
  expect="{{v1}}\n{{v2}}\nTrue",
  hints=["`int` chỉ chứa số nguyên. Số có phần lẻ thì dùng kiểu nào?", "Chữ phải nằm trong nháy kép; `bool` thì không có nháy kép."],
  sol='double {{n1}} = {{v1}};\nstring {{n2}} = "{{v2}}";\nbool {{n3}} = true;\nConsole.WriteLine({{n1}});\nConsole.WriteLine({{n2}});\nConsole.WriteLine({{n3}});',
  rows=[
    dict(what="một sản phẩm", n1="canNang", v1="1.25", n2="mauSac", v2="Den", n3="conHang"),
    dict(what="một học viên", n1="diemTB", v1="7.5", n2="lop", v2="CSharp01", n3="daDangKy"),
    dict(what="thời tiết", n1="luongMua", v1="12.8", n2="thanhPho", v2="Hue", n3="coBao"),
    dict(what="một căn phòng", n1="dienTich", v1="18.5", n2="huong", v2="Dong", n3="coCuaSo"),
    dict(what="một chuyến đi", n1="quangDuong", v1="42.3", n2="diemDen", v2="VungTau", n3="daDatXe"),
    dict(what="một bài hát", n1="thoiLuong", v1="3.45", n2="caSi", v2="Den", n3="yeuThich"),
    dict(what="một cây xanh", n1="chieuCao", v1="1.8", n2="loai", v2="Bang", n3="canTuoi"),
  ])

T("r2a.5", "code", "t2a", "Chép giá trị: {{what}}", 2,
  task=("Làm đúng theo các bước:\n1. Tạo `int {{a}} = {{x}};`\n2. Tạo `int {{b}} = {{a}};` (chép giá trị)\n3. Gán lại `{{a}} = {{y}};`\n"
        "4. In cả hai biến như kết quả dưới.\n\nĐoán trước `{{b}}` là bao nhiêu rồi mới chạy."),
  expect="{{ka}}: {{y}}\n{{kb}}: {{x}}",
  hints=["`{{b}} = {{a}}` chỉ chép giá trị **lúc đó**. Đổi `{{a}}` sau này không làm `{{b}}` đổi theo."],
  sol='int {{a}} = {{x}};\nint {{b}} = {{a}};\n{{a}} = {{y}};\nConsole.Write("{{ka}}: ");\nConsole.WriteLine({{a}});\nConsole.Write("{{kb}}: ");\nConsole.WriteLine({{b}});',
  rows=[
    dict(what="giá cũ và giá mới", a="giaHienTai", b="giaCu", x="250000", y="199000", ka="Gia hien tai", kb="Gia cu"),
    dict(what="kỷ lục", a="diemLanNay", b="kyLuc", x="980", y="720", ka="Diem lan nay", kb="Ky luc"),
    dict(what="số dư", a="soDu", b="soDuDauThang", x="5000000", y="3200000", ka="So du", kb="So du dau thang"),
    dict(what="nhiệt độ sáng và trưa", a="nhietDo", b="nhietDoSang", x="24", y="33", ka="Nhiet do bay gio", kb="Nhiet do sang"),
    dict(what="phiên bản", a="banMoiNhat", b="banDangDung", x="12", y="13", ka="Ban moi nhat", kb="Ban dang dung"),
    dict(what="hàng chờ", a="soNguoiCho", b="luotGhiNhan", x="8", y="3", ka="So nguoi dang cho", kb="Luc ghi nhan"),
    dict(what="km đồng hồ", a="soKm", b="kmBaoDuong", x="15000", y="16850", ka="So km hien tai", kb="Km lan bao duong"),
  ])

T("r2a.6", "code", "t2a", "char và decimal: {{what}}", 2,
  task=("Tạo 3 biến cho {{what}}:\n- `char {{c}}` = `'{{cv}}'` (nháy **đơn**)\n- `decimal {{d}}` = `{{dv}}m` (có chữ `m` ở cuối)\n- `string {{s}}` = `\"{{sv}}\"`\n\n"
        "In ra như dưới (nhãn bằng `Write`, giá trị bằng `WriteLine`)."),
  expect="{{kc}}: {{cv}}\n{{kd}}: {{dv}}\n{{ks}}: {{sv}}",
  hints=["`char` chứa đúng **một** ký tự trong nháy đơn: `'{{cv}}'`.", "Số tiền kiểu `decimal` phải có hậu tố `m`, ví dụ `{{dv}}m`."],
  sol="char {{c}} = '{{cv}}';\ndecimal {{d}} = {{dv}}m;\nstring {{s}} = \"{{sv}}\";\nConsole.Write(\"{{kc}}: \");\nConsole.WriteLine({{c}});\nConsole.Write(\"{{kd}}: \");\nConsole.WriteLine({{d}});\nConsole.Write(\"{{ks}}: \");\nConsole.WriteLine({{s}});",
  rows=[
    dict(what="một vé máy bay", c="hangVe", cv="B", d="giaVe", dv="1250000.50", s="hanhTrinh", sv="SGN - HAN", kc="Hang ve", kd="Gia ve", ks="Hanh trinh"),
    dict(what="kết quả học tập", c="xepLoai", cv="A", d="hocBong", dv="3500000", s="hocKy", sv="HK1 2026", kc="Xep loai", kd="Hoc bong", ks="Hoc ky"),
    dict(what="một ghế xem phim", c="hangGhe", cv="F", d="giaGhe", dv="95000", s="phim", sv="Lat Mat 8", kc="Hang ghe", kd="Gia", ks="Phim"),
    dict(what="size áo", c="size", cv="M", d="gia", dv="189000.99", s="mau", sv="Xanh navy", kc="Size", kd="Gia", ks="Mau"),
    dict(what="một khoản vay", c="loaiVay", cv="T", d="soTien", dv="20000000.75", s="nganHang", sv="ACB", kc="Loai", kd="So tien", ks="Ngan hang"),
    dict(what="khu vực đỗ xe", c="khu", cv="C", d="phiGio", dv="25000", s="toaNha", sv="Landmark", kc="Khu", kd="Phi/gio", ks="Toa nha"),
    dict(what="một phòng thi", c="day", cv="D", d="lePhi", dv="300000.5", s="monThi", sv="Tieng Anh", kc="Day", kd="Le phi", ks="Mon thi"),
  ])

T("r2a.7", "fix", "t2a", "Sửa lỗi tên biến: {{what}}", 1,
  task="Chương trình về {{what}} không chạy được vì dùng sai tên biến (C# phân biệt hoa thường, tên không được bắt đầu bằng số). Sửa để in đúng kết quả.",
  starter='int 2{{n1}} = {{v1}};\nstring {{n2}} = "{{v2}}";\nConsole.WriteLine({{n1}});\nConsole.WriteLine({{N2}});',
  expect="{{v1}}\n{{v2}}",
  hints=["Tên biến không được bắt đầu bằng chữ số: bỏ số `2` ở đầu.", "`{{N2}}` và `{{n2}}` là hai tên khác nhau với C#."],
  sol='int {{n1}} = {{v1}};\nstring {{n2}} = "{{v2}}";\nConsole.WriteLine({{n1}});\nConsole.WriteLine({{n2}});',
  derive=lambda r: dict(N2=r["n2"][0].upper() + r["n2"][1:]),
  rows=[
    dict(what="lớp học", n1="soHocVien", v1="32", n2="tenLop", v2="CSharp K5"),
    dict(what="kho hàng", n1="soThung", v1="140", n2="maKho", v2="KHO-B"),
    dict(what="bãi xe", n1="choTrong", v1="17", n2="tenBai", v2="Bai xe tang ham"),
    dict(what="cuộc thi", n1="soDoi", v1="12", n2="giaiThuong", v2="10 trieu"),
    dict(what="phòng khám", n1="soBenhNhan", v1="45", n2="bacSi", v2="BS Hoa"),
    dict(what="chuyến xe", n1="soKhach", v1="29", n2="tuyen", v2="Sai Gon - Da Lat"),
    dict(what="thư viện", n1="soSach", v1="2500", n2="thuThu", v2="Co Tam"),
  ])

T("r2a.8", "code", "t2a", "Chọn kiểu cho đúng: {{what}}", 2,
  task=("Lưu thông tin {{what}} dưới đây vào 5 biến, **tự chọn kiểu phù hợp** (`string`, `int`, `double`, `bool`, `char`), rồi in mỗi biến một dòng bằng `WriteLine(tenBien)`:\n"
        "- {{d1}}: `{{v1}}`\n- {{d2}}: `{{v2}}`\n- {{d3}}: `{{v3}}`\n- {{d4}}: `{{v4}}`\n- {{d5}}: `{{v5}}`"),
  expect="{{v1}}\n{{v2}}\n{{v3}}\n{{V4}}\n{{v5}}",
  hints=["Một ký tự → `char` (nháy đơn). Số có phần lẻ → `double`. Đúng/sai → `bool`."],
  sol="string a = \"{{v1}}\";\nint b = {{v2}};\ndouble c = {{v3}};\nbool d = {{v4}};\nchar e = '{{v5}}';\nConsole.WriteLine(a);\nConsole.WriteLine(b);\nConsole.WriteLine(c);\nConsole.WriteLine(d);\nConsole.WriteLine(e);",
  derive=lambda r: dict(V4=r["v4"].capitalize()),
  rows=[
    dict(what="một thí sinh", d1="Họ tên", v1="Vo Thanh Tam", d2="Số báo danh", v2="10245", d3="Điểm", v3="27.75", d4="Đậu", v4="true", d5="Khối", v5="A"),
    dict(what="một gói cước", d1="Tên gói", v1="MAX90", d2="Số GB", v2="60", d3="Giá (nghìn)", v3="89.9", d4="Tự gia hạn", v4="false", d5="Loại", v5="T"),
    dict(what="một phòng trọ", d1="Địa chỉ", v1="Hem 45 Le Van Sy", d2="Số người", v2="2", d3="Diện tích", v3="22.5", d4="Có gác", v4="true", d5="Dãy", v5="B"),
    dict(what="một đơn thuốc", d1="Tên thuốc", v1="Paracetamol", d2="Số viên", v2="20", d3="Liều (g)", v3="0.5", d4="Cần toa", v4="false", d5="Nhóm", v5="C"),
    dict(what="một trận đấu", d1="Đội nhà", v1="Hai Phong FC", d2="Khán giả", v2="18000", d3="Kiểm soát bóng (%)", v3="56.4", d4="Thắng", v4="true", d5="Bảng", v5="D"),
    dict(what="một chuyến tàu", d1="Mã tàu", v1="SE3", d2="Số toa", v2="14", d3="Giờ chạy", v3="31.5", d4="Có toa ăn", v4="true", d5="Hạng", v5="N"),
    dict(what="một máy tính", d1="Model", v1="ThinkPad E14", d2="RAM (GB)", v2="16", d3="Màn hình (inch)", v3="15.6", d4="Có SSD", v4="true", d5="Thế hệ", v5="G"),
  ])

# ============ t2b: ghep bien vao cau, var, const ============
T("r2b.1", "code", "t2b", "Câu từ biến: {{what}}", 1,
  task="Có sẵn 3 biến dưới đây. Dùng **một lệnh** `Console.WriteLine($\"...\")` để in câu như kết quả.\n```csharp\nstring {{n1}} = \"{{v1}}\";\nstring {{n2}} = \"{{v2}}\";\nint {{n3}} = {{v3}};\n```",
  expect="{{sentence}}",
  hints=["Đặt `$` trước dấu nháy mở, tên biến đặt trong `{ }`: `$\"... {{{n1}}} ...\"`"],
  sol='string {{n1}} = "{{v1}}";\nstring {{n2}} = "{{v2}}";\nint {{n3}} = {{v3}};\nConsole.WriteLine($"{{tpl}}");',
  derive=lambda r: dict(sentence=r["tpl"].replace("{" + r["n1"] + "}", r["v1"]).replace("{" + r["n2"] + "}", r["v2"]).replace("{" + r["n3"] + "}", r["v3"])),
  rows=[
    dict(what="đặt bàn", n1="ten", v1="Andrew", n2="nhaHang", v2="Pizza 4P", n3="soNguoi", v3="4", tpl="{ten} da dat ban o {nhaHang} cho {soNguoi} nguoi."),
    dict(what="giao hàng", n1="shipper", v1="Anh Tai", n2="khuVuc", v2="Quan 7", n3="soDon", v3="15", tpl="{shipper} con {soDon} don o {khuVuc}."),
    dict(what="lớp học", n1="giaoVien", v1="Co Lan", n2="mon", v2="C#", n3="siSo", v3="28", tpl="Lop {mon} cua {giaoVien} co {siSo} hoc vien."),
    dict(what="chuyến đi", n1="diemDi", v1="Ha Noi", n2="diemDen", v2="Sa Pa", n3="soGio", v3="6", tpl="Tu {diemDi} den {diemDen} mat khoang {soGio} gio."),
    dict(what="sách mượn", n1="docGia", v1="Minh", n2="sach", v2="Nha Gia Kim", n3="soNgay", v3="14", tpl="{docGia} muon cuon {sach} trong {soNgay} ngay."),
    dict(what="trận đấu", n1="doiNha", v1="Ha Noi FC", n2="doiKhach", v2="Viettel", n3="phut", v3="90", tpl="{doiNha} gap {doiKhach}, tran dau keo dai {phut} phut."),
    dict(what="khóa học online", n1="khoa", v1="SQL co ban", n2="nenTang", v2="Udemy", n3="soBai", v3="42", tpl="Khoa {khoa} tren {nenTang} gom {soBai} bai."),
    dict(what="căn hộ cho thuê", n1="duAn", v1="Vinhomes", n2="quan", v2="Binh Thanh", n3="tang", v3="21", tpl="Can ho {duAn} o {quan}, tang {tang}."),
  ])

def tong(r):
    return dict(total=int(r["qty"]) * int(r["price"]))

T("r2b.2", "code", "t2b", "Tính tiền trong câu: {{item}}", 1,
  task=("Tạo biến `soLuong = {{qty}}` và `donGia = {{price}}` (kiểu `int`). In câu dưới, trong đó **tổng tiền tính ngay trong `{ }`** bằng `soLuong * donGia` (không tạo biến tổng)."),
  expect="Mua {{qty}} {{unit}} {{item}}, moi {{unit}} {{price}}d, tong {{total}}d",
  hints=["Trong `{ }` viết được phép tính: `{soLuong * donGia}`."],
  sol='int soLuong = {{qty}};\nint donGia = {{price}};\nConsole.WriteLine($"Mua {soLuong} {{unit}} {{item}}, moi {{unit}} {donGia}d, tong {soLuong * donGia}d");',
  derive=tong,
  rows=[
    dict(item="banh mi", unit="o", qty="3", price="20000"),
    dict(item="tra sua", unit="ly", qty="4", price="35000"),
    dict(item="ve xem phim", unit="ve", qty="2", price="95000"),
    dict(item="so tay", unit="cuon", qty="5", price="18000"),
    dict(item="ca phe", unit="goi", qty="6", price="42000"),
    dict(item="ao thun", unit="cai", qty="2", price="149000"),
    dict(item="sau rieng", unit="kg", qty="3", price="115000"),
    dict(item="ve xe buyt", unit="ve", qty="10", price="7000"),
  ])

T("r2b.3", "code", "t2b", "Hằng số: {{what}}", 2,
  task=("Khai báo hằng số `const int {{cname}} = {{cval}};` và biến `int {{vname}} = {{v}};`. In câu dưới, kết quả quy đổi tính trong `{ }` bằng `{{vname}} * {{cname}}`."),
  expect="{{v}} {{u1}} = {{res}} {{u2}}",
  hints=["Hằng số dùng như biến bình thường, chỉ là không gán lại được: `{{{vname}} * {{cname}}}`."],
  sol='const int {{cname}} = {{cval}};\nint {{vname}} = {{v}};\nConsole.WriteLine($"{{{vname}}} {{u1}} = {{{vname}} * {{cname}}} {{u2}}");',
  derive=lambda r: dict(res=int(r["v"]) * int(r["cval"])),
  rows=[
    dict(what="giờ ra phút", cname="PhutMoiGio", cval="60", vname="soGio", v="8", u1="gio", u2="phut"),
    dict(what="tuần ra ngày", cname="NgayMoiTuan", cval="7", vname="soTuan", v="12", u1="tuan", u2="ngay"),
    dict(what="km ra mét", cname="MetMoiKm", cval="1000", vname="soKm", v="21", u1="km", u2="m"),
    dict(what="phút ra giây", cname="GiayMoiPhut", cval="60", vname="soPhut", v="45", u1="phut", u2="giay"),
    dict(what="tá ra cái", cname="CaiMoiTa", cval="12", vname="soTa", v="9", u1="ta", u2="cai"),
    dict(what="năm ra tháng", cname="ThangMoiNam", cval="12", vname="soNam", v="3", u1="nam", u2="thang"),
    dict(what="kg ra gam", cname="GamMoiKg", cval="1000", vname="soKg", v="5", u1="kg", u2="g"),
    dict(what="thùng ra lon", cname="LonMoiThung", cval="24", vname="soThung", v="7", u1="thung", u2="lon"),
  ])

T("r2b.4", "fix", "t2b", "Sửa lỗi ghép chuỗi: {{what}}", 1,
  task="Chương trình in thông tin {{what}} nhưng có 3 lỗi: dòng 1 in ra nguyên chữ `{...}`, dòng 2 không chạy được, dòng 3 thiếu ngoặc nhọn. Sửa cho đúng kết quả.",
  starter='string {{n1}} = "{{v1}}";\nint {{n2}} = {{v2}};\nConsole.WriteLine("{{k1}}: {{{n1}}}");\nConsole.WriteLine($"{{k2}}: {{{N2}}}");\nConsole.WriteLine($"Gap doi: {{n2}} * 2");',
  expect="{{k1}}: {{v1}}\n{{k2}}: {{v2}}\nGap doi: {{dbl}}",
  hints=["Thiếu `$` thì `{...}` được in nguyên văn.", "Tên biến phân biệt hoa thường; phép tính phải nằm trong `{ }`."],
  sol='string {{n1}} = "{{v1}}";\nint {{n2}} = {{v2}};\nConsole.WriteLine($"{{k1}}: {{{n1}}}");\nConsole.WriteLine($"{{k2}}: {{{n2}}}");\nConsole.WriteLine($"Gap doi: {{{n2}} * 2}");',
  derive=lambda r: dict(N2=r["n2"][0].upper() + r["n2"][1:], dbl=int(r["v2"]) * 2),
  rows=[
    dict(what="cửa hàng", n1="tenShop", v1="Shop Hoa", k1="Shop", n2="soDon", v2="37", k2="So don"),
    dict(what="khách sạn", n1="khachSan", v1="Muong Thanh", k1="Khach san", n2="soPhong", v2="120", k2="So phong"),
    dict(what="game", n1="nhanVat", v1="Hiep si", k1="Nhan vat", n2="mau", v2="250", k2="Mau"),
    dict(what="lớp học", n1="lop", v1="10A1", k1="Lop", n2="siSo", v2="42", k2="Si so"),
    dict(what="vườn cây", n1="loaiCay", v1="Cam sanh", k1="Loai cay", n2="soCay", v2="85", k2="So cay"),
    dict(what="đội bóng", n1="doi", v1="Song Lam", k1="Doi", n2="soBan", v2="19", k2="So ban thang"),
    dict(what="quán cà phê", n1="quan", v1="Cafe Gio", k1="Quan", n2="soBan", v2="16", k2="So ban"),
  ])

T("r2b.5", "code", "t2b", "Dùng var: {{what}}", 1,
  task=("Dùng `var` để tạo 3 biến cho {{what}}: `{{n1}} = \"{{v1}}\"`, `{{n2}} = {{v2}}`, `{{n3}} = {{v3}}`. "
        "In 2 dòng như dưới; dòng 2 tính tổng `{{n2}} + {{n3}}` ngay trong `{ }`."),
  expect="{{v1}}: {{v2}} va {{v3}}\nTong: {{sum}}",
  hints=["`var` để máy tự đoán kiểu: `var {{n2}} = {{v2}};` sẽ là `int`."],
  sol='var {{n1}} = "{{v1}}";\nvar {{n2}} = {{v2}};\nvar {{n3}} = {{v3}};\nConsole.WriteLine($"{{{n1}}}: {{{n2}}} va {{{n3}}}");\nConsole.WriteLine($"Tong: {{{n2}} + {{n3}}}");',
  derive=lambda r: dict(sum=int(r["v2"]) + int(r["v3"])),
  rows=[
    dict(what="hai ca bán hàng", n1="cuaHang", v1="Chi nhanh Q1", n2="caSang", v2="34", n3="caChieu", v3="51"),
    dict(what="điểm hai hiệp", n1="tranDau", v1="Chung ket", n2="hiep1", v2="2", n3="hiep2", v3="3"),
    dict(what="khách hai ngày", n1="suKien", v1="Hoi cho sach", n2="ngay1", v2="1250", n3="ngay2", v3="1830"),
    dict(what="bài viết hai tuần", n1="blog", v1="TechMAG", n2="tuan1", v2="12", n3="tuan2", v3="15"),
    dict(what="lượt tải hai bản", n1="ungDung", v1="App ghi chu", n2="banIOS", v2="4200", n3="banAndroid", v3="6900"),
    dict(what="học sinh hai lớp", n1="khoi", v1="Khoi 10", n2="lopA", v2="40", n3="lopB", v3="38"),
    dict(what="km hai ngày", n1="chuyenDi", v1="Phuot Ha Giang", n2="ngayDau", v2="180", n3="ngaySau", v3="145"),
  ])

T("r2b.6", "code", "t2b", "Phiếu nhiều dòng một lệnh: {{what}}", 2,
  task=("Tạo các biến `{{n1}} = \"{{v1}}\"`, `{{n2}} = {{v2}}`, `{{n3}} = \"{{v3}}\"`. Dùng **đúng một lệnh** `Console.WriteLine($\"...\")` có `\\n` để in phiếu 3 dòng như dưới."),
  expect="{{k1}}: {{v1}}\n{{k2}}: {{v2}}\n{{k3}}: {{v3}}",
  hints=["Kết hợp `$` và `\\n` trong cùng một chuỗi: `$\"{{k1}}: {{{n1}}}\\n{{k2}}: ...\"`."],
  sol='string {{n1}} = "{{v1}}";\nint {{n2}} = {{v2}};\nstring {{n3}} = "{{v3}}";\nConsole.WriteLine($"{{k1}}: {{{n1}}}\\n{{k2}}: {{{n2}}}\\n{{k3}}: {{{n3}}}");',
  rows=[
    dict(what="phiếu khám", n1="benhNhan", v1="Nguyen Hoa", k1="Benh nhan", n2="stt", v2="17", k2="So thu tu", n3="phong", v3="Noi tong quat", k3="Phong"),
    dict(what="phiếu gửi đồ", n1="khach", v1="Tran Long", k1="Khach", n2="soTu", v2="42", k2="So tu", n3="gioGui", v3="09:15", k3="Gio gui"),
    dict(what="vé tàu", n1="hanhKhach", v1="Le Vy", k1="Hanh khach", n2="toa", v2="5", k2="Toa", n3="ghe", v3="22B", k3="Ghe"),
    dict(what="phiếu bảo hành", n1="sanPham", v1="Tai nghe Sony", k1="San pham", n2="soThang", v2="12", k2="Bao hanh (thang)", n3="serial", v3="SN-88421", k3="Serial"),
    dict(what="thẻ dự thi", n1="thiSinh", v1="Pham Duy", k1="Thi sinh", n2="sbd", v2="2045", k2="SBD", n3="phongThi", v3="P.305", k3="Phong thi"),
    dict(what="đơn sửa xe", n1="chuXe", v1="Anh Ba", k1="Chu xe", n2="soKm", v2="23450", k2="So km", n3="hangMuc", v3="Thay nhot", k3="Hang muc"),
    dict(what="phiếu mượn sách", n1="docGia", v1="Thu Trang", k1="Doc gia", n2="soCuon", v2="3", k2="So cuon", n3="hanTra", v3="25/12", k3="Han tra"),
  ])

T("r2b.7", "code", "t2b", "Nối bằng + và bằng $: {{what}}", 2,
  task=("Với 2 biến `string {{n1}} = \"{{v1}}\"` và `int {{n2}} = {{v2}}`, in **cùng một câu hai lần**: dòng 1 ghép bằng dấu `+`, dòng 2 ghép bằng `$\"...\"`. Hai dòng phải giống hệt nhau."),
  expect="{{line}}\n{{line}}",
  hints=["Cách `+`: `\"{{pre}}\" + {{n1}} + \"...\"` — để ý khoảng trắng nằm trong các chuỗi ghép."],
  sol='string {{n1}} = "{{v1}}";\nint {{n2}} = {{v2}};\nConsole.WriteLine("{{pre}}" + {{n1}} + "{{mid}}" + {{n2}} + "{{post}}");\nConsole.WriteLine($"{{pre}}{{{n1}}}{{mid}}{{{n2}}}{{post}}");',
  derive=lambda r: dict(line=r["pre"] + r["v1"] + r["mid"] + r["v2"] + r["post"]),
  rows=[
    dict(what="lời chào", n1="ten", v1="Andrew", n2="soNgay", v2="15", pre="Chao ", mid=", ban da hoc ", post=" ngay lien tiep"),
    dict(what="thông báo kho", n1="hang", v1="Ban phim", n2="ton", v2="8", pre="Mat hang ", mid=" chi con ", post=" cai"),
    dict(what="vé số", n1="nguoiTrung", v1="Chu Tu", n2="giai", v2="2", pre="", mid=" trung giai ", post=""),
    dict(what="tin nhắn", n1="nguoiGui", v1="Me", n2="soTin", v2="3", pre="Ban co ", mid="", post=" tin nhan moi"),
    dict(what="nhiệm vụ game", n1="nhiemVu", v1="Diet rong", n2="thuong", v2="500", pre="Hoan thanh ", mid=", thuong ", post=" vang"),
    dict(what="đặt phòng", n1="khachSan", v1="Ana Mandara", n2="soDem", v2="2", pre="Dat ", mid=" trong ", post=" dem"),
    dict(what="hẹn giờ", n1="viec", v1="Hop nhom", n2="phut", v2="10", pre="", mid=" bat dau sau ", post=" phut"),
  ])

T("r2b.8", "code", "t2b", "Bảng điểm có tính toán: {{what}}", 2,
  task=("Tạo 3 biến `int`: `{{n1}} = {{a}}`, `{{n2}} = {{b}}`, `{{n3}} = {{c}}`. In 3 dòng, mọi phép tính viết ngay trong `{ }`:\n"
        "- Dòng 1: liệt kê 3 giá trị\n- Dòng 2: tổng 3 giá trị\n- Dòng 3: {{n1}} hơn {{n3}} bao nhiêu"),
  expect="{{k}}: {{a}}, {{b}}, {{c}}\nTong: {{sum}}\nChenh lech: {{diff}}",
  hints=["Dòng 3: `{{{n1}} - {{n3}}}`."],
  sol='int {{n1}} = {{a}};\nint {{n2}} = {{b}};\nint {{n3}} = {{c}};\nConsole.WriteLine($"{{k}}: {{{n1}}}, {{{n2}}}, {{{n3}}}");\nConsole.WriteLine($"Tong: {{{n1}} + {{n2}} + {{n3}}}");\nConsole.WriteLine($"Chenh lech: {{{n1}} - {{n3}}}");',
  derive=lambda r: dict(sum=int(r["a"]) + int(r["b"]) + int(r["c"]), diff=int(r["a"]) - int(r["c"])),
  rows=[
    dict(what="doanh số 3 tháng", k="Doanh so", n1="thang10", n2="thang11", n3="thang12", a="320", b="280", c="190"),
    dict(what="điểm 3 vòng thi", k="Diem", n1="vong1", n2="vong2", n3="vong3", a="95", b="88", c="72"),
    dict(what="số khách 3 ngày", k="Khach", n1="thu6", n2="thu7", n3="chuNhat", a="410", b="385", c="260"),
    dict(what="km chạy 3 tuần", k="Km", n1="tuan1", n2="tuan2", n3="tuan3", a="42", b="35", c="28"),
    dict(what="lượt xem 3 video", k="Luot xem", n1="video1", n2="video2", n3="video3", a="15000", b="9200", c="4300"),
    dict(what="đơn hàng 3 ca", k="Don", n1="caSang", n2="caTrua", n3="caToi", a="87", b="64", c="39"),
    dict(what="sách bán 3 quầy", k="Sach", n1="quayA", n2="quayB", n3="quayC", a="156", b="133", c="98"),
  ])

# ============ Tong hop Level 2 ============
def l2card(r):
    b, m = frame(r["shop"].upper(), ch="=", corner="+")
    return dict(border=b, mid=m, total=int(r["qty"]) * int(r["price"]))

T("r2x.1", "code", "t1c+t2a+t2b", "Tổng hợp L2 · Hóa đơn {{shop}}", 3,
  task=("Viết chương trình in hóa đơn như dưới. Yêu cầu:\n"
        "- Tên cửa hàng lưu trong `const string TenShop = \"{{SHOP}}\";`\n"
        "- Tên khách, tên món (`string`), số lượng, đơn giá (`int`) lưu trong biến.\n"
        "- Dòng món và dòng tổng dùng `$\"...\"`; tổng tính trong `{ }`.\n"
        "- Lời cảm ơn nằm trong dấu nháy kép."),
  expect='{{border}}\n{{mid}}\n{{border}}\nKhach: {{khach}}\n{{item}} x {{qty}} = {{total}}d\n"Cam on {{khach}}!"',
  hints=["Khung có thể ghép: `$\"| {TenShop} |\"` cho dòng giữa.", "Nháy kép trong chuỗi `$`: `$\"\\\"Cam on {khach}!\\\"\"`."],
  sol=('const string TenShop = "{{SHOP}}";\nstring khach = "{{khach}}";\nstring mon = "{{item}}";\nint soLuong = {{qty}};\nint donGia = {{price}};\n'
       'Console.WriteLine("{{border}}");\nConsole.WriteLine($"| {TenShop} |");\nConsole.WriteLine("{{border}}");\n'
       'Console.WriteLine($"Khach: {khach}");\nConsole.WriteLine($"{mon} x {soLuong} = {soLuong * donGia}d");\nConsole.WriteLine($"\\"Cam on {khach}!\\"");'),
  derive=lambda r: dict(l2card(r), SHOP=r["shop"].upper()),
  rows=[
    dict(shop="Cafe Gio", khach="Anh Minh", item="Bac xiu", qty="3", price="29000"),
    dict(shop="Pho Thin", khach="Chi Lan", item="Pho tai", qty="2", price="60000"),
    dict(shop="Tiem Sach Xua", khach="Ban Khoa", item="So tay", qty="4", price="25000"),
    dict(shop="Banh Mi Huynh Hoa", khach="Co Ba", item="Banh mi dac biet", qty="5", price="68000"),
    dict(shop="Tra Sua Moc", khach="Be Na", item="Tra dao", qty="2", price="40000"),
    dict(shop="Hoa Tuoi Lan", khach="Anh Phuc", item="Bo hoa hong", qty="1", price="350000"),
    dict(shop="Com Tam Ba Ghien", khach="Chu Sau", item="Com suon bi cha", qty="3", price="75000"),
  ])

T("r2x.2", "code", "t2a+t2b", "Tổng hợp L2 · Hồ sơ {{name}}", 3,
  task=("In hồ sơ nhân viên 5 dòng như dưới. Yêu cầu:\n"
        "- `const string CongTy = \"{{company}}\";`\n"
        "- Họ tên `string`, tuổi `int`, lương tháng `int`, làm từ xa `bool`, hạng `char`.\n"
        "- Mọi dòng dùng `$\"...\"`; lương năm = lương tháng × 12 tính trong `{ }`."),
  expect="Cong ty: {{company}}\nNhan vien: {{name}} ({{age}} tuoi) - hang {{grade}}\nLuong thang: {{salary}}\nLuong nam: {{year}}\nLam tu xa: {{REMOTE}}",
  hints=["`char hang = '{{grade}}';` — nháy đơn.", "`{luongThang * 12}` cho dòng lương năm."],
  sol=('const string CongTy = "{{company}}";\nstring hoTen = "{{name}}";\nint tuoi = {{age}};\nint luongThang = {{salary}};\nbool lamTuXa = {{remote}};\nchar hang = \'{{grade}}\';\n'
       'Console.WriteLine($"Cong ty: {CongTy}");\nConsole.WriteLine($"Nhan vien: {hoTen} ({tuoi} tuoi) - hang {hang}");\nConsole.WriteLine($"Luong thang: {luongThang}");\n'
       'Console.WriteLine($"Luong nam: {luongThang * 12}");\nConsole.WriteLine($"Lam tu xa: {lamTuXa}");'),
  derive=lambda r: dict(year=int(r["salary"]) * 12, REMOTE=r["remote"].capitalize()),
  rows=[
    dict(company="TechMAG", name="Do Minh Tri", age="29", salary="18000000", remote="true", grade="B"),
    dict(company="Phuong Bac", name="Nguyen Thu Ha", age="34", salary="22000000", remote="false", grade="A"),
    dict(company="Sao Viet", name="Le Quoc Bao", age="25", salary="12500000", remote="true", grade="C"),
    dict(company="An Phat", name="Tran Mai Anh", age="41", salary="35000000", remote="false", grade="A"),
    dict(company="Hoa Sen", name="Pham Gia Huy", age="23", salary="9800000", remote="false", grade="D"),
    dict(company="Minh Long", name="Vo Ngoc Han", age="31", salary="27000000", remote="true", grade="B"),
    dict(company="Dong A", name="Huynh Tan Loc", age="38", salary="30500000", remote="true", grade="A"),
  ])
