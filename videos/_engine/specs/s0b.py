# Level 0 · Bài 2 — Cài công cụ trên Windows (s0b)
CODE = ['Console.WriteLine("Xin chao!");', 'Console.WriteLine("Toi dang hoc C#");']
OUT = ["Xin chao!", "Toi dang hoc C#"]

def browser(url, body):
    return ('<div class="mock" style="height:100%%"><div class="tb"><i></i><i></i><i></i><span style="margin-left:16px;background:#fff;border:2px solid #bbb;border-radius:8px;padding:2px 16px;font:500 22px var(--mono)">%s</span></div>'
            '<div class="bd">%s</div></div>') % (url, body)

def dialog(title, body):
    return ('<div class="mock" style="width:1100px;margin:30px auto 0"><div class="tb"><span>%s</span></div><div class="bd" style="padding:34px 40px">%s</div></div>') % (title, body)

def term(lines):
    return '<div class="term" style="height:100%%"><span>%s</span></div>' % lines

DOTNET_PAGE = browser("dotnet.microsoft.com/download",
    '<p class="big" style="font-size:44px"><span>Download .NET</span></p><div class="flex" style="margin-top:30px;align-items:stretch">'
    '<div class="card" id="sdk" style="flex:1"><p class="mid"><span><b>.NET 10.0</b> · Long Term Support</span></p><p class="sm" style="margin-top:10px"><span>SDK 10.0.403 · Windows x64</span></p><div style="margin-top:24px"><span class="btn">Download .NET SDK x64</span></div></div>'
    '<div class="card" id="rt" style="flex:1;opacity:.45"><p class="mid"><span style="text-decoration:line-through">Runtime</span></p><p class="sm" style="margin-top:10px"><span>chỉ để chạy chương trình người khác viết</span></p></div></div>')
INSTALLER = dialog("Microsoft .NET SDK 10.0 Installer",
    '<p class="mid"><span>Cài đặt .NET SDK</span></p><div style="margin:30px 0;height:26px;border:3px solid var(--ink);border-radius:13px;overflow:hidden"><div id="bar" style="height:100%;width:100%;background:#2f6fde;transform-origin:left"></div></div>'
    '<div class="flex"><span class="btn" id="ins">Install</span><span class="btn y" id="cls">Close</span></div>')
TERM_OK = term('PS C:\\Users\\ban&gt; <b>dotnet --version</b>\n<span id="ver" style="background:var(--accent);color:var(--ink);padding:0 8px">10.0.403</span>')
RIDER_PAGE = browser("jetbrains.com/rider/download",
    '<p class="big" style="font-size:44px"><span>Download Rider</span></p><p class="sm" style="margin-top:12px"><span>Windows · macOS · Linux</span></p><div style="margin-top:34px"><span class="btn">Download (.exe)</span></div>')
RIDER_SETUP = dialog("JetBrains Rider Setup",
    '<p class="mid"><span>Giữ nguyên các lựa chọn mặc định</span></p><div class="flex" style="margin-top:40px"><span class="btn" id="n1">Next &gt;</span><span class="btn" id="n2">Next &gt;</span><span class="btn y" id="in">Install</span></div>')
LICENSE = dialog("Licenses",
    '<div class="col"><div class="card mid" style="opacity:.5"><span>Paid license</span></div><div class="card mid" id="nc" style="box-shadow:0 0 0 6px var(--accent),0 0 0 9px var(--ink)"><span><b>Non-Commercial Use</b> · miễn phí để học, dự án cá nhân</span></div>'
    '<p class="sm"><span>Đăng nhập tài khoản JetBrains (có thể bằng email) → đồng ý điều khoản</span></p></div>')
WELCOME = ('<div class="mock" style="background:var(--ide-bg);color:var(--ide-text);height:100%"><div class="bd" style="display:flex;flex-direction:column;align-items:center;justify-content:center;height:100%;gap:30px">'
           '<p class="big" style="color:#fff"><span>Welcome to JetBrains Rider</span></p><span class="btn y" id="ns" style="font-size:34px">New Solution</span></div></div>')

