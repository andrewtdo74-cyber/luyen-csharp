# Level 0 · Bài 5 — Đóng và tự mở lại project (s0e)
COM = '// See https://aka.ms/new-console-template for more information'
ANDREW = 'Console.WriteLine("Xin chao, toi la Andrew!");'
MOLAI = 'Console.WriteLine("Toi da tu mo lai project!");'

def keys(*ks, id=""):
    return '<span class="flex" %s style="gap:12px">%s</span>' % ('id="%s"' % id if id else "", '<span style="font:700 30px var(--sans)">+</span>'.join('<span class="key">%s</span>' % k for k in ks))

def ide(inner, h="100%"):
    return '<div class="mock" style="background:var(--ide-bg);color:var(--ide-text);height:%s;position:relative">%s</div>' % (h, inner)

CODEC = lambda s: '<span style="color:#bcbec4">Console.</span><span style="color:#56a8f5">WriteLine</span><span style="color:#bcbec4">(</span><span style="color:#6aab73">%s</span><span style="color:#bcbec4">);</span>' % s

MENU = ide('<div style="height:56px;background:var(--ide-chrome);display:flex;align-items:center;gap:34px;padding:0 24px;font:500 26px var(--sans)">'
           '<span style="background:#2e436e;padding:4px 12px;border-radius:6px;color:#fff">File</span><span>Edit</span><span>View</span><span>Navigate</span><span>Run</span></div>'
           '<div style="position:absolute;left:24px;top:60px;width:560px;background:#2b2d30;border:2px solid #43454a;border-radius:10px;padding:10px 0;font:500 28px/2 var(--sans)">'
           '<div style="padding:0 26px"><span>New Solution…</span></div><div style="padding:0 26px"><span>Open…</span></div><div style="padding:0 26px"><span>Recent Solutions</span></div>'
           '<div style="padding:0 26px;background:var(--accent);color:var(--ink);font-weight:700"><span>Close Solution</span></div><div style="padding:0 26px"><span>Settings…</span></div></div>')

def welcome(sel):
    item = lambda name, path, on: ('<div style="padding:16px 22px;border-radius:10px;%s"><div style="font:700 30px var(--sans)"><span>%s</span></div><div style="font:400 22px var(--mono);color:%s"><span>%s</span></div></div>'
                                   % ("background:var(--accent);color:var(--ink)" if on else "", name, "#141413" if on else "#8c9098", path))
    return ide('<div style="display:flex;height:100%"><div style="width:620px;background:var(--ide-chrome);padding:30px 24px;display:flex;flex-direction:column;gap:10px">'
               '<div style="font:700 24px var(--mono);letter-spacing:.08em;color:#8c9098;margin-bottom:8px"><span>GẦN ĐÂY</span></div>'
               + item("HocCSharp", "D:\\HocCSharp", sel) + item("HelloWorld", "C:\\Users\\...\\HelloWorld", False) +
               '</div><div style="flex:1;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:30px">'
               '<p style="font:700 44px var(--sans);color:#fff"><span>Welcome to JetBrains Rider</span></p>'
               '<div class="flex" style="gap:24px"><span class="btn">New Solution</span><span class="btn" style="background:#43454a">Open</span></div></div></div>')

def tree_code(line, run=None):
    r = ('<div id="run" style="position:absolute;left:380px;right:0;bottom:0;height:170px;border-top:2px solid #43454a">'
         '<div style="height:44px;background:var(--ide-chrome);padding:0 18px;display:flex;align-items:center;font:600 22px var(--sans)"><span>Run · HocCSharp</span></div>'
         '<div style="padding:16px 24px;font:400 32px var(--mono)"><span>%s</span></div></div>' % run) if run else ""
    return ide('<div style="display:flex;height:100%%"><div style="width:380px;background:var(--ide-chrome);padding:20px;font:500 26px/1.8 var(--sans)">'
               '<div><span>Explorer</span></div><div><span>▾ HocCSharp</span></div><div style="padding-left:30px"><span>▾ HocCSharp</span></div>'
               '<div style="padding-left:60px;background:#2e436e;color:#fff"><span>Program.cs</span></div></div>'
               '<div style="flex:1;padding:30px;font:400 28px/1.9 var(--mono);white-space:pre"><div><span style="color:#7a7e85;font-style:italic">// See https://aka.ms/new-console-template ...</span></div><div>%s</div></div></div>%s' % (line, r))

