# Level 2 · Bài 1 — Biến — chiếc hộp có tên (t2a)
CODE5 = ['int soBan = 3;', 'Console.WriteLine(soBan);', 'soBan = 5;', 'Console.WriteLine(soBan);']
FIVE = ['Console.WriteLine("Con lai: 3 ban");', 'Console.WriteLine("Kho A: 3");', 'Console.WriteLine("Bao cao: 3 ban");', 'Console.WriteLine("Tong: 3");', 'Console.WriteLine("Con 3 cuon");']
ONE = ['int soBan = 3;   // chi sua o day'] + ['Console.WriteLine(soBan);'] * 5

BOX = ('<div class="flex" style="height:100%;gap:90px">'
       '<div style="position:relative;width:420px;height:440px;flex:none">'
       '<div style="position:absolute;left:0;right:0;top:76px;bottom:0;background:#f5d98b;border:4px solid var(--ink);border-radius:0 0 16px 16px;box-shadow:12px 12px 0 var(--ink)"></div>'
       '<div id="lid" style="position:absolute;left:-20px;right:-20px;top:0;height:80px;background:var(--accent);border:4px solid var(--ink);border-radius:12px;display:flex;align-items:center;justify-content:center;font:700 44px var(--mono)"><span>int</span></div>'
       '<div id="val" style="position:absolute;left:0;right:0;top:140px;text-align:center;font:700 140px var(--mono)"><span>3</span></div>'
       '<div id="lbl" style="position:absolute;left:60px;right:60px;bottom:30px;background:#fff;border:3px solid var(--ink);border-radius:8px;text-align:center;font:700 40px var(--mono)"><span>soBan</span></div></div>'
       '<div class="col" style="gap:34px">'
       '<div id="syn" class="term" style="font-size:44px;background:var(--paper);color:var(--ink)"><span>kieu  ten  =  gia_tri ;</span></div>'
       '<div id="ex" class="term" style="font-size:60px;background:var(--ide-bg)"><span style="color:#cf8e6d">int</span><span style="color:#fff"> soBan = </span><span style="color:#2aacb8">3</span><span style="color:#fff">;</span></div>'
       '<p class="mid" id="eq"><span><b>=</b> nghĩa là <span class="y">cất vào</span>, không phải "bằng nhau" như toán.</span></p></div></div>')

def trow(i, k, what, ex):
    return ('<div class="flex" id="r%d" style="gap:30px;padding:8px 24px;border:3px solid var(--ink);border-radius:12px;background:var(--paper)">'
            '<span style="width:190px;font:700 36px var(--mono)"><span class="y">%s</span></span><span class="mid" style="width:560px;font-size:32px">%s</span><span style="font:500 28px var(--mono)">%s</span></div>') % (i, k, what, ex)

TYPES = ('<div class="col" style="gap:12px">' + trow(0, "int", "số nguyên", "int tuoi = 25;") + trow(1, "double", "số có phần lẻ", "double gia = 19.5;") +
         trow(2, "string", "chữ, trong nháy kép", 'string ten = "An";') + trow(3, "bool", "đúng / sai", "bool daXong = true;") +
         trow(4, "char", "một ký tự, nháy đơn", "char hang = 'A';") + trow(5, "decimal", "tiền, cần chính xác", "decimal tien = 9.99m;") +
         '<div id="chip" class="card mid" style="align-self:flex-start;margin-top:8px;background:var(--accent)"><span>Hôm nay dùng nhiều nhất: <b>int · double · string</b></span></div></div>')

R1, R2 = "Sau dong 1:  a = 2   b = -", "Sau dong 2:  a = 2   b = 2"

