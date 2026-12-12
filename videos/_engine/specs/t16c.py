# Level 16 · Bài 3 — Dự án tổng hợp: quản lý thư viện (t16c)
from helpers import *
H = 'var todos = new List<string>();'
TOP = [H, 'while (true)', '{', '    Console.WriteLine("1. Xem  2. Them  0. Thoat");', '    string choice = Console.ReadLine() ?? "";']
IF0 = ['    if (choice == "0") { Console.WriteLine("Tam biet!"); break; }']
C1, C2 = '        case "1": Console.WriteLine("chua lam"); break;', '        case "2": Console.WriteLine("chua lam"); break;'
DF = '        default: Console.WriteLine("Lua chon khong hop le."); break;'
def SW(*c): return ['    switch (choice)', '    {'] + list(c) + ['    }']
A2 = ['        case "2":', '            Console.Write("Ten viec: ");', '            todos.Add(Console.ReadLine() ?? "");', '            break;']
A1 = ['        case "1":', '            for (int i = 0; i < todos.Count; i++)', '                Console.WriteLine($"{i + 1}. {todos[i]}");', '            break;']
V2 = TOP + ['}']; V3 = TOP + SW(C1, C2, DF) + ['}']; V4 = TOP + SW(C1, C2, '        case "0": break;', DF) + ['}']
V5 = TOP + IF0 + SW(C1, C2, DF) + ['}']; V6 = TOP + IF0 + SW(C1, *A2, DF) + ['}']; V7 = TOP + IF0 + SW(*A1, *A2, DF) + ['}']
MENU = "1. Xem  2. Them  0. Thoat"
KH = ['var books = LoadBooks(FilePath);', 'while (true)', '{', '    // menu ...', '}', '', 'static List<Book> LoadBooks(string path) { /* ... */ }', 'static void SaveBooks(string path, List<Book> books) { /* ... */ }', 'static void ShowBooks(List<Book> books) { /* ... */ }', '', 'class Book', '{', '    // Title, Author, IsBorrowed, constructor, ToString', '}']
def moc(i, lv, t, y=False):
    return '<div class="card" id="m%d" style="width:310px;padding:30px 26px%s"><p class="sm"><span>Mốc %d · Level %s</span></p><p class="mid" style="margin-top:14px"><span>%s</span></p></div>' % (i, ";background:var(--accent)" if y else "", i, lv, t)
TL = '<div class="flex" style="gap:24px;align-items:stretch;justify-content:center">' + moc(1, 2, "In phiếu sách") + moc(2, 6, "Menu nhận lệnh") + moc(3, 10, "Quản lý nhiều tên sách") + moc(4, 13, "Lưu thư viện vào file") + moc(5, 16, "Chương trình hoàn chỉnh", True) + '</div>'
def errs():
    w = [62, 80, 48, 90, 71, 55, 84, 66, 40, 77, 59, 88, 50, 73]
    r = "".join('<div style="height:14px;width:%d%%;margin:13px 0;border-radius:7px;background:%s"></div>' % (x, "#c0392b" if i in (1, 2, 4, 6, 7, 9, 11, 12) else "rgba(0,0,0,.22)") for i, x in enumerate(w))
    return '<div id="l" class="card" style="width:640px"><p class="sm"><span>Program.cs · 150 dòng gõ một mạch</span></p>%s</div>' % r