def opendlg(path, files, err=False):
    rows = "".join('<div style="padding:10px 18px;border-radius:8px;%s"><span>%s</span></div>' % ("background:var(--accent);font-weight:700" if f.endswith(".sln") else "", f) for f in files)
    e = ('<div id="err" class="flex" style="gap:16px;color:#c0392b;font:700 28px var(--sans)"><span>⚠ Không tìm thấy solution nào trong thư mục này</span></div>' if err
         else '<div class="flex" style="gap:16px;color:#2f8a3a;font:700 28px var(--sans)"><span>✓ Mở được HocCSharp</span></div>')
    return ('<div class="mock" style="height:100%%"><div class="tb"><span>Open</span></div><div class="col" style="padding:30px 40px;gap:22px">'
            '<div class="flex" style="gap:20px;font:500 28px var(--sans)"><span style="width:180px">Thư mục</span><span style="flex:1;border:2px solid var(--ink);border-radius:8px;padding:8px 14px;font:700 28px var(--mono);background:#fff">%s</span></div>'
            '<div style="border:2px solid #999;border-radius:10px;background:#fff;padding:10px;font:500 28px var(--mono);min-height:200px">%s</div>%s</div></div>') % (path, rows, e)

DASH = ('<div class="flex" style="height:100%;gap:40px;align-items:stretch">'
        '<div style="flex:1">' + ide('<div style="padding:30px;font:400 26px/1.9 var(--mono);white-space:pre"><div style="background:#214283"><span style="color:#7a7e85">// See https://aka.ms/new-console-template ...</span></div><div style="background:#214283">' + CODEC('"Toi da tu mo lai project!"') + '</div></div>') + '</div>'
        '<div class="col" style="width:280px;justify-content:center;gap:24px">' + keys("Ctrl", "A", id="ka") + keys("Ctrl", "C", id="kc") + keys("Ctrl", "V", id="kv") + '</div>'
        '<div class="mock" id="dash" style="flex:1"><div class="tb"><span>Luyện C# · Bài tập 0.5</span></div><div class="bd col" style="gap:16px"><p><span>Dán code đã chạy:</span></p>'
        '<div style="border:3px solid var(--ink);border-radius:10px;background:#fff;padding:16px;font:500 20px/1.6 var(--mono);white-space:pre"><div><span>// See https://aka.ms/...</span></div><div><span>Console.WriteLine(</span></div><div><span>  "Toi da tu mo lai project!");</span></div></div></div></div></div>')

MONITOR = ('<div class="flex" style="height:100%;gap:70px">'
           '<div class="col" style="align-items:center;gap:20px"><div id="scr" style="width:620px;height:380px;border:10px solid var(--ink);border-radius:18px;background:var(--ide-bg);display:flex;align-items:center;justify-content:center">'
           '<span style="font:700 40px var(--sans);color:#fff">Rider</span></div><div style="width:200px;height:24px;background:var(--ink);border-radius:6px"></div></div>'
           '<div class="col" style="gap:30px"><div class="card big" id="b3" style="box-shadow:10px 10px 0 var(--ink)"><span>Project của mình <span class="y">đâu rồi?</span></span></div>'
           '<div class="card mid" id="f3"><span>📁 HocCSharp <b>?</b> · Program.cs <b>?</b></span></div>'
           '<p class="sm" id="t3"><span>Không tự mở được → mỗi lần học lại mất thời gian đi tìm.</span></p></div></div>')

