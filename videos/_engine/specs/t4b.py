# Level 4 · Bài 2 — TryParse và định dạng số (t4b)
from helpers import *
H = ['Console.Write("Nhap: ");', 'string input = Console.ReadLine();']
K0, K1 = ['bool ok = int.TryParse(input, int n);'], ['bool ok = int.TryParse(input, out int n);']
P = ['Console.WriteLine($"Chuyen duoc? {ok}");', 'Console.WriteLine($"Gia tri: {n}");']
G = ['double gia = 35000;', 'int soLy = 3;', 'double tong = gia * soLy;', 'Console.WriteLine($"Tong: {tong:N0} VND");']
def lan(x, ok, n, *e):
    return ["Nhap: " + IN(x), "Chuyen duoc? " + ok, "Gia tri: " + n] + list(e)
CAU = '<div class="flex" style="height:100%;gap:60px;align-items:stretch">' + "".join(
    '<div class="card" id="%s" style="flex:1;display:flex;flex-direction:column;gap:30px;padding:40px"><div class="big" style="font-family:var(--mono)"><span>%s</span></div><p class="mid"><span>%s</span></p><div class="mid" id="%s1"><span>Đổi được → đi tiếp ✓</span></div><div class="mid" id="%s2"><span class="%s">%s</span></div></div>' % (i, t, b, i, i, c, d)
    for i, t, b, c, d in [("a", "int.Parse", "Đi qua cầu mà không nhìn", "", "Không đổi được → ngã ✗ (crash)"), ("b", "int.TryParse", "Thử bước trước, rồi báo lại", "y", "Không đổi được → báo false, không ngã")]) + '</div>'
