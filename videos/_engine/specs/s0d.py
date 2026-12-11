# Level 0 · Bài 4 — Chạy rồi thay đổi (s0d)
COM = '// See https://aka.ms/new-console-template for more information'
HELLO = 'Console.WriteLine("Hello, World!");'
ANDREW = 'Console.WriteLine("Xin chao, toi la Andrew!");'
NOCLOSE = 'Console.WriteLine("Xin chao, toi la Andrew!);'
TODAY = 'Console.WriteLine("Hom nay toi chay chuong trinh dau tien");'
BEFORE_AFTER = ['// Truoc khi sua', HELLO, '// Sau khi sua', ANDREW]

RUNBTN = '<svg viewBox="0 0 26 26" width="%d" height="%d"><path d="M6 3 L23 13 L6 23 Z" fill="#5fb865" /></svg>'

def keys(*ks):
    return '<span class="flex" style="gap:14px">%s</span>' % '<span style="font:700 30px var(--sans)">+</span>'.join('<span class="key">%s</span>' % k for k in ks)

# cảnh 3: một dòng code, ba dấu hỏi chỉ vào ba phần
Q3 = ('<div class="col" style="height:100%;justify-content:center;gap:50px">'
      '<div class="card big" style="align-self:flex-start;box-shadow:10px 10px 0 var(--ink)"><span>Mình muốn máy chào bằng tên của mình. <span class="y">Sửa ở đâu?</span></span></div>'
      '<div class="term" style="font-size:56px;background:var(--ide-bg);align-self:flex-start"><span style="color:#fff">Console.</span><span class="c-fn" style="color:#56a8f5">WriteLine</span><span style="color:#fff">(</span><span style="color:#6aab73">"Hello, World!"</span><span style="color:#fff">);</span></div>'
      '<div class="flex" style="gap:30px"><span class="card mid" id="q1"><span>? <code>Console</code></span></span><span class="card mid" id="q2"><span>? <code>WriteLine</code></span></span>'
      '<span class="card mid" id="q3"><span>? phần trong <code>"…"</code></span></span><span class="card mid" id="q4" style="background:var(--accent)"><span>Sửa xong: làm sao biết đúng?</span></span></div></div>')

# cảnh 4: cách chạy rồi vòng ba bước
RUN4 = ('<div class="flex" style="height:100%;gap:60px;align-items:center">'
        '<div class="col" style="width:640px;gap:36px">'
        '<div class="mock"><div class="tb" style="justify-content:flex-end;height:70px;background:#2b2d30;color:#dfe1e5"><span>HocCSharp</span><span id="rb" style="display:inline-flex;padding:6px;border-radius:8px;box-shadow:0 0 0 4px var(--accent)">' + (RUNBTN % (40, 40)) + '</span></div></div>'
        '<p class="mid"><span>Nút <b>tam giác xanh</b>, góc trên bên phải</span></p>'
        '<div id="k4" class="flex" style="gap:24px">' + keys("Shift", "F10") + '<span class="mid">phím tắt</span></div></div>'
        '<div id="r4" class="col" style="flex:1;gap:14px"><p class="sm"><span>Khung <b>Run</b> ở dưới cùng</span></p><div class="term"><span>Hello, World!</span></div></div></div>')

def box(i, txt):
    return '<div class="card" id="c%d" style="width:400px;height:220px;display:flex;flex-direction:column;justify-content:center;align-items:center;gap:10px;text-align:center"><span class="num y" style="padding:0">%d</span><p class="big" style="font-size:46px"><span>%s</span></p></div>' % (i, i, txt)

CYCLE = ('<div class="col" style="height:100%;justify-content:center;gap:40px">'
         '<div class="flex" style="gap:30px">' + box(1, "Sửa code") + '<span class="arrow" id="a1">→</span>' + box(2, "Chạy") + '<span class="arrow" id="a2">→</span>' + box(3, "So kết quả") + '</div>'
         '<div id="back" class="flex" style="gap:24px"><span class="arrow">↺</span><p class="mid"><span>Chưa giống mong muốn? <b>Quay lại bước 1</b></span></p></div>'
         '<p id="pro" class="sm"><span>Lập trình viên lâu năm cũng làm vòng này, mỗi ngày hàng trăm lần.</span></p></div>')

# cảnh 7: lưu file
def bar(title, extra=""):
    return ('<div class="mock" style="width:1200px"><div class="tb" style="height:70px;background:#2b2d30;color:#dfe1e5;font-size:26px"><span>HocCSharp</span><span style="margin:0 20px;color:#8c9098">›</span><span>%s</span>%s</div>'
            '<div class="bd" style="background:var(--ide-bg);height:200px;font:400 30px/1.6 var(--mono);color:#bcbec4"><span>Console.WriteLine("Xin chao, toi la Andrew!");</span></div></div>') % (title, extra)

