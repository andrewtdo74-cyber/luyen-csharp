# Level 2 · Bài 2 — Ghép biến vào câu, var và const (t2b)
from helpers import *
A = ['string tenSach = "Clean Code";', 'int soBan = 3;']
P = 'Console.WriteLine($"Sach: {tenSach} - con {soBan} ban");'
P0 = P.replace('$', '')
A10 = [A[0], 'int soBan = 10;']
CONST = ['const double Pi = 3.14;']
G = ['string ten = "An";', 'int tuoi = 20;', 'Console.WriteLine($"{ten} nam nay {tuoi} tuoi, sang nam {tuoi + 1} tuoi");']
OG = "An nam nay 20 tuoi, sang nam 21 tuoi"
VB = center(
    '<div class="card" style="font:700 46px/1.7 var(--mono);padding:34px 40px"><span>Sach: </span><span class="y" id="p1">Clean Code</span><span> - con </span><span class="y" id="p2">3</span><span> ban</span><p class="sm" id="fix" style="margin-top:18px"><span>Phần còn lại: chữ cố định</span></p></div>',
    col(box("tenSach", "Clean Code", "string", "b1", 380, 220, 48), box("soBan", "3", "int", "b2", 380, 220, 90), gap=40), gap=110)
MAU = col(codeb(A + [P], "c", 32),
          '<div class="card" style="font:700 46px/1.8 var(--mono)"><span>Sach: </span><span id="o1" style="display:inline-block;min-width:330px;border:4px dashed var(--ink);border-radius:8px;text-align:center"><span id="f1" class="y">Clean Code</span></span><span> - con </span><span id="o2" style="display:inline-block;min-width:110px;border:4px dashed var(--ink);border-radius:8px;text-align:center"><span id="f2" class="y">3</span></span><span> ban</span></div>',
          '<p class="mid" id="n1"><span><code class="m">$</code> trước dấu nháy mở: "tờ giấy này có ô trống cần điền". <code class="m">{tenSach}</code>: lấy giá trị từ hộp tenSach.</span></p>',
          '<p class="mid" id="n2"><span>Tên tiếng Anh: <b>string interpolation</b>. Trong ngoặc nhọn viết được cả phép tính: <code class="m">{soBan * 2}</code></span></p>', gap=36)
