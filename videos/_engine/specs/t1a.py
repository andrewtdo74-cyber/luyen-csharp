# Level 1 · Bài 1 — Console.WriteLine — in một dòng (t1a)
CODE4 = ['Console.WriteLine("Mot");', 'Console.WriteLine("Hai");', 'Console.WriteLine();', 'Console.WriteLine("Ba");']
OUT4 = ["Mot", "Hai", "", "Ba"]
SWAP = [CODE4[1], CODE4[0], CODE4[2], CODE4[3]]
OUTSWAP = ["Hai", "Mot", "", "Ba"]
LOWER2 = [CODE4[0], 'console.WriteLine("Hai");', CODE4[2], CODE4[3]]

CARD3 = ('<div class="flex" style="height:100%;gap:80px">'
         '<div class="card" style="width:560px;padding:36px 40px;box-shadow:12px 12px 0 var(--ink)"><p class="kicker"><span>Cần in ra</span></p>'
         '<div style="font:700 56px/1.55 var(--mono);margin-top:16px"><div><span>Mot</span></div><div><span>Hai</span></div>'
         '<div id="blank" style="border:4px dashed var(--ink);border-radius:10px;height:80px;display:flex;align-items:center;justify-content:center"><span>?</span></div><div><span>Ba</span></div></div></div>'
         '<div class="col" style="gap:30px"><div class="card mid" id="q1"><span>1. In <b>nhiều dòng</b> thì viết thế nào?</span></div>'
         '<div class="card mid" id="q2"><span>2. <b>Dòng trống</b> in bằng cách nào, khi không có chữ?</span></div></div></div>')