VD = center(errs(), col('<p class="big" id="a"><span>Viết hết một mạch rồi mới bấm chạy</span></p>', '<p class="big" id="b"><span>→ <b>hàng chục lỗi cùng lúc</b></span></p>', '<p class="mid" id="c"><span>Không biết bắt đầu sửa từ đâu, dễ nản</span></p>', '<p class="mid" id="d"><span>Lập trình viên có kinh nghiệm <span class="y">không làm như vậy</span></span></p>', gap=36, style="width:820px"), gap=80)
def opt(k, t): return '<div class="card" id="o%s" style="padding:26px 34px;width:1200px"><p class="big"><span><b>%s.</b>&nbsp; %s</span></p></div>' % (k, k, t)
DN = center(col(opt("A", "Viết class Book thật đầy đủ trước"), opt("B", "Viết phần lưu file trước"), opt("C", "Viết khung menu chạy được trước"), opt("D", "Viết tất cả rồi chạy một lần"), gap=22))
SPEC = {
    "dir": "bai-16-3-du-an-tong-hop-quan-ly-thu-vien", "script_dir": "Level 16 - Bai hoc 3 - Du an tong hop quan ly thu vien",
    "lesson": {"label": "Level 16 · Bài 3", "title": "Dự án tổng hợp: quản lý thư viện", "exercise": "Bài 16.6: Dự án thư viện · Mốc 5", "homework": "16.6 (nhiệm vụ bắt buộc) · 16.7 Bài cuối: thêm chức năng trả sách", "next": "Hoàn thành khóa Luyện C#"},
    "rail": ["Mở đầu", "Hành trình", "Vấn đề", "Bản đồ kiến thức", "Đoán", "Bốn bước", "Chia nhỏ", "Ba tình huống", "Lỗi hay gặp", "Làm mẫu", "Bài tập", "Tổng kết"],
    "scenes": [
        {"type": "title", "slug": "mo-dau", "goals": [("Nhìn lại mọi thứ đã học", "bạn sẽ ghép"), ("Cách xây một chương trình lớn", "quan trọng hơn"), ("Cách tự kiểm tra chương trình", "mà không bị rối")]},
        {"type": "slides", "slug": "hanh-trinh", "kicker": "Nhìn lại hành trình dự án", "steps": [{"t": 0.3, "html": TL, "reveal": [("#m1", "ở level 2"), ("#m2", "ở level 6"), ("#m3", "ở level 10"), ("#m4", "ở level 13"), ("#m5", "hôm nay là")]}]},
        {"type": "slides", "slug": "van-de", "kicker": "Đặt vấn đề", "steps": [{"t": 0.3, "html": VD, "reveal": [("#a", "sai lầm phổ"), ("#b", "kết quả là"), ("#c", "không biết bắt"), ("#d", "lập trình viên có")]}]},
        {"type": "rows", "slug": "ban-do", "kicker": "Bản đồ kiến thức", "heads": ["Phần", "Kiến thức", "Level"], "rows": [
            {"a": "Menu lặp đến khi thoát", "b": "while, switch", "c": "5–6", "cue": "menu lặp tới"}, {"a": "Nhập liệu an toàn", "b": "ReadLine, kiểm tra rỗng", "c": "4, 13", "cue": "nhập liệu an"}, {"a": "Danh sách sách", "b": "List&lt;Book&gt;", "c": "10", "cue": "danh sách sách là"}, {"a": "Class Book", "b": "property, constructor, ToString", "c": "11", "cue": "class Book có"}, {"a": "Tìm, lọc, sắp xếp", "b": "LINQ", "c": "14", "cue": "tìm lọc sắp"}, {"a": "Lưu và nạp", "b": "File", "c": "13", "cue": "lưu và nạp"}, {"a": "Chia nhỏ", "b": "hàm có tên rõ ràng", "c": "9", "cue": "và toàn bộ"}]},
        {"type": "slides", "slug": "doan", "kicker": "Đoán trước · bắt đầu từ đâu?", "steps": [{"t": 0.3, "html": DN, "reveal": [("#oA", 0.6), ("#oB", 1.1), ("#oC", 1.6), ("#oD", 2.1)]}]},
        {"type": "cards", "slug": "bon-buoc", "kicker": "Đáp án: C", "heading": "Bốn bước làm một chương trình lớn", "cards": [
            {"title": "1. Khung menu trước", "code": ['"chua lam"'], "body": "Mỗi lựa chọn chỉ in “chưa làm”. Chạy được rồi mới làm tiếp.", "cue": "bước một"},
            {"title": "2. Từng chức năng một", "code": ["sua 1 chut → chay thu"], "body": "Có lỗi thì biết ngay nó nằm ở đâu.", "cue": "bước hai"},
            {"title": "3. Thử trường hợp xấu", "code": ["9 · Abc · da muon"], "body": "Số ngoài menu, tên không có, sách đã được mượn.", "cue": "bước ba"},
            {"title": "4. Lưu file sau cùng", "code": ["thoat → chay lai"], "body": "Kiểm tra dữ liệu còn không.", "cue": "bước bốn"}]},
        {"type": "code", "slug": "chia-nho", "kicker": "Chia nhỏ thành hàm và class", "code": KH, "layout": "stack",
         "steps": [{"cue": "phần code chính", "line": [0, 1, 2, 3, 4], "note": "Code chính chỉ <span class='y'>điều phối</span>"}, {"cue": "LoadBooks nạp", "line": 6, "note": "Nạp sách từ file"}, {"cue": "SaveBooks lưu", "line": 7, "note": "Lưu sách ra file"}, {"cue": "ShowBooks in", "line": 8, "note": "In danh sách"}, {"cue": "class Book giữ", "line": [10, 11, 12, 13], "note": "Tên, tác giả, đang được mượn hay không"}, {"cue": "đây chỉ là", "line": -1, "note": "Đây là bộ khung. Phần ruột từng hàm là <b>việc của bạn</b>."}]},
        {"type": "rows", "slug": "ba-tinh-huong", "kicker": "Thử thay đổi · tự kiểm tra “Mượn sách” bằng 3 tình huống", "heads": ["Tình huống", "Nhập", "Mong đợi"], "rows": [
            {"a": "Thành công", "b": "clean code", "c": "Da muon: Clean Code", "cue": "viết thường"}, {"a": "Trường hợp đặc biệt", "b": "Clean Code (đã mượn)", "c": "Sach dang duoc muon.", "cue": "phải báo sách"}, {"a": "Không tìm thấy", "b": "Abc", "c": "Khong tim thay sach.", "cue": "còn gõ"}]},
        {"type": "cards", "slug": "loi", "kicker": "Trước khi làm bài", "heading": "Ba lỗi hay gặp", "cards": [
            {"title": "Không tìm thấy “clean code”", "code": ["StringComparison", "    .OrdinalIgnoreCase"], "body": "So sánh không phân biệt hoa thường.", "cue": "thứ nhất"},
            {"title": "Chọn 0 mà menu không thoát", "code": ['if (choice == "0") break;', "switch (choice) { ... }"], "body": "break trong switch chỉ thoát switch.", "cue": "thứ hai"},
            {"title": "Chạy lại mà mất dữ liệu", "code": ["SaveBooks(path, books);"], "body": "Quên lưu trước khi thoát.", "cue": "thứ ba"}]},
        {"type": "rider", "slug": "lam-mau", "project": "ViecCanLam", "variants": [['int x = 10;', 'Console.WriteLine(x);'], [''], [H], V2, V4, V5, V6, V7],
         "runs": [[MENU, IN("0"), MENU], [MENU, IN("0"), "Tam biet!"], [MENU, IN("2"), "Ten viec: " + IN("Mua sua"), MENU], [MENU, IN("1"), "1. Mua sua", "2. Hoc C#", MENU]],
         "steps": start() + [{"cue": "Delete tạo", "v": 2, "type": True, "from_v": 1, "span": 2.5}, T(3, "bước hai", 9, "Vòng while: in menu, đọc lựa chọn"), T(4, "bước ba", 10, "switch: mỗi lựa chọn in “chưa làm”"), {"cue": "case 0 với", "box": (9, 8, 24), "hold": 3}, {"cue": "bước bốn", "label": "Chạy thử, chọn 0"}, {"cue": "menu vẫn hiện", "run": 0}, {"cue": "sửa lại ngay", "v": 5, "closerun": True, "box": (5, 4, 64), "hold": 7}, {"cue": "chạy lại chọn", "run": 1}, T(6, "bước năm", 8, "Làm thật lựa chọn 2", closerun=True), {"cue": "chạy thử ngay", "run": 2}, T(7, "bước sáu", 5, "Làm thật lựa chọn 1", closerun=True), {"cue": "chạy thêm hai", "run": 3}]},
        {"type": "exercise", "slug": "bai-tap", "expect": ["1. Xem  2. Them  3. Muon  4. Dang muon  0. Thoat", IN("3"), "Ten sach: " + IN("clean code"), "Da muon: Clean Code"], "expect_cue": "kết quả mẫu", "rf": 28, "reqs": [("<b>16.6</b>: menu xem, thêm, mượn, đang mượn, thoát (bắt buộc)", "bài 16.6"), ("Lưu dữ liệu vào <code>thu-vien.txt</code> khi thoát", "lưu dữ liệu"), ("<b>16.7</b>: thêm <code>5. Tra</code>, xử lý ba tình huống", "bài 16.7")], "sol": "bài 16.6 và 16.7", "stop_cue": "video không giải", "stop_text": "Tự làm, theo bốn bước vừa học", "sol_cue": "đây là bài về nhà", "sol_text": "Bài về nhà: mở nút <b>Bài giải</b> sẽ tính <b>0 điểm</b>"},
        {"type": "summary", "slug": "tong-ket", "aw": 460, "rows": [("khung menu trước", "Làm từng chức năng một", "viết khung menu"), ("chạy thử ngay", "Sau mỗi thay đổi", "và chạy thử"), ("3 tình huống", "Thành công · đặc biệt · không tìm thấy", "kiểm tra ba"), ("lưu file sau cùng", "Kiểm tra bằng cách chạy lại", "và thêm lưu")],
         "hw": [("Về nhà", "16.6 (nhiệm vụ bắt buộc) · 16.7 Bài cuối: trả sách", "khi hoàn thành", "homework"), ("Chúc mừng", "Bạn đã hoàn thành khóa Luyện C#", "chúc mừng bạn", "next_lesson")]},
    ],
}