SPEC = {
    "dir": "bai-2-2-ghep-bien-vao-cau-var-va-const", "script_dir": "Level 02 - Bai hoc 2 - Ghep bien vao cau var va const",
    "lesson": {"label": "Level 2 · Bài 2", "title": "Ghép biến vào câu, var và const", "exercise": "Bài tập 2.3: Thẻ nhân viên",
               "homework": "2.7 var và const · 2.8 Hằng số hình tròn · 2.9 Dự án thư viện · Mốc 1 (bắt buộc)", "next": "Level 3: Toán tử và biểu thức"},
    "rail": ["Mở đầu", "Nhắc lại", "Vấn đề", "Dấu $ và { }", "Đoán", "Giải thích", "Nối bằng +", "var, const", "Lỗi hay gặp", "Làm mẫu", "Bài tập", "Tổng kết"],
    "scenes": [
        {"type": "title", "slug": "mo-dau", "goals": [("In câu có giá trị biến ở giữa", "in cả một câu"), ("Để máy tự đoán kiểu với <code>var</code>", "hai từ khóa"), ("Tạo hằng số với <code>const</code>", "và const")]},
        {"type": "code", "slug": "nhac-lai", "kicker": "Nhắc lại bài trước", "code": ['int soBan = 3;', 'Console.WriteLine(soBan);'], "output": ["3"], "layout": "stack", "labels": False,
         "steps": [{"cue": "tạo hộp", "line": 0}, {"cue": "Console chấm WriteLine", "line": 1}, {"cue": "in ra số 3", "out": 1},
                   {"cue": "còn có nháy kép", "line": -1, "note": 'Có nháy kép <code>"soBan"</code> thì máy in chữ soBan.'},
                   {"cue": "hôm nay mình sẽ", "note": "Hôm nay: <span class='y'>chữ cố định + giá trị biến</span> trong cùng một câu."}]},
        {"type": "slides", "slug": "van-de", "kicker": "Đặt vấn đề · trộn chữ và biến vào một câu", "steps": [{"t": 0.3, "html": VB, "reveal": [("#b1", "nằm trong biến tenSach"), ("#b2", "số 3 nằm trong"), ("#fix", "phần còn lại là")]},
            {"cue": "nếu để tên biến", "html": col(codeb(['Console.WriteLine("Sach: tenSach - con soBan ban");'], "x", 40), '<p class="mid" id="a"><span>✗ Tên biến trong nháy kép: máy in <b>tên biến</b>, không in giá trị.</span></p>',
                 '<p class="mid" id="b"><span>✗ Để ngoài nháy kép: chữ cố định không có chỗ.</span></p>', '<p class="big" id="c"><span class="y">Trộn chữ và biến vào cùng một câu thế nào?</span></p>', gap=44), "reveal": [("#a", "máy sẽ in tên"), ("#b", "nếu để ngoài"), ("#c", "vậy làm sao")]}]},
        {"type": "slides", "slug": "dau-do-la", "kicker": "Dấu $ và ngoặc nhọn", "steps": [{"t": 0.3, "html": MAU, "reveal": [("#c-2", "đặt ký tự"), ("#o1", "tờ giấy mẫu"), ("#o2", "các ô trống"), ("#n1", "dấu đô la nói"), ("#f1", "và tên biến bên trong"), ("#f2", "lấy giá trị từ"), ("#n2", "cách viết này")]}]},
        {"type": "guess", "slug": "doan", "kicker": "Đoán trước", "code": G, "output": [OG], "layout": "stack", "labels": False, "ask": ("In ra câu gì? Ô trống thứ ba có một phép cộng.", "bạn thử đoán")},
        {"type": "code", "slug": "giai-thich", "kicker": "Máy điền từng ô trống, từ trái sang phải", "code": G, "layout": "stack", "labels": False,
         "outs": [[OG], ["An"], ["An nam nay 20"], [OG]],
         "steps": [{"cue": "kết quả là", "out": 1}, {"cue": "gặp ô trống đầu", "line": [0, 2], "ov": 1, "out": 1, "note": "<code>{ten}</code> → An"},
                   {"cue": "ô trống thứ hai", "line": [1, 2], "ov": 2, "out": 1, "note": "<code>{tuoi}</code> → 20"},
                   {"cue": "ô trống thứ ba", "line": 2, "ov": 3, "out": 1, "note": "<code>{tuoi + 1}</code>: tính trước <span class='y'>20 + 1 = 21</span>, rồi mới điền 21"},
                   {"cue": "để ý biến", "line": 1, "note": "Hộp <code>tuoi</code> vẫn là <b>20</b>: phép cộng trong { } chỉ tính ra số để in."}]},
        {"type": "code", "slug": "noi-cong", "kicker": "Cách cũ · nối chuỗi bằng dấu +", "code": ['Console.WriteLine("Sach: " + tenSach + " - con " + soBan + " ban");', P], "output": ["Sach: Clean Code - con 3 ban"], "layout": "stack", "labels": False,
         "steps": [{"cue": "nối chuỗi bằng", "line": 0}, {"cue": "kết quả giống hệt", "out": 1, "line": [0, 1]},
                   {"cue": "rất nhiều dấu nháy", "line": 0, "note": 'Dễ quên khoảng trắng ở hai đầu mỗi đoạn: <code>"Sach:<span class="y">&nbsp;</span>"</code> &nbsp; <code>"<span class="y">&nbsp;</span>- con<span class="y">&nbsp;</span>"</code>'},
                   {"cue": "trong khóa này", "line": 1, "note": "Khóa này ưu tiên cách dùng <code>$</code> vì dễ đọc hơn."}]},
        {"type": "code", "slug": "var-const", "kicker": "Hai từ khóa mới · var và const", "variants": [['var thanhPho = "Ha Noi";', 'var soLuong = 10;'], ['const double Pi = 3.14;', 'Pi = 3;']], "maxfs": 50,
         "steps": [{"cue": "từ khóa var", "note": "<code>var</code>: không ghi kiểu, máy <b>tự đoán</b> từ giá trị ban đầu."}, {"cue": "var thanhPho", "line": 0, "note": 'Giá trị là chữ → <span class="y">string</span>'},
                   {"cue": "var soLuong", "line": 1, "note": 'Giá trị là 10 → <span class="y">int</span>'}, {"cue": "sau khi đoán", "line": -1, "note": "Đoán xong thì kiểu <b>cố định</b>: hộp soLuong chỉ chứa số nguyên."},
                   {"cue": "từ khóa const", "v": 1, "line": 0, "note": "<code>const</code>: đặt giá trị <b>một lần</b>, không đổi được nữa. 🔒"}, {"cue": "nếu sau đó", "line": 1, "note": "Đoán: điều gì xảy ra?"},
                   {"cue": "Rider báo lỗi ngay", "x": True, "note": "✗ Rider báo lỗi, chương trình <b>không chạy</b>."}, {"cue": "dùng const cho", "line": 0, "note": "Dùng cho giá trị không bao giờ thay đổi, để khỏi sửa nhầm."}]},
        {"type": "cards", "slug": "loi", "kicker": "Trước khi làm bài", "heading": "Ba lỗi hay gặp", "cards": [
            {"title": "In ra nguyên chữ {tenSach}", "paper": ["Sach: {tenSach}"], "body": "Thiếu dấu <code>$</code> trước dấu nháy mở.", "cue": "thứ nhất"},
            {"title": "Gạch đỏ khi gán lại hằng số", "code": ["const double Pi = 3.14;", "Pi = 3;"], "body": "Biến <code>const</code> không đổi được; bỏ const nếu cần đổi.", "cue": "thứ hai"},
            {"title": "Câu bị dính chữ khi nối bằng +", "paper": ["Sach:Clean Code- con3ban"], "body": "Thiếu khoảng trắng trong đoạn chữ cố định.", "cue": "thứ ba"}]},
        {"type": "rider", "slug": "lam-mau", "project": "HocCSharp", "variants": [CODE5 := ['int soBan = 3;', 'Console.WriteLine(soBan);'], [''], A, A + [P], A10 + [P], A10 + [P0], A10 + [P], A10 + [P] + CONST + ['Pi = 3;'], A10 + [P] + CONST],
         "runs": [["Sach: Clean Code - con 3 ban"], ["Sach: Clean Code - con 10 ban"], ["Sach: {tenSach} - con {soBan} ban"]],
         "steps": start() + [T(2, "bước hai", 5, "Tạo hai biến tenSach và soBan"), T(3, "bước ba", 14, 'Gõ lệnh in với $ và { }', zoom=(2, 20, 1.3)),
                   {"cue": "Rider gợi ý", "call": "Gõ <code>{</code> rồi vài chữ: Rider gợi ý tên biến", "chold": 4.5}, {"cue": "để ý Rider tô", "box": (2, 25, 34), "call": "Phần trong { } có màu khác: sẽ được thay bằng giá trị", "chold": 5},
                   {"cue": "bước bốn", "label": "Shift + F10, đổi 3 thành 10, chạy lại", "zoom": 0}, run("bấm Shift"), {"cue": "đổi số 3", "v": 4, "box": (1, 12, 14), "hold": 2.5}, run("chạy lại", 1),
                   {"cue": "bước năm", "label": "Cố ý xóa dấu $", "closerun": True, "v": 5, "zoom": (2, 18, 1.4)}, {"cue": "nhưng chạy lên", "zoom": 0, "run": 2, "call": "Không báo lỗi nhưng sai!", "chold": 7},
                   {"cue": "bước sáu", "label": "Gõ lại $, thử const", "v": 6, "run": 1}, T(7, "tạo const", 4, frm=6, closerun=True), {"cue": "Rider gạch đỏ ngay", "err": (4, 0, 2), "call": "Hằng số không gán lại được", "chold": 3}, {"cue": "mình xóa dòng", "v": 8, "fix": True}]},
        {"type": "exercise", "slug": "bai-tap", "kind": "code", "expect": ['string name = "Andrew";', 'int age = 25;', 'long salary = 15000000;'], "expect_cue": "cho sẵn ba biến", "expect_label": "Biến cho sẵn",
         "reqs": [("Dùng cách <code>$\"...\"</code> với ba biến cho sẵn", "bạn dùng cách"), ("In đúng một dòng: <code>Nhan vien Andrew, 25 tuoi, luong 15000000 VND</code>", "in ra đúng một dòng"), ("<code>long</code>: số nguyên chứa được số lớn hơn <code>int</code>, dùng giống int", "có kiểu long")],
         "sol": "bài tập 2.3", "stop_cue": "bạn tạm dừng"},
        {"type": "summary", "slug": "tong-ket", "aw": 520, "rows": [('$"... {bien} ..."', "Điền giá trị biến vào câu", "tóm lại"), ("var", "Máy tự đoán kiểu", "var để máy"), ("const", "Hằng số, không đổi được", "const cho hằng số")],
         "hw": [("Bài tập", "2.3 Thẻ nhân viên", "sau bài tập 2.3", "exercise"), ("Về nhà", "2.7 var và const · 2.8 Hằng số hình tròn · 2.9 Dự án thư viện · Mốc 1 (bắt buộc)", "bạn mở tab", "homework"), ("Bài sau", "Level 3: Toán tử và biểu thức", "hẹn gặp bạn", "next_lesson")]},
    ],
}