SPEC = {
    "dir": "bai-0-5-dong-va-tu-mo-lai-project",
    "script_dir": "Level 00 - Bai hoc 5 - Dong va tu mo lai project",
    "lesson": {"label": "Level 0 · Bài 5", "title": "Đóng và tự mở lại project", "exercise": "Bài 0.5 · Tự mở lại và sửa lần nữa",
               "homework": "Bài tập 0.5 trên dashboard", "next": "Console.WriteLine — in một dòng"},
    "rail": ["Mở đầu", "Nhắc lại", "Vấn đề", "Đóng & mở", "Đoán", "Code còn", "Quy ước", "Thử đổi", "Lỗi hay gặp", "Làm mẫu", "Bài tập", "Tổng kết"],
    "scenes": [
        {"type": "title", "slug": "mo-dau", "goals": [("Đóng project đúng cách", "tập đóng"), ("Tự mở lại lần sau", "tự mở lại pro dếch"), ("Quy ước làm bài cho cả khóa", "thống nhất cách làm bài")]},
        {"type": "code", "slug": "nhac-lai", "kicker": "Bài trước: sửa phần trong nháy kép rồi chạy", "code": [ANDREW], "output": ["Xin chao, toi la Andrew!"], "layout": "stack",
         "steps": [{"cue": "bấm chạy", "out": "all"},
                   {"cue": "bạn cũng đã làm quen", "note": "Vòng làm việc: <b>sửa → chạy → so kết quả</b>."},
                   {"cue": "hôm nay mình sẽ lặp lại", "note": "Hôm nay: lặp lại vòng đó, sau khi <span class='hl'>đóng và mở lại</span> project."}]},
        {"type": "slides", "slug": "van-de", "kicker": "Đặt vấn đề · ngày mai mở máy", "steps": [
            {"t": 0.3, "html": MONITOR, "reveal": [("#b3", "ngày mai bật máy"), ("#f3", "nằm ở đâu"), ("#t3", "nếu không tự làm")]}]},
        {"type": "slides", "slug": "dong-mo", "kicker": "Đóng và mở lại project", "steps": [
            {"t": 0.3, "label": "Đóng: File → Close Solution", "chip": "Đóng", "html": MENU},
            {"cue": "để mở lại", "label": "Cách 1 · bấm HocCSharp trong danh sách (thường dùng nhất)", "chip": "Mở lại", "html": welcome(True)},
            {"cue": "cách thứ hai", "label": "Cách 2 · Open → D:\\HocCSharp → HocCSharp.sln", "chip": "Mở lại", "html": opendlg("D:\\HocCSharp", ["📁 HocCSharp", "HocCSharp.sln"])},
            {"cue": "có đuôi chấm", "keep": True, "html": '<div class="card mid" style="position:absolute;right:30px;bottom:30px;box-shadow:10px 10px 0 var(--ink)"><span><code>.sln</code> = file solution, như <b>cái nhãn</b> trên tập hồ sơ</span></div>'}]},
        {"type": "guess", "slug": "doan", "kicker": "Đoán trước · đóng rồi mở lại", "code": ['// Mo lai Program.cs, dong nay la gi?', 'Console.WriteLine("???");'], "layout": "stack",
         "ask": ("Câu chào đã sửa <b>còn nguyên</b>, hay quay về <code>Hello, World!</code>?", "bạn thử đoán")},
        {"type": "code", "slug": "code-con", "kicker": "Code được lưu trong file", "code": [COM, ANDREW], "layout": "stack",
         "steps": [{"cue": "code vẫn còn nguyên", "line": 1, "note": "✓ <b>Còn nguyên.</b>"},
                   {"cue": "vì rai đờ đã lưu", "note": "Rider đã lưu vào <code>D:\\HocCSharp\\HocCSharp\\Program.cs</code> trên ổ cứng."},
                   {"cue": "đóng rai đờ tắt máy", "note": "Tắt máy, vài tuần sau mở lại: file vẫn đúng nội dung <span class='hl'>lần cuối bạn viết</span>."},
                   {"cue": "điều này cũng có nghĩa", "note": "Sửa code cho bài mới → code cũ <span class='hl'>bị thay thế</span>."}]},
        {"type": "cards", "slug": "quy-uoc", "kicker": "Dùng cho cả khóa học", "heading": "Hai quy ước làm bài", "cards": [
            {"title": "Viết trong Program.cs của HocCSharp", "paper": ["Bai moi: xoa code cu", "-> viet code moi"], "body": "Muốn giữ code cũ thì tạo một project mới cho bài đó.", "bk": "Lưu ý", "cue": "quy ước một", "bcue": "nếu muốn giữ"},
            {"title": "Chạy đúng rồi dán code vào dashboard", "paper": ["Rider  --Ctrl+C-->", "dashboard  --Ctrl+V-->"], "body": "Dashboard chỉ lưu những gì bạn dán hoặc gõ trên web, không tự đọc file trong Rider.", "bk": "Vì sao", "cue": "quy ước hai", "bcue": "dashboard chỉ lưu"}]},
        {"type": "code", "slug": "thu-doi", "kicker": "Thử thay đổi · sau khi mở lại", "variants": [[ANDREW], [MOLAI]], "output": ["Toi da tu mo lai project!"], "layout": "stack",
         "steps": [{"cue": "đổi lời chào thành", "v": 1, "type": True},
                   {"cue": "bạn đoán khung", "note": "Đoán trước: khung Run sẽ hiện gì?"},
                   {"cue": "đúng là câu mới", "out": "all", "note": "Đúng là câu mới."},
                   {"cue": "vậy là bạn", "note": "Trọn một vòng: <b>đóng → mở lại → sửa → chạy → so kết quả</b>."}]},
        {"type": "cards", "slug": "loi", "kicker": "Trước khi làm bài", "heading": "Hai lỗi hay gặp", "cards": [
            {"title": "Không thấy HocCSharp trong danh sách", "body": "Bấm <b>Open</b>, tìm thư mục đã chọn ở ô Location, chọn <code>HocCSharp.sln</code> hoặc chính thư mục.", "bk": "Cách xử lý", "cue": "thứ nhất", "bcue": "bạn bấm âu pần"},
            {"title": "Mở lại thấy code của bài khác", "body": "Lần trước đã viết đè. Code cũ không còn trong Rider, nhưng <b>vẫn còn trên dashboard</b> nếu đã dán.", "bk": "Cách xử lý", "cue": "thứ hai", "bcue": "đó là vì"}]},
        {"type": "slides", "slug": "lam-mau", "kicker": "Làm mẫu trong Rider", "steps": [
            {"cue": "bước một", "label": "File → Close Solution", "html": MENU},
            {"cue": "rai đờ quay về", "html": welcome(False)},
            {"cue": "bước hai", "label": "Bấm HocCSharp trong danh sách", "html": welcome(True)},
            {"cue": "bước ba", "label": "Explorer: bấm đúp Program.cs", "html": tree_code(CODEC('"Xin chao, toi la Andrew!"'))},
            {"cue": "bước bốn", "label": "Đổi lời chào, Shift + F10", "html": tree_code(CODEC('"Toi da tu mo lai project!"'), "Toi da tu mo lai project!"), "reveal": [("#run", "thấy câu mới")]},
            {"cue": "bước năm", "label": "Cố ý mở nhầm thư mục", "html": opendlg("D:\\TaiLieu", ["ghi-chu.txt", "anh-chup.png"], True), "reveal": [("#err", "không tìm thấy solution")]},
            {"cue": "mình quay lại", "html": opendlg("D:\\HocCSharp", ["📁 HocCSharp", "HocCSharp.sln"])},
            {"cue": "bước sáu", "label": "Ctrl + A, Ctrl + C, dán vào dashboard bằng Ctrl + V", "html": DASH, "reveal": [("#ka", "để chọn toàn bộ"), ("#kc", "để sao chép"), ("#dash", "rồi vào dashboard"), ("#kv", "để dán")]}]},
        {"type": "exercise", "slug": "bai-tap", "reqs": [("☐ Đóng solution, về màn hình chào của Rider", "đóng solution"), ("☐ Mở lại HocCSharp, tìm được Program.cs", "mở lại học xi sáp"),
                                                       ("☐ Đổi lời chào, chạy lại, thấy câu mới trong khung Run", "rồi đổi lời chào")],
         "sol": "bài tập 0.5"},
        {"type": "summary", "slug": "tong-ket", "aw": 240, "badge": ("Level 0", "hoàn thành", "chúc mừng bạn"),
         "rows": [("File", "Đóng: <b>File → Close Solution</b>", "tóm lại"), ("Open", "Mở lại: bấm <b>HocCSharp</b> ở màn hình chào, hoặc <b>Open</b>", "mở lại bằng"),
                  ("Ctrl+V", "Chạy đúng xong: <b>dán code vào dashboard</b>", "và chạy đúng")],
         "hw": [("Bài tập", "0.5 Tự mở lại và sửa lần nữa", "tóm lại", "exercise"), ("Bài sau", "Console.WriteLine — in một dòng", "từ bài sau", "next_lesson")]},
    ],
}