SAVE1 = ('<div class="col" style="height:100%;justify-content:center;gap:40px">' + bar("Program.cs <span style=\"color:var(--accent)\">●</span>", '<span style="margin-left:auto;font-size:22px;color:#8c9098">chưa lưu</span>') +
         '<div class="card big" id="q7" style="align-self:flex-start"><span>Sửa xong có cần <span class="y">lưu file</span> không?</span></div>'
         '<p class="mid" id="auto"><span>Rider <b>tự lưu</b> khi bạn bấm chạy.</span></p></div>')
SAVE2 = ('<div class="col" style="height:100%;justify-content:center;gap:40px">' + bar("Program.cs", '<span id="ok" style="margin-left:auto;font-size:24px;color:#5fb865;font-weight:700">✓ Đã lưu</span>') +
         '<div class="flex" style="gap:30px">' + keys("Ctrl", "S") + '<p class="mid"><span>Muốn chắc chắn thì bấm <b>Ctrl + S</b></span></p></div>'
         '<p class="sm" id="habit"><span>Thói quen tốt với mọi phần mềm.</span></p></div>')

SPEC = {
    "dir": "bai-0-4-chay-roi-thay-doi",
    "script_dir": "Level 00 - Bai hoc 4 - Chay roi thay doi",
    "lesson": {"label": "Level 0 · Bài 4", "title": "Chạy rồi thay đổi", "exercise": "Bài 0.4 · Dòng nào đã thay đổi?",
               "homework": "Bài tập 0.4 trên dashboard", "next": "Đóng và tự mở lại project"},
    "rail": ["Mở đầu", "Nhắc lại", "Vấn đề", "Chạy", "Đoán", "Sửa đúng chỗ", "Lưu file", "Thử đổi", "Lỗi hay gặp", "Làm mẫu", "Bài tập", "Tổng kết"],
    "scenes": [
        {"type": "title", "slug": "mo-dau", "goals": [("Chạy chương trình lần đầu", "chạy chương trình lần đầu"), ("Sửa một dòng, chạy lại", "rồi tự sửa"),
                                                      ("Quy trình: <b>sửa → chạy → so kết quả</b>", "học một quy trình")]},
        {"type": "code", "slug": "nhac-lai", "kicker": "Bài trước: Rider tạo sẵn hai dòng", "code": [COM, HELLO], "layout": "stack",
         "steps": [{"cue": "dòng đầu là chú thích", "line": 1, "note": "Dòng 1: chú thích, máy bỏ qua. Dòng 2: lệnh in chữ."},
                   {"cue": "nhưng đến giờ", "note": "Đến giờ mới <b>nhìn</b> code. Hôm nay: <span class='hl'>chạy nó</span>."}]},
        {"type": "slides", "slug": "van-de", "kicker": "Đặt vấn đề", "steps": [
            {"t": 0.3, "html": Q3, "reveal": [("#q1", "sửa chữ con xôn"), ("#q2", "sửa chữ rai lai"), ("#q3", "hay sửa phần nào khác"), ("#q4", "và sửa xong")]}]},
        {"type": "slides", "slug": "chay", "kicker": "Cách chạy · quy trình ba bước", "steps": [
            {"t": 0.3, "html": RUN4, "reveal": [("#k4", "hoặc phím tắt"), ("#r4", "kết quả hiện trong")]},
            {"cue": "còn quy trình", "html": CYCLE, "reveal": [("#c1", "một sửa code"), ("#a1", "hai chạy"), ("#c2", "hai chạy"), ("#a2", "ba so kết quả"), ("#c3", "ba so kết quả"),
                                                              ("#back", "nếu chưa giống"), ("#pro", "ngay cả lập trình viên")]}]},
        {"type": "guess", "slug": "doan", "kicker": "Đoán trước · muốn in câu mới thì sửa phần nào?", "code": [HELLO], "output": ["Xin chao, toi la Andrew!"],
         "outtitle": "Kết quả mong muốn", "layout": "stack", "steps": [{"t": 0.6, "out": "all"}],
         "ask": ("Sửa <code>Console</code>, <code>WriteLine</code>, hay phần trong <code>\"…\"</code>?", "chữ con xôn")},
        {"type": "code", "slug": "sua-dung-cho", "kicker": "Sửa đúng chỗ · trước và sau khi sửa", "code": BEFORE_AFTER, "output": ["Xin chao, toi la Andrew!"], "layout": "stack",
         "steps": [{"cue": "đáp án là", "line": [1, 3], "note": "Chỉ thay <span class='hl'>phần chữ trong nháy kép</span>. <code>Console.WriteLine</code>, <code>( \" \" ) ;</code> giữ nguyên."},
                   {"cue": "hãy nhìn kỹ", "line": [1, 3], "note": "Hai dòng chỉ khác nhau ở đoạn giữa hai dấu nháy kép."},
                   {"cue": "chạy lại khung ran", "out": "all"},
                   {"cue": "nhớ là trong code", "note": "Trong code viết <b>không dấu</b>. Thay <code>Andrew</code> bằng tên của bạn."}]},
        {"type": "slides", "slug": "luu-file", "kicker": "Có cần lưu file không?", "steps": [
            {"t": 0.3, "html": SAVE1, "reveal": [("#auto", "rai đờ tự lưu")]},
            {"cue": "nhưng nếu muốn chắc chắn", "html": SAVE2, "reveal": [("#ok", "để lưu"), ("#habit", "đây cũng là")]}]},
        {"type": "code", "slug": "thu-doi", "kicker": "Thử thay đổi · đổi thêm một lần", "variants": [[ANDREW], [TODAY]], "output": ["Hom nay toi chay chuong trinh dau tien"], "layout": "stack",
         "steps": [{"cue": "giờ mình đổi", "v": 1, "type": True},
                   {"cue": "trước khi bấm chạy", "note": "Đoán trước: khung Run sẽ hiện gì?"},
                   {"cue": "đúng như bạn nghĩ", "out": "all", "note": "Máy in <span class='hl'>y nguyên</span> câu trong nháy kép."},
                   {"cue": "bạn có thể đổi", "note": "Mỗi lần đổi: <b>đoán trước</b>, rồi mới chạy để kiểm tra."}]},
        {"type": "cards", "slug": "loi", "kicker": "Trước khi làm bài", "heading": "Hai lỗi hay gặp", "cards": [
            {"title": "Chạy xong vẫn thấy chữ cũ", "paper": ["Hello, World!"], "body": "Có thể đang sửa nhầm file / mở project khác. Xem tên project ở góc trên, bấm <b>Ctrl + S</b> rồi chạy lại.", "bk": "Cách xử lý", "cue": "thứ nhất", "bcue": "thường là bạn"},
            {"title": "Code bị gạch đỏ, không chạy", "code": ['console.WriteLine("Hi")'], "body": "Đối chiếu: đủ cặp <code>\" \"</code>, đủ cặp <code>( )</code>, có <code>;</code> cuối, chữ <code>C</code> của <code>Console</code> viết hoa.", "bk": "Cách xử lý", "cue": "thứ hai", "bcue": "bạn đối chiếu"}]},
        {"type": "rider", "slug": "lam-mau", "project": "HocCSharp", "variants": [[COM, HELLO], [COM, ANDREW], [COM, NOCLOSE]],
         "runs": [["Hello, World!"], ["Xin chao, toi la Andrew!"]],
         "steps": [{"cue": "bước một", "label": "Mở HocCSharp, mở Program.cs", "zoom": ("tree", 1.5), "mouse": "tree", "select_file": 0},
                   {"cue": "bước hai", "label": "Bấm nút tam giác xanh", "zoom": 0, "mouse": "run"},
                   {"cue": "khung ran hiện ra", "run": 0},
                   {"cue": "bước ba", "label": "Sửa phần trong nháy kép", "closerun": True, "zoom": (1, 22, 1.6), "mouse": (1, 19)},
                   {"cue": "gõ xin chao", "v": 1, "type": True, "from_v": 0, "span": 3.0},
                   {"cue": "cẩn thận", "box": (1, 18, 44), "hold": 4},
                   {"cue": "bước bốn", "label": "Ctrl + S để lưu, Shift + F10 để chạy", "zoom": 0, "keys": (["Ctrl", "S"], "Lưu"), "khold": 2.4},
                   {"cue": "rồi síp cộng", "keys": (["Shift", "F10"], "Chạy"), "khold": 2.4},
                   {"cue": "khung ran hiện câu mới", "run": 1},
                   {"cue": "bước năm", "label": "Cố ý xóa dấu nháy kép đóng", "closerun": True, "v": 2, "zoom": (1, 30, 1.6)},
                   {"cue": "gạch đỏ vì", "err": (1, 18, 46)},
                   {"cue": "rê chuột", "mouse": (1, 32), "call": "Thiếu dấu <code>\"</code> đóng: máy không biết câu chữ kết thúc ở đâu", "chold": 4},
                   {"cue": "bước sáu", "label": "Gõ lại dấu nháy, chạy lại", "v": 1, "fix": True},
                   {"cue": "chạy lại mọi thứ", "zoom": 0, "run": 1}]},
        {"type": "exercise", "slug": "bai-tap", "kind": "code", "expect": BEFORE_AFTER, "expect_cue": "hai phiên bản", "expect_label": "Trước và sau khi sửa",
         "reqs": [("Đọc hai phiên bản trước và sau khi sửa", "đề bài cho bạn"), ("Phần nào quyết định chữ mới trên màn hình?", "phần nào trong code"), ("Chọn một trong bốn đáp án", "bạn chọn một")],
         "sol": "bài tập 0.4"},
        {"type": "summary", "slug": "tong-ket", "aw": 200, "rows": [("▶", "Chạy: nút tam giác xanh hoặc <b>Shift + F10</b>", "tóm lại"),
                                                              ("\"…\"", "Đổi chữ in ra: sửa phần <b>trong nháy kép</b>", "muốn đổi chữ"),
                                                              ("↻", "Quy trình: <b>sửa → chạy → so kết quả</b>", "và hãy luôn")],
         "hw": [("Bài tập", "0.4 Dòng nào đã thay đổi?", "tóm lại", "exercise"), ("Bài sau", "Đóng và tự mở lại project", "hẹn gặp bạn", "next_lesson")]},
    ],
}
