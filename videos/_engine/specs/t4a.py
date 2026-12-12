# Level 4 · Bài 1 — Console.ReadLine và Parse (t4a)
from helpers import *
TEN = ['Console.Write("Nhap ten: ");', 'string name = Console.ReadLine();']
TUOI = ['Console.Write("Nhap tuoi: ");']
SAI = ['int age = Console.ReadLine();']
DUNG = ['int age = int.Parse(Console.ReadLine());']
IN_ = ['Console.WriteLine($"Chao {name}, nam sau ban {age + 1} tuoi");']
VD = col(term(["Nhap tuoi: " + IN("25") ], "t", 60, True).replace(esc(IN("25")), '<span id="g" style="color:#2e9e4f">25 ⏎</span>'),
         '<div class="flex" style="gap:50px">' + card("1 · Lấy những gì người dùng gõ", "", "a", "flex:1") + card("2 · Biến thứ lấy được thành con số", "để cộng trừ", "b", "flex:1") + '</div>', gap=70, style="padding-top:60px")
SPEC = {
    "dir": "bai-4-1-console-readline-va-parse", "script_dir": "Level 04 - Bai hoc 1 - Console.ReadLine va Parse",
    "lesson": {"label": "Level 4 · Bài 1", "title": "Console.ReadLine và Parse", "exercise": "Bài tập 4.1: Chào hỏi", "homework": "4.2 Tính tuổi · 4.5 (int) hay Convert?", "next": "TryParse và định dạng số"},
    "rail": ["Mở đầu", "Nhắc lại", "Vấn đề", "ReadLine", "Đoán", "Parse", "Ép kiểu", "Thử đổi", "Lỗi hay gặp", "Làm mẫu", "Bài tập", "Tổng kết"],
    "scenes": [
        {"type": "title", "slug": "mo-dau", "goals": [("Cho người dùng gõ dữ liệu vào", "biết lắng nghe"), ("Đổi chữ thành số để tính", "chương trình nhận được"), ("Đổi qua lại giữa các kiểu", "xử lý tiếp")]},
        {"type": "code", "slug": "nhac-lai", "kicker": "Nhắc lại Level 3", "code": ['int tuoi = 25;', 'Console.WriteLine($"Nam sau ban {tuoi + 1} tuoi");'], "output": ["Nam sau ban 26 tuoi"], "layout": "stack", "labels": False,
         "steps": [{"cue": "như tuổi bằng 25", "line": 0, "out": 1}, {"cue": "muốn tính cho", "note": "Tính cho người khác: phải <b>sửa code</b> và chạy lại."}, {"cue": "một chương trình thật", "line": -1, "note": "Chương trình thật: <span class='y'>hỏi người dùng</span>, rồi tính theo câu trả lời."}]},
        {"type": "slides", "slug": "van-de", "kicker": "Đặt vấn đề", "steps": [{"t": 0.3, "html": VD, "reveal": [("#g", "gõ một con số"), ("#a", "một là"), ("#b", "hai là")]}]},
        {"type": "code", "slug": "readline", "kicker": "Console.ReadLine luôn trả về chữ", "code": TEN + ['Console.WriteLine($"Chao {name}");'], "outs": [["Nhap ten: _"], ["Nhap ten: " + IN("Andrew"), "Chao Andrew"]], "layout": "stack", "labels": False,
         "steps": [{"cue": "lệnh để lấy", "line": 1}, {"cue": "chương trình dừng lại", "out": 1, "note": "Chương trình <span class='y'>dừng lại và chờ</span>."}, {"cue": "đến khi bấm Enter", "ov": 1, "out": 1, "note": "Bấm Enter: cả dòng vừa gõ được trả về, cất vào <code>name</code>."},
                   {"cue": "để dùng tiếp", "line": 2, "out": 2}, {"cue": "để ý dòng đầu", "line": 0, "note": "<code>Write</code>, không phải WriteLine: câu hỏi và chỗ gõ <b>cùng một dòng</b>."},
                   {"cue": "và đây là điểm", "line": 1, "note": "<code>ReadLine()</code> → <span class='y'>luôn là string</span>"}, {"cue": "kể cả khi", "note": 'Gõ 25 → nhận <code>"25"</code>: hai ký tự 2 và 5, <b>không phải</b> con số 25.'}]},
        {"type": "guess", "slug": "doan", "kicker": "Đoán trước", "code": ['string s = "25";', 'Console.WriteLine(s + 1);'], "output": ["251"], "labels": False, "ask": ("In ra 26, hay cái gì khác?", "bạn thử đoán")},
        {"type": "code", "slug": "parse", "kicker": "Chữ cộng số, và cách đổi sang số", "variants": [['string s = "25";', 'Console.WriteLine(s + 1);'], TUOI + DUNG + ['Console.WriteLine($"Nam sau ban {age + 1} tuoi");']], "outs": [["251"], ["Nhap tuoi: " + IN("25"), "Nam sau ban 26 tuoi"]], "layout": "stack", "labels": False,
         "steps": [{"cue": "máy in ra 251", "line": 1, "out": 1}, {"cue": "phép nối chữ", "note": '<code>"25"</code> + <code>1</code> → nối thành <span class="y">"251"</span>'}, {"cue": "đổi chữ thành số", "line": -1, "note": '<code>int.Parse("25")</code> → con số <span class="y">25</span>'},
                   {"cue": "trong đoạn code", "v": 1, "ov": 1, "line": 1, "note": "Hai lệnh lồng nhau: <code>ReadLine()</code> nằm trong ngoặc của <code>int.Parse( )</code>"}, {"cue": "chờ người dùng gõ", "out": 1, "note": "1. Lệnh <b>bên trong</b> chạy trước: lấy chuỗi"}, {"cue": "sau đó int", "note": "2. <code>int.Parse</code> đổi thành số, cất vào <code>age</code>"},
                   {"cue": "bây giờ age", "line": 2, "out": 2, "note": "<code>age + 1</code> là phép cộng số thật sự."}, {"cue": "với số có phần lẻ", "line": -1, "note": "Số có phần lẻ: <code>double.Parse( )</code>"}]},
        {"type": "code", "slug": "ep-kieu", "kicker": "Ép kiểu, Convert và ToString", "code": ['double d = 9.8;', 'int i = (int)d;', 'int j = Convert.ToInt32(d);', 'string s = i.ToString();'], "output": ["d = 9.8", "i = 9", "j = 10", 's = "9"'], "outtitle": "Trong hộp", "labels": False, "split": 0.62,
         "steps": [{"cue": "từ double sang int", "line": 0, "out": 1}, {"cue": "cách thứ nhất", "line": 1, "note": "<code>(int)</code>: <span class='y'>cắt bỏ phần lẻ</span>"}, {"cue": "thành 9", "out": 2}, {"cue": "cách thứ hai", "line": 2, "note": "<code>Convert.ToInt32</code>: <span class='y'>làm tròn</span>"}, {"cue": "thành 10", "out": 3}, {"cue": "chiều ngược lại", "line": 3, "note": "<code>.ToString()</code>: số → chữ"}, {"cue": "trả về chuỗi", "out": 4}]},
        {"type": "code", "slug": "thu-doi", "kicker": "Thử chạy hai lần", "code": TUOI + DUNG + ['Console.WriteLine($"Nam sau ban {age + 1} tuoi");'], "outs": [["Nhap tuoi: " + IN("25"), "Nam sau ban 26 tuoi"], ["Nhap tuoi: " + IN("hai muoi"), "Unhandled exception. System.FormatException"]], "layout": "stack", "labels": False,
         "steps": [{"cue": "lần đầu gõ 25", "out": 1, "note": "Lần 1: gõ 25"}, {"cue": "chương trình in", "out": 2}, {"cue": "lần thứ hai", "ov": 1, "out": 1, "note": "Lần 2: gõ chữ “hai muoi”. Đoán: chuyện gì xảy ra?"}, {"cue": "chương trình dừng hẳn", "out": 2, "x": True, "line": 1, "note": "✗ <code>int.Parse</code> không đổi được → chương trình dừng hẳn."}, {"cue": "hiện tượng", "note": "Dừng giữa chừng vì lỗi = <span class='y'>crash</span>. Bài sau: chống crash bằng <code>TryParse</code>."}]},
        {"type": "cards", "slug": "loi", "kicker": "Trước khi làm bài", "heading": "Ba lỗi hay gặp", "cards": [
            {"title": "25 + 1 ra 251", "paper": ["251"], "body": "Quên Parse: máy đang nối chữ.", "cue": "thứ nhất"},
            {"title": "Không gán string vào int", "code": ["int age =", "    Console.ReadLine();"], "body": "Bọc ReadLine trong <code>int.Parse( )</code>.", "cue": "thứ hai"},
            {"title": "Dừng, báo FormatException", "paper": ["FormatException"], "body": "Người dùng gõ không phải số. Bài sau xử lý bằng <code>TryParse</code>.", "cue": "thứ ba"}]},
        {"type": "rider", "slug": "lam-mau", "project": "HocCSharp", "variants": [['int x = 10;', 'Console.WriteLine(x);'], [''], TEN, TEN + TUOI + SAI, TEN + TUOI + DUNG, TEN + TUOI + DUNG + IN_],
         "runs": [["Nhap ten: _"], ["Nhap ten: " + IN("Andrew"), "Nhap tuoi: _"], ["Nhap ten: " + IN("Andrew"), "Nhap tuoi: " + IN("25")], ["Nhap ten: " + IN("Andrew"), "Nhap tuoi: " + IN("25"), "Chao Andrew, nam sau ban 26 tuoi"]],
         "steps": start() + [T(2, "bước hai", 9, "Hỏi tên và lấy tên bằng ReadLine"), T(3, "bước ba", 7, "Hỏi tuổi, cố ý quên int.Parse"), {"cue": "Rider gạch đỏ ngay", "err": (3, 10, 28)}, {"cue": "rê chuột vào", "mouse": (3, 14), "call": "Không thể chuyển <code>string</code> sang <code>int</code>", "chold": 4},
                   {"cue": "bước bốn", "label": "Bọc ReadLine trong int.Parse( )", "v": 4, "fix": True, "box": (3, 10, 39), "hold": 9}, {"cue": "để ý số dấu ngoặc", "call": "Ngoặc của Parse mở trước, <b>đóng sau cùng</b>", "chold": 5}, T(5, "rồi viết lệnh in", 4),
                   {"cue": "bước năm", "label": "Shift + F10 và trả lời trong khung Run"}, run("bấm Shift"), {"cue": "gõ tên của mình", "run": 1}, {"cue": "bạn gõ 25", "run": 2}, {"cue": "bước sáu", "label": "Chương trình trả lời theo người dùng", "run": 3, "zoom": ("run", 1.3)}]},
        {"type": "exercise", "slug": "bai-tap", "expect": ["Ten ban la gi? " + IN("Andrew"), "Xin chao, Andrew!"], "expect_cue": "khi chạy thử", "expect_label": "Kết quả mẫu (màu xanh: người dùng gõ)",
         "reqs": [('Dòng có sẵn: <code>Console.Write("Ten ban la gi? ");</code>', "dashboard cho sẵn"), ("Lấy tên người dùng gõ vào", "bạn viết tiếp"), ("In <code>Xin chao, &lt;ten&gt;!</code>", "rồi in ra")], "sol": "bài tập 4.1", "stop_cue": "bạn tạm dừng"},
        {"type": "summary", "slug": "tong-ket", "aw": 560, "rows": [("Console.ReadLine()", "Chờ người dùng gõ, <b>luôn trả về string</b>", "tóm lại"), ("int.Parse double.Parse", "Chữ → số", "muốn tính toán"), ("(int) · Convert.ToInt32", "Cắt phần lẻ · làm tròn", "ép kiểu int"), ("ToString()", "Số → chữ", "và ToString")],
         "hw": [("Bài tập", "4.1 Chào hỏi", "sau bài tập 4.1", "exercise"), ("Về nhà", "4.2 Tính tuổi · 4.5 (int) hay Convert?", "bạn làm bài về nhà", "homework"), ("Bài sau", "TryParse và định dạng số", "hẹn gặp bạn", "next_lesson")]},
    ],
}