SPEC = {
    "dir": "bai-0-2-cai-cong-cu-tren-windows",
    "script_dir": "Level 00 - Bai hoc 2 - Cai cong cu tren Windows",
    "lesson": {"label": "Level 0 · Bài 2", "title": "Cài công cụ trên Windows", "exercise": "Bài 0.2 · Cài xong công cụ",
               "homework": "Bài tập 0.2 trên dashboard", "next": "Tạo project đầu tiên"},
    "rail": ["Mở đầu", "Nhắc lại", "Vấn đề", "Hai công cụ", "Đoán", "Cài .NET", "Cài Rider", "Thử lại", "Lỗi hay gặp", "Làm mẫu", "Bài tập", "Tổng kết"],
    "scenes": [
        {"type": "title", "slug": "mo-dau", "goals": [("<b>.NET SDK</b> · chạy code C#", "hai công cụ"), ("<b>JetBrains Rider</b> · nơi viết và bấm chạy", "và rai đờ")],
         "extra": ("Chỉ làm một lần, khoảng 20–30 phút", "chỉ làm một lần")},
        {"type": "code", "slug": "nhac-lai", "kicker": "Nhắc lại bài trước", "code": CODE, "output": OUT, "split": 0.6,
         "steps": [{"cue": "máy làm lần lượt", "line": 0, "out": 1}, {"cue": "mỗi dòng in ra", "line": 1, "out": 2}, {"cue": "mình cũng xem trước", "line": -1},
                   {"cue": "hôm nay bạn sẽ cài", "note": "Hôm nay: <span class='hl'>cài chính những công cụ đó</span>."}]},
        {"type": "slides", "slug": "van-de", "kicker": "Đặt vấn đề", "steps": [
            {"t": 0.3, "html": '<div class="flex" style="height:100%"><div class="mock" style="width:700px"><div class="tb"><span>ghi-chu.txt</span></div><div class="bd" style="font:400 30px/1.5 var(--mono)"><span>Console.WriteLine("Xin chao!");</span></div></div><div class="big" style="font-size:180px;color:var(--plane2)"><span>?</span></div><div class="card big" style="box-shadow:10px 10px 0 var(--ink)"><span>Máy chỉ coi đó là chữ</span></div></div>'},
            {"cue": "mình cần hai thứ", "html": '<div class="flex" style="height:100%"><div class="card" id="c1" style="flex:1;height:300px;border-style:dashed"><p class="kicker"><span>Công cụ 1</span></p><p class="mid" style="margin-top:20px"><span>Biến code C# thành thứ máy chạy được</span></p></div><div class="card" id="c2" style="flex:1;height:300px;border-style:dashed"><p class="kicker"><span>Công cụ 2</span></p><p class="mid" style="margin-top:20px"><span>Nơi viết code và bấm chạy bằng một nút</span></p></div></div>',
             "reveal": [("#c2", "hai là")]}]},
        {"type": "rows", "slug": "hai-cong-cu", "kicker": "Hai công cụ để làm gì", "mono": False, "aw": 300, "af": 40, "head": ["Công cụ", "Vai trò", "Ví dụ đời thường"],
         "rows": [{"a": "1 · .NET SDK", "b": "Biên dịch và chạy code C#", "c": "Người phiên dịch", "cue": "công cụ thứ nhất"},
                  {"a": "2 · Rider", "b": "Nơi viết code, bấm chạy, xem kết quả", "c": "Cuốn vở và cây bút", "cue": "công cụ thứ hai"}],
         "note": ("Thứ tự: cài <b>.NET SDK trước</b>, Rider sau", "thứ tự cài")},
        {"type": "slides", "slug": "doan", "kicker": "Đoán trước", "steps": [
            {"t": 0.3, "html": '<div class="col" style="height:100%;justify-content:center"><p class="big"><span>Nếu chỉ cài Rider mà quên cài .NET SDK, chuyện gì sẽ xảy ra?</span></p><div class="flex" style="margin-top:40px"><div class="card mid"><span>Rider</span></div><div class="card mid" style="opacity:.3;border-style:dashed"><span>.NET SDK</span></div><div class="big" style="font-size:120px"><span>?</span></div></div></div>'}]},
        {"type": "slides", "slug": "cai-dotnet", "kicker": "Cài và kiểm tra .NET SDK", "steps": [
            {"t": 0.3, "html": '<div class="col" style="height:100%;justify-content:center"><p class="big"><span>Rider không có gì để nhờ chạy code → <span class="hl" id="a">không tạo được chương trình</span>.</span></p><p class="mid"><span>Vì vậy: cài .NET SDK trước.</span></p></div>', "hls": [("#a", 1.0)]},
            {"cue": "bước một", "label": "Tải .NET SDK 10 (Windows x64)", "html": DOTNET_PAGE, "hls": []},
            {"cue": "bước hai", "label": "Install → chờ → Close", "html": INSTALLER},
            {"cue": "bước ba", "label": "Kiểm tra trong terminal", "html": TERM_OK}]},
        {"type": "slides", "slug": "cai-rider", "kicker": "Cài Rider và chọn bản quyền miễn phí", "steps": [
            {"cue": "bước một", "label": "Tải Rider cho Windows", "html": RIDER_PAGE},
            {"cue": "bước hai", "label": "Next → Next → Install", "html": RIDER_SETUP},
            {"cue": "bước ba", "label": "Chọn Non-Commercial Use", "html": LICENSE},
            {"cue": "lưu ý", "html": '<div class="col" style="height:100%;justify-content:center"><div class="card big" style="background:var(--accent)"><span>Bản miễn phí dành cho việc học, không dùng cho công việc kiếm tiền.</span></div></div>'}]},
        {"type": "slides", "slug": "thu-lai", "kicker": "Thử lại để chắc chắn", "steps": [
            {"t": 0.3, "html": '<div class="flex" style="height:100%;align-items:stretch"><div style="flex:1">' + TERM_OK + '</div><div style="flex:1" id="w">' + WELCOME + '</div></div>', "reveal": [("#w", "sau đó mở")]}]},
        {"type": "cards", "slug": "loi", "kicker": "Trước khi làm bài", "heading": "Ba lỗi hay gặp khi cài", "cards": [
            {"title": "dotnet is not recognized", "body": "Đóng terminal mở lại → khởi động lại máy → cài lại đúng bản <b>SDK</b>", "bk": "Cách xử lý", "cue": "thứ nhất", "bcue": "bạn đóng"},
            {"title": "Rider chỉ cho dùng thử 30 ngày", "body": "Help → Manage Licenses… → <b>Non-Commercial use</b>, đăng nhập", "bk": "Cách xử lý", "cue": "thứ hai", "bcue": "bạn vào menu"},
            {"title": "Máy công ty không cho cài", "body": "Cài trên máy cá nhân; tiến độ chuyển bằng <b>Xuất / Nhập</b> ở tab Thống kê", "bk": "Cách xử lý", "cue": "thứ ba", "bcue": "hãy cài trên"}]},
        {"type": "slides", "slug": "lam-mau", "kicker": "Làm mẫu toàn bộ quy trình", "steps": [
            {"cue": "bước một", "label": "Tải .NET SDK", "html": DOTNET_PAGE},
            {"cue": "bước hai", "label": "Cài .NET", "html": INSTALLER},
            {"cue": "bước ba", "label": "Terminal: cố ý gõ sai, rồi gõ lại", "html": term('PS C:\\Users\\ban&gt; <b>dotnet -version</b>\n<span id="er" style="color:#ff6b6b;outline:4px solid #ff6b6b;outline-offset:4px">Unknown option: -version</span>\n<span id="ok">PS C:\\Users\\ban&gt; <b>dotnet --version</b>\n<span style="background:var(--accent);color:var(--ink);padding:0 8px">10.0.403</span></span>'),
             "reveal": [("#ok", "mình gõ lại")]},
            {"cue": "bước bốn", "label": "Tải Rider", "html": RIDER_PAGE},
            {"cue": "bước năm", "label": "Cài Rider", "html": RIDER_SETUP},
            {"cue": "bước sáu", "label": "Mở Rider, Non-Commercial Use", "html": '<div class="flex" style="height:100%;align-items:stretch"><div style="flex:1">' + LICENSE.replace("width:1100px", "width:auto") + '</div><div style="flex:1" id="w2">' + WELCOME + '</div></div>', "reveal": [("#w2", "khi thấy màn hình")]}]},
        {"type": "exercise", "slug": "bai-tap", "reqs": [("☐ Đã cài .NET SDK 10", "có ba ô"), ("☐ Gõ <code>dotnet --version</code> thấy số bắt đầu bằng 10", "gõ lệnh kiểm tra"), ("☐ Đã cài Rider, bản quyền Non-Commercial Use", "và đã cài")],
         "sol": "bài tập 0.2", "stop_cue": "tạm dừng"},
        {"type": "summary", "slug": "tong-ket", "aw": 260, "rows": [(".NET SDK", "phiên dịch và chạy code C#", "tóm lại"), ("Rider", "nơi viết code và bấm chạy", "còn rai đờ"),
                                                              ("1 → 2", "Cài .NET trước, Rider sau; kiểm tra bằng <code>dotnet --version</code>", "trước")],
         "hw": [("Bài tập", "0.2 Cài xong công cụ", "tóm lại", "exercise"), ("Bài sau", "Tạo project đầu tiên", "hẹn gặp bạn", "next_lesson")]},
    ],
}