SPEC = {
    "dir": "bai-2-1-bien-chiec-hop-co-ten",
    "script_dir": "Level 02 - Bai hoc 1 - Bien chiec hop co ten",
    "lesson": {"label": "Level 2 · Bài 1", "title": "Biến — chiếc hộp có tên", "exercise": "Bài tập 2.1 và 2.2",
               "homework": "2.4 Chọn kiểu · 2.5 Hoán đổi · 2.6 Sửa lỗi sai kiểu", "next": "Ghép biến vào câu: var và const"},
    "rail": ["Mở đầu", "Nhắc lại", "Vấn đề", "Biến", "Đoán", "Từng dòng", "Nháy kép", "Theo dõi", "Lỗi hay gặp", "Làm mẫu", "Bài tập", "Tổng kết"],
    "scenes": [
        {"type": "title", "slug": "mo-dau", "goals": [("Tạo biến để lưu dữ liệu", "biết ghi nhớ dữ liệu"), ("Chọn đúng kiểu dữ liệu", "khái niệm quan trọng"),
                                                      ("Đổi giá trị và in biến ra", "trong lập trình biến")]},
        {"type": "code", "slug": "nhac-lai", "kicker": "Nhắc lại Level 1", "code": ['Console.WriteLine("So ban con: 3");'], "output": ["So ban con: 3"], "layout": "stack",
         "steps": [{"cue": "bạn viết thẳng", "out": "all"},
                   {"cue": "cách này chạy được", "note": "Chạy được, nhưng số <code>3</code> bị <span class='hl'>đóng đinh</span> trong code."}]},
        {"type": "code", "slug": "van-de", "kicker": "Đặt vấn đề · số sách in ở năm chỗ", "variants": [FIVE, ONE], "layout": "stack",
         "steps": [{"cue": "bạn phải tìm", "line": [0, 1, 2, 3, 4], "note": "Số sách đổi 3 → 2: phải sửa <b>đủ 5 chỗ</b>, sót một là in sai.", "x": True},
                   {"cue": "sẽ tiện hơn", "v": 1, "line": -1, "note": "Cất số vào <b>một chỗ có tên</b> (<code>soBan</code>), mọi nơi gọi tên đó."},
                   {"cue": "muốn đổi bạn", "line": 0, "note": "Muốn đổi: sửa <span class='hl'>đúng một chỗ</span>."}]},
        {"type": "slides", "slug": "bien", "kicker": "Biến = chiếc hộp có tên", "steps": [
            {"t": 0.3, "html": BOX, "reveal": [("#syn", "ba thứ theo"), ("#ex", "ví dụ in số bản"), ("#lid", "chữ in là kiểu"), ("#lbl", "là tên hộp"),
                                               ("#eq", "dấu bằng nghĩa là"), ("#val", "và số 3 là")]},
            {"cue": "mỗi loại dữ liệu", "html": TYPES, "reveal": [("#r0", "in cho số nguyên"), ("#r1", "đấp bồ cho số"), ("#r2", "x trinh cho chữ"), ("#r3", "bun chỉ có"),
                                                                  ("#r4", "cha cho đúng"), ("#r5", "còn đê xi mồ"), ("#chip", "hôm nay mình dùng")]}]},
        {"type": "guess", "slug": "doan", "kicker": "Đoán trước", "code": CODE5, "output": ["3", "5"], "split": 0.6,
         "ask": ("In ra hai số nào? Để ý dòng 3 không có <code>int</code>.", "bạn thử đoán")},
        {"type": "code", "slug": "tung-dong", "kicker": "Giải thích từng dòng", "code": CODE5, "output": ["3", "5"], "split": 0.6,
         "steps": [{"cue": "dòng một tạo", "line": 0, "note": "Tạo hộp <code>soBan</code> kiểu <code>int</code>, cất <b>3</b> vào."},
                   {"cue": "dòng hai in biến", "line": 1, "out": 1, "note": "Trong ngoặc là <b>tên biến</b>, không nháy kép → máy mở hộp, in 3."},
                   {"cue": "dòng ba không có", "line": 2, "note": "Không viết lại <code>int</code>: hộp đã có. Lấy 3 ra, cất <b>5</b> vào."},
                   {"cue": "mỗi hộp chỉ chứa", "note": "Mỗi hộp chỉ chứa <span class='hl'>một giá trị</span> tại một thời điểm."},
                   {"cue": "dòng bốn in", "line": 3, "out": 2, "note": "Lúc này trong hộp là 5."}]},
        {"type": "code", "slug": "nhay-kep", "kicker": "Có nháy kép hay không · cách đặt tên", "code": ['Console.WriteLine(soBan);    // in 5', 'Console.WriteLine("soBan");  // in chu soBan'],
         "output": ["5", "soBan"], "layout": "stack",
         "steps": [{"cue": "không có nháy kép máy", "line": 0, "out": 1}, {"cue": "có nháy kép máy hiểu đó", "line": 1, "out": 2},
                   {"cue": "về cách đặt tên", "line": -1, "note": "✓ <code>soBan</code> <code>tenSach</code> &nbsp; ✗ <code>so ban</code> <code>2ban</code> <code>sốBản</code>"},
                   {"cue": "không dấu tiếng việt", "note": "Viết liền, chữ đầu thường; không dấu, không cách, <b>không bắt đầu bằng số</b>."},
                   {"cue": "tên nên nói rõ", "note": "Tên nói rõ hộp chứa gì, đọc lại hiểu ngay."}]},
        {"type": "code", "slug": "theo-doi", "kicker": "Theo dõi giá trị bằng bảng", "code": ['int a = 2;', 'int b = a;', 'a = 7;'],
         "outs": [[R1, R2, "Sau dong 3:  a = 7   b = ?"], [R1, R2, "Sau dong 3:  a = 7   b = 2"]], "outtitle": "Bảng theo dõi", "labels": False, "split": 0.4, "outfs": 34,
         "steps": [{"cue": "sau dòng một", "line": 0, "out": 1}, {"cue": "sau dòng hai", "line": 1, "out": 2, "note": "<code>b = a</code>: máy <b>chép</b> giá trị hiện tại của a (2) vào b."},
                   {"cue": "sau dòng ba", "line": 2, "out": 3}, {"cue": "bạn đoán b", "note": "Đoán: b bằng bao nhiêu?"},
                   {"cue": "b vẫn là 2", "ov": 1, "out": "all", "line": -1, "note": "b vẫn là 2: dòng 2 chỉ chép giá trị <b>lúc đó</b>."},
                   {"cue": "hai hộp là", "note": "Hai hộp riêng biệt: đổi a <span class='hl'>không làm b đổi theo</span>."}]},
        {"type": "cards", "slug": "loi", "kicker": "Trước khi làm bài", "heading": "Ba lỗi hay gặp", "cards": [
            {"title": "In ra tên biến thay vì giá trị", "code": ['Console.WriteLine("soBan");'], "body": "Bỏ nháy kép quanh tên biến.", "cue": "thứ nhất"},
            {"title": "int x = 2.5; báo lỗi", "code": ['int x = 2.5;'], "body": "Số có phần lẻ dùng <code>double</code>.", "cue": "thứ hai"},
            {"title": "Máy in 1,72 thay vì 1.72", "paper": ["1,72"], "body": "Do vùng Việt Nam của Windows, không phải lỗi. Trong code vẫn viết <code>1.72</code>.", "cue": "thứ ba"}]},
        {"type": "rider", "slug": "lam-mau", "project": "HocCSharp",
         "variants": [['Console.WriteLine("Mot");', 'Console.WriteLine("Hai");'], [''], CODE5[:2], CODE5, CODE5 + ['Console.WriteLine("soBan");'],
                      CODE5 + ['Console.WriteLine("soBan");', 'int x = 2.5;'], CODE5 + ['Console.WriteLine("soBan");', 'double x = 2.5;', 'Console.WriteLine(x);']],
         "runs": [["3", "5", "soBan"], ["3", "5", "soBan", "2.5"]],
         "steps": [{"cue": "bước một", "label": "Mở Program.cs, Ctrl + A, Delete", "mouse": "tree", "select_file": 0},
                   {"cue": "con trôn cộng a", "keys": (["Ctrl", "A"], "Chọn hết"), "khold": 2},
                   {"cue": "để xóa code cũ", "keys": (["Delete"], "Xóa"), "v": 1, "khold": 2},
                   {"cue": "bước hai", "label": "int soBan = 3; rồi in soBan", "v": 2, "type": True, "from_v": 1, "span": 8, "zoom": (1, 18, 1.5)},
                   {"cue": "gợi ý ngay", "call": "Gõ <code>so</code> → Rider gợi ý tên <b>soBan</b> → Enter", "chold": 4},
                   {"cue": "bước ba", "label": "soBan = 5; và in soBan lần nữa", "zoom": 0, "v": 3, "type": True, "from_v": 2, "span": 4},
                   {"cue": "bước bốn", "label": "Thêm dòng in \"soBan\", Shift + F10", "v": 4, "type": True, "from_v": 3, "span": 2.5},
                   {"cue": "bấm síp cộng", "keys": (["Shift", "F10"], "Chạy"), "run": 0},
                   {"cue": "bước năm", "label": "Cố ý gõ int x = 2.5;", "closerun": True, "v": 5, "type": True, "from_v": 4, "span": 1.5, "zoom": (5, 8, 1.6)},
                   {"cue": "gạch đỏ ngay", "err": (5, 8, 11)},
                   {"cue": "rê chuột vào", "mouse": (5, 9), "call": "Không thể chuyển <code>double</code> sang <code>int</code>: số có phần lẻ không vào hộp số nguyên", "chold": 5},
                   {"cue": "bước sáu", "label": "Đổi int thành double, in x, chạy lại", "v": 6, "type": True, "from_v": 5, "span": 3, "fix": True},
                   {"cue": "chạy lại thấy", "zoom": 0, "run": 1}]},
        {"type": "exercise", "slug": "bai-tap", "expect": ["Andrew", "25", "1.72"], "expect_cue": "bài tập 2.1", "expect_label": "Kết quả mẫu bài 2.1", "rf": 30,
         "reqs": [("Bài 2.1 · biến <code>name</code> (string), <code>age</code> (int), <code>height</code> (double); in mỗi biến một dòng", "bài tập 2.1"),
                  ("Bài 2.2 · kẻ bảng theo dõi: <code>int x = 4; int y = x; x = 10; y = y + 1;</code>", "bài tập 2.2"),
                  ("Cuối cùng x và y bằng bao nhiêu?", "cho biết cuối cùng")],
         "sol": "từng bài tập", "stop_cue": "bạn tạm dừng"},
        {"type": "summary", "slug": "tong-ket", "aw": 420,
         "rows": [("kieu ten = gt;", "Biến = <b>hộp có tên</b>", "tóm lại"), ("ten = moi;", "Gán lại: <b>không viết lại kiểu</b>", "muốn đổi giá trị"),
                  ("WriteLine(ten)", "In biến: <b>không có nháy kép</b>", "và in biến")],
         "hw": [("Bài tập", "2.1 Hộp chứa thông tin · 2.2 Đọc code: giá trị cuối cùng", "sau hai bài tập", "exercise"),
                ("Về nhà", "2.4 Chọn kiểu · 2.5 Hoán đổi · 2.6 Sửa lỗi sai kiểu", "bạn mở tab", "homework"),
                ("Bài sau", "Ghép biến vào câu: var và const", "hẹn gặp bạn", "next_lesson")]},
    ],
}