SPEC = {
    "dir": "bai-4-2-tryparse-va-dinh-dang-so", "script_dir": "Level 04 - Bai hoc 2 - TryParse va dinh dang so",
    "lesson": {"label": "Level 4 · Bài 2", "title": "TryParse và định dạng số", "exercise": "Bài tập 4.4: Quan sát TryParse", "homework": "4.3 Hóa đơn cà phê (bắt buộc) · 4.4 · 4.6 Bảng điểm căn lề", "next": "Level 5: Rẽ nhánh với if và else"},
    "rail": ["Mở đầu", "Nhắc lại", "Vấn đề", "TryParse", "Đoán", "Giải thích", "Định dạng số", "Thử đổi", "Lỗi hay gặp", "Làm mẫu", "Bài tập", "Tổng kết"],
    "scenes": [
        {"type": "title", "slug": "mo-dau", "goals": [("Đổi chữ sang số mà không crash", "hôm nay mình học"), ("In số có phân cách hàng nghìn, số lẻ", "có dấu phân cách"), ("In bảng căn lề thẳng cột", "và căn lề")]},
        {"type": "code", "slug": "nhac-lai", "kicker": "Nhắc lại bài trước", "code": ['int tuoi = int.Parse(Console.ReadLine());'], "output": ["Nhap tuoi: " + IN("hai muoi"), "Unhandled exception. System.FormatException: ..."], "layout": "stack", "labels": False,
         "steps": [{"cue": "đổi chuỗi", "line": 0, "note": '<code>"25"</code> → 25 ✓'}, {"cue": "nhưng khi người", "out": 1, "note": ""}, {"cue": "và chương trình dừng", "out": 2, "x": True}, {"cue": "người dùng thật", "note": "Người dùng có thể gõ <b>bất cứ thứ gì</b>: cần một cách <span class='y'>an toàn hơn</span>."}]},
        {"type": "slides", "slug": "van-de", "kicker": "Parse và TryParse", "steps": [{"t": 0.3, "html": CAU, "reveal": [("#a1", "cầu tốt thì"), ("#a2", "cầu gãy thì"), ("#b", "mình cần một người"), ("#b1", "qua được"), ("#b2", "không qua được")]}]},
        {"type": "code", "slug": "tryparse", "kicker": "int.TryParse hoạt động thế nào", "code": ['bool ok1 = int.TryParse("12", out int a);', 'Console.WriteLine($"{ok1} {a}");', 'bool ok2 = int.TryParse("abc", out int b);', 'Console.WriteLine($"{ok2} {b}");'], "output": ["True 12", "False 0"], "split": 0.72, "labels": False,
         "steps": [{"cue": "thứ nhất là chuỗi", "line": 0, "note": '1. Chuỗi cần đổi: <code>"12"</code>'}, {"cue": "thứ hai là chữ", "note": "2. <code>out int a</code>: <span class='y'>đầu ra</span>, con số đổi được cất vào đây"}, {"cue": "và bản thân", "note": "Trả về <code>bool</code>: <b>true</b> nếu đổi được, <b>false</b> nếu không"},
                   {"cue": "ở ví dụ đầu", "line": [0, 1], "out": 1, "note": "Đổi được: ok1 = True, a = 12"}, {"cue": "ở ví dụ thứ hai", "line": [2, 3], "out": 2, "note": "Không đổi được: ok2 = False, b = 0"}, {"cue": "quan trọng nhất", "line": -1, "note": "Cả hai trường hợp chương trình đều <span class='y'>chạy tiếp, không crash</span>."}]},
        {"type": "guess", "slug": "doan", "kicker": "Đoán trước", "code": ['bool ok = int.TryParse("7.5", out int n);', 'Console.WriteLine($"{ok} {n}");'], "output": ["False 0"], "split": 0.7, "labels": False, "ask": ("True hay False? Và n bằng bao nhiêu?", "bạn thử đoán")},
        {"type": "code", "slug": "giai-thich", "kicker": "Giải thích", "variants": [['bool ok = int.TryParse("7.5", out int n);', 'Console.WriteLine($"{ok} {n}");'], ['bool ok = double.TryParse(chuoi, out double x);']], "output": ["False 0"], "split": 0.72, "labels": False,
         "steps": [{"cue": "kết quả là", "out": 1}, {"cue": "vì int", "line": 0, "note": "<code>int.TryParse</code> chỉ nhận <span class='y'>số nguyên</span>; 7.5 có phần lẻ."}, {"cue": "nếu bạn muốn", "v": 1, "line": 0, "note": "Số có phần lẻ: <code>double.TryParse</code> với <code>out double</code>"},
                   {"cue": "có một chi tiết", "note": "Máy đặt vùng Việt Nam: khi chạy thì gõ <span class='y'>7,5</span>. Trong code vẫn viết <code>7.5</code>."}, {"cue": "ở level 5", "line": -1, "note": "Level 5: dùng True/False này để chương trình <b>tự quyết định</b>."}]},
        {"type": "code", "slug": "dinh-dang", "kicker": "Định dạng số khi in", "code": ['double p = 1234567.891;', 'Console.WriteLine($"{p:F2}");', 'Console.WriteLine($"{p:N0}");', 'Console.WriteLine($"{0.256:P1}");', 'Console.WriteLine($"[{42,5}]");', 'Console.WriteLine($"[{42,-5}]");'], "output": ["1234567.89", "1,234,568", "25.6%", "[   42]", "[42   ]"], "split": 0.62, "labels": False,
         "steps": [{"cue": "sau tên biến", "note": "<code>{tên_biến<span class='y'>:mã</span>}</code>"}, {"cue": "F2 nghĩa là", "line": 1, "out": 1, "note": "<code>F2</code>: đúng 2 chữ số lẻ, có làm tròn"}, {"cue": "N0 nghĩa là", "line": 2, "out": 2, "note": "<code>N0</code>: phân cách hàng nghìn, không chữ số lẻ"}, {"cue": "P1 là", "line": 3, "out": 3, "note": "<code>P1</code>: phần trăm, 1 chữ số lẻ"},
                   {"cue": "số 42", "line": 4, "out": 4, "note": "<code>,5</code>: ô rộng 5 ký tự, <b>căn phải</b>"}, {"cue": "phẩy âm 5", "line": 5, "out": 5, "note": "<code>,-5</code>: <b>căn trái</b>, khoảng trắng phía sau"}, {"cue": "lưu ý máy đặt", "line": -1, "note": "Vùng Việt Nam in <b>1.234.568</b> và <b>25,6%</b>: cả hai đều đúng."}]},
        {"type": "code", "slug": "thu-doi", "kicker": "Thử thay đổi · tổng tiền hóa đơn", "variants": [['double tong = 105000;', 'Console.WriteLine($"Tong tien: {tong:N0} VND");'], ['double tong = 105000;', 'Console.WriteLine($"Tong tien: {tong:F2} VND");']], "outs": [["Tong tien: 105,000 VND"], ["Tong tien: 105000.00 VND"]], "layout": "stack", "labels": False,
         "steps": [{"cue": "với định dạng", "line": 1}, {"cue": "bạn đoán kết quả", "note": "Đoán: kết quả trông thế nào?"}, {"cue": "tổng tiền 105", "out": 1, "note": ""}, {"cue": "giờ đổi", "v": 1, "line": 1}, {"cue": "kết quả có thêm", "ov": 1, "out": 1}, {"cue": "với tiền việt", "note": "Tiền Việt Nam: <span class='y'>N0</span> thường phù hợp nhất."}]},
        {"type": "cards", "slug": "loi", "kicker": "Trước khi làm bài", "heading": "Ba lỗi hay gặp", "cards": [
            {"title": "Gạch đỏ ở TryParse", "code": ["int.TryParse(s, int n)"], "body": "Thiếu chữ <code>out</code> trước biến.", "cue": "thứ nhất"},
            {"title": "TryParse luôn False với số lẻ", "code": ['int.TryParse("7.5", …)'], "body": "Chỉ nhận số nguyên → dùng <code>double.TryParse</code>.", "cue": "thứ hai"},
            {"title": "Định dạng không có tác dụng", "paper": ["{tong:N0}"], "body": "Thiếu dấu <code>$</code>, hoặc thiếu dấu <code>:</code> trước mã.", "cue": "thứ ba"}]},
        {"type": "rider", "slug": "lam-mau", "project": "HocCSharp", "variants": [['int x = 10;', 'Console.WriteLine(x);'], [''], H, H + K0, H + K1, H + K1 + P, H + K1 + P + G],
         "runs": [lan("12", "True", "12"), lan("abc", "False", "0"), lan("12", "True", "12", "Tong: 105,000 VND")],
         "steps": start() + [T(2, "bước hai", 5, "Hỏi và cất vào biến input"), T(3, "bước ba", 5, "Cố ý quên chữ out"), {"cue": "Rider gạch đỏ ngay", "err": (2, 30, 35)}, {"cue": "thêm chữ out", "v": 4, "fix": True, "box": (2, 30, 33), "hold": 2.5},
                   T(5, "bước bốn", 5, "In ok và n, chạy hai lần"), run("chạy gõ 12"), {"cue": "lần này gõ", "run": 1, "call": "Không crash như khi dùng Parse", "chold": 7}, T(6, "bước năm", 11, "In tổng tiền với N0", closerun=True), {"cue": "bước sáu", "label": "Chạy: có dấu phân cách hàng nghìn", "run": 2},
                   {"cue": "máy của bạn có thể", "call": "Vùng Việt Nam: <b>105.000</b> VND, cũng đúng", "chold": 6}]},
        {"type": "exercise", "slug": "bai-tap", "expect": ["Nhap: " + IN("abc"), "Chuyen duoc? False", "Gia tri: 0"], "expect_cue": "theo đúng mẫu", "reqs": [("Nhập một chuỗi bất kỳ", "bạn nhập"), ("Dùng <code>int.TryParse</code> thử đổi sang số, in theo mẫu", "thử đổi sang số"), ("Chạy hai lần: gõ <code>12</code>, rồi gõ <code>abc</code>, và so sánh", "chạy hai lần")],
         "sol": "bài 4.4 (bài về nhà: xem lời giải tính 0 điểm)", "stop_cue": "bạn tạm dừng"},
        {"type": "summary", "slug": "tong-ket", "aw": 620, "rows": [("int.TryParse(s, out int n)", "Trả về true/false, <b>không crash</b>", "tóm lại"), ("{x:F2}  {x:N0}  {x:P1}", "2 số lẻ · phân cách nghìn · phần trăm", "khi in"), ("{x,5}  {x,-5}", "căn phải · căn trái", "còn phẩy 5")],
         "hw": [("Về nhà", "4.3 Hóa đơn cà phê (bắt buộc) · 4.4 · 4.6 Bảng điểm căn lề", "bạn mở tab", "homework"), ("Bài sau", "Level 5: Rẽ nhánh với if và else", "hẹn gặp bạn", "next_lesson")]},
    ],
}