SPEC = {
    "dir": "bai-1-1-console-writeline-in-mot-dong",
    "script_dir": "Level 01 - Bai hoc 1 - Console.WriteLine in mot dong",
    "lesson": {"label": "Level 1 · Bài 1", "title": "Console.WriteLine — in một dòng", "exercise": "Bài tập 1.1 và 1.2",
               "homework": "1.5 Bắt lỗi chính tả · 1.6 Sửa lỗi", "next": "Write và WriteLine"},
    "rail": ["Mở đầu", "Nhắc lại", "Vấn đề", "Một dòng", "Đoán", "Chạy", "Quy tắc", "Thử đổi", "Lỗi hay gặp", "Làm mẫu", "Bài tập", "Tổng kết"],
    "scenes": [
        {"type": "title", "slug": "mo-dau", "goals": [("Tự viết chương trình in nhiều dòng", "in nhiều dòng chữ"), ("In một dòng trống", "in một dòng trống"),
                                                      ("Tránh hai lỗi gõ phổ biến nhất", "tránh hai lỗi")]},
        {"type": "rows", "slug": "nhac-lai", "kicker": "Nhắc lại Level 0", "heading": '<code>Console.WriteLine("Xin chao, toi la Andrew!");</code>', "aw": 360, "head": ["Phần", "Nghĩa"],
         "rows": [{"a": "Console", "b": "Cửa sổ chữ", "cue": "con xôn là cửa sổ"}, {"a": "WriteLine", "b": "Viết ra một dòng", "cue": "rai lai nghĩa là"},
                  {"a": '"…"', "b": "Phần chữ in ra y nguyên", "cue": "phần trong dấu nháy"}, {"a": ";", "b": "Hết một chỉ dẫn", "cue": "và dấu chấm phẩy"}]},
        {"type": "slides", "slug": "van-de", "kicker": "Đặt vấn đề", "steps": [
            {"t": 0.3, "html": CARD3, "reveal": [("#blank", "một dòng trống"), ("#q1", "thứ nhất in"), ("#q2", "thứ hai dòng trống")]}]},
        {"type": "code", "slug": "mot-dong", "kicker": "Mỗi lệnh WriteLine là một dòng", "code": CODE4, "layout": "stack",
         "steps": [{"cue": "mỗi lệnh con xôn", "line": [0, 1, 2, 3], "note": "<code>Console.WriteLine(\"abc\");</code> → in abc rồi <b>xuống dòng</b>. 4 dòng = 4 lệnh."},
                   {"cue": "nằm ở dòng code thứ ba", "line": 2, "note": "<code>Console.WriteLine();</code> → ngoặc rỗng, không chữ: <span class='hl'>một dòng trống</span>."},
                   {"cue": "và vì máy làm", "line": -1, "note": "Máy làm từ trên xuống: <b>thứ tự lệnh = thứ tự dòng</b>."}]},
        {"type": "guess", "slug": "doan", "kicker": "Đoán trước", "code": CODE4, "output": OUT4, "split": 0.58,
         "ask": ("Mấy dòng? Dòng nào là dòng trống?", "bạn thử đoán")},
        {"type": "code", "slug": "chay", "kicker": "Chạy từng dòng", "code": CODE4, "output": OUT4, "split": 0.58,
         "steps": [{"cue": "lệnh một in", "line": 0, "out": 1}, {"cue": "lệnh hai in", "line": 1, "out": 2},
                   {"cue": "lệnh ba không có chữ", "line": 2, "out": 3}, {"cue": "lệnh bốn in", "line": 3, "out": 4},
                   {"cue": "vậy trên màn hình", "line": -1, "note": "4 lệnh <code>WriteLine</code> → <b>4 dòng</b>, dòng 3 trống."}]},
        {"type": "code", "slug": "quy-tac", "kicker": "Hai quy tắc · hoa thường và dấu ;", "layout": "stack",
         "code": ['console.writeline("Mot");   // sai: chu thuong', 'Console.WriteLine("Mot")    // sai: thieu ;', 'Console.WriteLine("Mot");   // dung'],
         "steps": [{"cue": "quy tắc thứ nhất", "line": 0, "note": "C# <b>phân biệt hoa / thường</b>: <code>C</code>onsole, <code>W</code>rite<code>L</code>ine.", "x": True},
                   {"cue": "quy tắc thứ hai", "line": 1, "note": "Mỗi lệnh kết thúc bằng <span class='hl'>dấu ;</span>", "x": True},
                   {"cue": "riêng phần chữ", "line": 2, "note": "✓ Chữ trong nháy kép: hoa hay thường tùy ý, máy in y nguyên."}]},
        {"type": "code", "slug": "thu-doi", "kicker": "Thử thay đổi · đổi chỗ hai dòng đầu", "variants": [CODE4, SWAP], "outs": [OUT4, OUTSWAP], "split": 0.58,
         "steps": [{"t": 0.4, "out": "all"},
                   {"cue": "giờ mình đổi chỗ", "v": 1, "line": [0, 1]},
                   {"cue": "bạn đoán xem", "note": "Đoán: kết quả đổi thế nào?"},
                   {"cue": "bây giờ hai được", "ov": 1, "out": "all", "line": -1, "note": "\"Hai\" in trước, \"Mot\" in sau."},
                   {"cue": "thứ tự lệnh đổi", "note": "Thứ tự lệnh đổi → <span class='hl'>thứ tự dòng đổi theo</span>."}]},
        {"type": "cards", "slug": "loi", "kicker": "Trước khi làm bài", "heading": "Ba lỗi hay gặp", "cards": [
            {"title": "Rider gạch đỏ chữ console", "code": ['console.WriteLine("Mot");'], "body": "Viết hoa <code>C</code> trong Console, <code>W</code> và <code>L</code> trong WriteLine.", "cue": "thứ nhất"},
            {"title": "Gạch đỏ ở cuối dòng", "code": ['Console.WriteLine("Mot")'], "body": "Thiếu dấu <code>;</code> ở cuối lệnh.", "cue": "thứ hai"},
            {"title": "Dùng nhầm nháy đơn", "code": ["Console.WriteLine('Mot');"], "body": "Câu chữ dùng nháy kép <code>\" \"</code>; nháy đơn <code>' '</code> chỉ cho một ký tự (học sau).", "cue": "thứ ba"}]},
        {"type": "rider", "slug": "lam-mau", "project": "HocCSharp",
         "variants": [['Console.WriteLine("Toi da tu mo lai project!");'], [''], [CODE4[0]], CODE4[:3], CODE4, LOWER2],
         "runs": [OUT4],
         "steps": [{"cue": "bước một", "label": "Mở Program.cs, Ctrl + A rồi Delete", "mouse": "tree", "select_file": 0},
                   {"cue": "con trôn cộng a", "keys": (["Ctrl", "A"], "Chọn hết"), "khold": 2.2},
                   {"cue": "để xóa", "keys": (["Delete"], "Xóa"), "v": 1, "khold": 2.2},
                   {"cue": "bước hai", "label": "Gõ Console. → chọn WriteLine → (\"Mot\");", "v": 2, "type": True, "from_v": 1, "span": 9, "zoom": (0, 12, 1.6)},
                   {"cue": "rai đờ hiện danh sách", "call": "Gõ <code>Console.</code> → Rider hiện <b>danh sách gợi ý</b>; gõ <code>WriteL</code> rồi Enter", "chold": 5},
                   {"cue": "gõ chữ mot", "keys": (["End"], "Ra cuối dòng"), "dt": 1.5, "khold": 2.2},
                   {"cue": "bước ba", "label": "Enter, viết dòng Hai và dòng ngoặc rỗng", "zoom": 0, "v": 3, "type": True, "from_v": 2, "span": 5},
                   {"cue": "cặp ngoặc rỗng", "box": (2, 17, 19), "hold": 3},
                   {"cue": "bước bốn", "label": "Dòng Ba, rồi Shift + F10", "v": 4, "type": True, "from_v": 3, "span": 2.5},
                   {"cue": "bấm síp cộng", "keys": (["Shift", "F10"], "Chạy"), "run": 0},
                   {"cue": "bước năm", "label": "Cố ý viết console thường ở dòng 2", "closerun": True, "v": 5, "zoom": (1, 6, 1.8)},
                   {"cue": "lập tức gạch đỏ", "err": (1, 0, 7)},
                   {"cue": "rê chuột vào", "mouse": (1, 3), "call": "Rider: không tìm thấy tên <code>console</code>. Với máy, đây là một từ lạ.", "chold": 5},
                   {"cue": "bước sáu", "label": "Sửa lại C hoa, chạy lại", "v": 4, "fix": True, "zoom": 0},
                   {"cue": "chạy lại mọi thứ", "run": 0}]},
        {"type": "exercise", "slug": "bai-tap", "expect": ["Andrew", "Bien tap vien", "Toi dang hoc C#"], "expect_cue": "bài tập 1.2", "expect_label": "Ví dụ bài 1.2",
         "reqs": [("Bài 1.1 · in đúng một dòng <code>Hello, C#!</code>", "bài tập 1.1"), ("Bài 1.2 · in 3 dòng: tên, công việc, <code>Toi dang hoc C#</code>", "bài tập 1.2"),
                  ("Mỗi thông tin nằm trên một dòng riêng", "mỗi thông tin")],
         "sol": "từng bài tập", "stop_cue": "bạn tạm dừng"},
        {"type": "summary", "slug": "tong-ket", "aw": 420,
         "rows": [('WriteLine("…")', "Mỗi lệnh in <b>một dòng</b>", "tóm lại"), ("WriteLine()", "Ngoặc rỗng: <b>một dòng trống</b>", "cặp ngoặc rỗng"),
                  ("C W L ;", "Đúng <b>chữ hoa</b>, nhớ dấu <b>;</b>", "và nhớ viết")],
         "hw": [("Bài tập", "1.1 Xin chào C# · 1.2 Giới thiệu bản thân", "làm xong bài tập", "exercise"),
                ("Về nhà", "1.5 Bắt lỗi chính tả · 1.6 Sửa lỗi: chương trình không chạy", "bạn mở tab", "homework"),
                ("Bài sau", "Write và WriteLine", "hẹn gặp bạn", "next_lesson")]},
    ],
}
