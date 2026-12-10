# Level 0 · Bài 3 — Tạo project đầu tiên (s0c)
C2 = ['// See https://aka.ms/new-console-template for more information', 'Console.WriteLine("Hello, World!");']
OUT = ["Hello, World!"]

WELCOME = ('<div class="mock" style="background:var(--ide-bg);color:var(--ide-text);height:100%"><div class="bd" style="display:flex;flex-direction:column;align-items:center;justify-content:center;height:100%;gap:30px">'
           '<p class="big" style="color:#fff"><span>Welcome to JetBrains Rider</span></p><span class="btn y" style="font-size:34px">New Solution</span></div></div>')

def wizard(sel, name="HocCSharp", extra=""):
    items = "".join('<div style="padding:10px 18px;border-radius:8px;%s"><span>%s</span></div>' % ("background:var(--accent);color:var(--ink);font-weight:700" if i == sel else "", t)
                    for i, t in enumerate(["Console", "Class Library", "ASP.NET Core Web App", "Unit Test Project"]))
    return ('<div class="mock" style="height:100%%"><div class="tb"><span>New Solution</span></div><div style="display:flex;height:calc(100%% - 46px)">'
            '<div style="width:420px;border-right:2px solid var(--ink);padding:20px;font:500 28px/1.3 var(--sans)">%s</div>'
            '<div class="col" style="flex:1;padding:30px 40px;font:500 28px var(--sans)">'
            '<div class="flex" style="gap:20px"><span style="width:260px">Solution name</span><span id="nm" style="flex:1;border:2px solid var(--ink);border-radius:8px;padding:8px 14px;font:700 28px var(--mono);background:#fff">%s</span></div>'
            '<div class="flex" style="gap:20px"><span style="width:260px">Location</span><span style="flex:1;border:2px solid #999;border-radius:8px;padding:8px 14px;font:400 26px var(--mono);background:#fff">D:\\HocCSharp</span></div>'
            '<div class="flex" style="gap:20px"><span style="width:260px">Framework</span><span style="border:2px solid var(--ink);border-radius:8px;padding:8px 14px;font:700 26px var(--mono);background:#fff">net10.0</span></div>'
            '<div style="margin-top:auto;text-align:right">%s<span class="btn">Create</span></div></div></div></div>') % (items, name, extra)

EXPLORER = ('<div class="mock" style="background:var(--ide-bg);color:var(--ide-text);height:100%%"><div style="display:flex;height:100%%">'
            '<div style="width:380px;background:var(--ide-chrome);padding:20px;font:500 26px/1.8 var(--sans)"><div><span>▾ HocCSharp</span></div><div style="padding-left:30px"><span>▾ HocCSharp</span></div>'
            '<div style="padding-left:60px;background:#2e436e"><span>Program.cs</span></div></div>'
            '<div style="flex:1;padding:30px;font:400 24px/1.8 var(--mono);white-space:pre"><div><span class="c-com">// See https://aka.ms/new-console-template ...</span></div><div><span class="t">Console.</span><span class="c-fn">WriteLine</span><span class="t">(</span><span class="c-str">"Hello, World!"</span><span class="t">);</span></div></div></div></div>')

SPEC = {
    "dir": "bai-0-3-tao-project-dau-tien",
    "script_dir": "Level 00 - Bai hoc 3 - Tao project dau tien",
    "lesson": {"label": "Level 0 · Bài 3", "title": "Tạo project đầu tiên", "exercise": "Bài 0.3 · Tạo project HocCSharp",
               "homework": "Bài tập 0.3 trên dashboard", "next": "Chạy rồi thay đổi"},
    "rail": ["Mở đầu", "Nhắc lại", "Vấn đề", "Từ mới", "Đoán", "Hai dòng có sẵn", "Chú thích", "Thử sửa", "Lỗi hay gặp", "Làm mẫu", "Bài tập", "Tổng kết"],
    "scenes": [
        {"type": "title", "slug": "mo-dau", "goals": [("Tạo project <b>HocCSharp</b>", "tạo project đầu tiên"), ("Tìm file <b>Program.cs</b>", "tìm ra file"), ("Đọc hiểu code có sẵn", "đọc hiểu hai dòng")]},
        {"type": "slides", "slug": "nhac-lai", "kicker": "Bài trước: cài .NET SDK + Rider", "steps": [
            {"t": 0.3, "html": '<div class="flex" style="height:100%;align-items:stretch"><div class="col" style="width:560px;justify-content:center"><div class="card mid"><span><b>.NET SDK</b> · người phiên dịch</span></div><div class="card mid"><span><b>Rider</b> · nơi viết code</span></div></div><div style="flex:1" id="w">' + WELCOME + '</div></div>',
             "reveal": [("#w", "khi mở")]}]},
        {"type": "slides", "slug": "van-de", "kicker": "Đặt vấn đề", "steps": [
            {"t": 0.3, "html": '<div class="col" style="height:100%;justify-content:center"><p class="big"><span>Code phải nằm trong một <b>file</b>, file nằm trong một <b>thư mục</b>.</span></p></div>'},
            {"cue": "bạn có thể hình dung", "html": '<div class="flex" style="height:100%;gap:60px"><div class="card" style="width:520px;height:440px;background:#f5d98b;box-shadow:12px 12px 0 var(--ink)"><p class="kicker"><span>Project</span></p><p class="big" style="margin-top:20px"><span>HocCSharp</span></p></div>'
             '<div class="col" style="gap:16px"><div class="card mid" id="f1"><span>HocCSharp.csproj</span></div><div class="card mid" id="f2"><span>…</span></div><div class="card big" id="f3" style="background:var(--accent)"><span>Program.cs</span></div></div></div>',
             "reveal": [("#f1", "nhiều tờ giấy"), ("#f2", "mỗi tờ"), ("#f3", "quan trọng nhất")]}]},
        {"type": "rows", "slug": "tu-moi", "kicker": "Project, solution và mẫu Console", "mono": False, "aw": 340, "af": 40, "head": ["Từ", "Nghĩa"],
         "rows": [{"a": "Project", "b": "Thư mục chứa chương trình của bạn", "cue": "project là thư mục"},
                  {"a": "Solution", "b": "Cái hộp chứa một hoặc nhiều project", "cue": "solution là cái hộp"},
                  {"a": "Mẫu Console", "b": "Loại chương trình chạy trong cửa sổ chữ", "cue": "khi tạo project"},
                  {"a": "Program.cs", "b": "File bạn viết code (.cs = C#)", "cue": "cuối cùng"}]},
        {"type": "guess", "slug": "doan", "kicker": "Đoán trước", "code": C2, "output": OUT, "layout": "stack",
         "ask": ("Dòng nào in ra chữ, và in ra chữ gì?", "hãy đoán")},
        {"type": "code", "slug": "hai-dong", "kicker": "Giải thích hai dòng có sẵn", "code": C2, "output": OUT, "layout": "stack",
         "steps": [{"cue": "chỉ có dòng thứ hai", "line": 1, "out": "all"},
                   {"cue": "dòng thứ nhất bắt đầu", "line": 0, "note": "<code>//</code> → <b>chú thích</b>: ghi chú cho người đọc, <span class='hl'>máy bỏ qua</span>."},
                   {"cue": "dòng thứ hai là chỉ dẫn", "line": 1, "note": "Dòng 2 → <b>chỉ dẫn in chữ</b>, giữ lại để sửa ở bài sau."}]},
        {"type": "code", "slug": "chu-thich", "kicker": "Chú thích dùng để làm gì", "code": ['// In loi chao', 'Console.WriteLine("Hello, World!"); // dong nay in chu'], "layout": "stack",
         "steps": [{"cue": "trên một dòng riêng", "line": 0}, {"cue": "ở cuối một dòng code", "line": 1},
                   {"cue": "máy chỉ đọc phần trước", "line": -1, "note": "Máy chỉ đọc phần <b>trước</b> <code>//</code>; phần sau là lời nhắn cho bạn."},
                   {"cue": "trong khóa học", "note": "Trong khóa này, chú thích thường <span class='hl'>đánh dấu chỗ bạn cần viết code</span>."}]},
        {"type": "code", "slug": "thu-sua", "kicker": "Thử thay đổi · xóa dòng chú thích", "variants": [C2, [C2[1]]], "output": OUT, "split": 0.62,
         "steps": [{"cue": "mình thử xóa", "v": 1}, {"cue": "không thay đổi gì", "out": "all"},
                   {"cue": "ngược lại", "note": "Xóa dòng chú thích: không đổi gì. Xóa dòng <code>Console.WriteLine</code>: <span class='hl'>không in gì</span>."}]},
        {"type": "cards", "slug": "loi", "kicker": "Trước khi làm bài", "heading": "Ba lỗi hay gặp", "cards": [
            {"title": "Không thấy mẫu Console", "body": "Kiểm tra đã cài .NET SDK; đóng mở lại Rider; tìm trong nhóm .NET / .NET Core", "bk": "Cách xử lý", "cue": "thứ nhất", "bcue": "bạn kiểm tra"},
            {"title": "Ô Framework trống, không có net10.0", "body": "Rider chưa thấy .NET SDK: cài .NET rồi khởi động lại Rider", "bk": "Cách xử lý", "cue": "thứ hai", "bcue": "nghĩa là"},
            {"title": "Không thấy khung Explorer", "body": "Bấm <b>Alt + 1</b>; bấm mũi tên cạnh tên project để mở rộng", "bk": "Cách xử lý", "cue": "thứ ba", "bcue": "bạn bấm phím"}]},
        {"type": "slides", "slug": "lam-mau", "kicker": "Làm mẫu trong Rider", "steps": [
            {"cue": "bước một", "label": "Màn hình chào: New Solution", "html": WELCOME},
            {"cue": "bước hai", "label": "Chọn mẫu Console", "html": wizard(0, "")},
            {"cue": "bước ba", "label": "Tên HocCSharp, net10.0", "html": wizard(0)},
            {"cue": "bước bốn", "label": "Bấm Create, chờ", "html": wizard(0, extra='<span class="sm" style="margin-right:20px">Đang tạo… 1–2 phút lần đầu</span>')},
            {"cue": "bước năm", "label": "Explorer → Program.cs", "html": EXPLORER},
            {"cue": "bước sáu", "label": "Tên viết liền, không dấu cách", "html": wizard(0, 'Hoc<span style="background:#ff6b6b;padding:0 6px"> </span>CSharp') , "next_fix": True},
            {"cue": "vì vậy mình quay lại", "html": wizard(0)}]},
        {"type": "exercise", "slug": "bai-tap", "reqs": [("☐ Tạo solution HocCSharp từ mẫu Console", "bạn tự tạo"), ("☐ Mở được file Program.cs", "mở được file"), ("☐ Chỉ ra dòng chú thích và dòng in chữ", "và tự chỉ ra")],
         "sol": "bài tập 0.3"},
        {"type": "summary", "slug": "tong-ket", "aw": 240, "rows": [("Project", "thư mục chứa chương trình", "tóm lại"), ("Program.cs", "nơi viết code", "code nằm trong"),
                                                              ("//", "chú thích, máy bỏ qua", "và dòng bắt đầu")],
         "hw": [("Bài tập", "0.3 Tạo project HocCSharp", "tóm lại", "exercise"), ("Bài sau", "Chạy rồi thay đổi", "hẹn gặp bạn", "next_lesson")]},
    ],
}
