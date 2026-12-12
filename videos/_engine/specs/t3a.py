# Level 3 · Bài 1 — Toán tử số học (t3a)
from helpers import *
C5 = ['int a = 17, b = 5;'] + ['Console.WriteLine(a %s b);' % o for o in "+-*/%"]
PR = ['Console.WriteLine($"{a} %s {b} = {a %s b}");' % (o, o) for o in "+-*/%"]
R0 = ['int a = 17, b = 5;'] + PR
OUT5 = ["17 + 5 = 22", "17 - 5 = 12", "17 * 5 = 85", "17 / 5 = 3", "17 % 5 = 2"]
TB = ['double tb = a / b;', 'Console.WriteLine(tb);']
def keo(n, y=False):
    return "".join('<i style="width:40px;height:40px;border-radius:50%%;background:%s;border:4px solid var(--ink);display:inline-block"></i>' % ("var(--accent)" if y else "#f08a6b") for _ in range(n))
KEO = col('<p class="big" id="q"><span>17 cái kẹo, chia đều cho 5 bạn</span></p>',
          '<div class="flex" style="gap:26px">%s<div id="du" class="card" style="padding:22px;text-align:center;border-style:dashed"><div style="display:flex;gap:8px;justify-content:center">%s</div><p class="mid" style="margin-top:14px"><span class="y">dư 2</span></p></div></div>' % (
              "".join('<div class="card" id="g%d" style="padding:22px;text-align:center"><div style="display:flex;gap:8px">%s</div><p class="mid" style="margin-top:14px"><span>Bạn %d</span></p></div>' % (i, keo(3), i + 1) for i in range(5)), keo(2, True)),
          '<p class="big" id="r"><span>Mỗi bạn <span class="y">3 cái</span>, dư <span class="y">2 cái</span></span></p>', '<p class="mid" id="s"><span>Làm sao để máy tính ra được cả hai con số đó?</span></p>', gap=48)
def d3(id, txt, on):
    return '<div id="%s" class="flex" style="gap:14px">%s</div>' % (id, "".join('<div style="width:110px;height:130px;border:4px solid var(--ink);border-radius:12px;display:flex;align-items:center;justify-content:center;font:700 80px var(--mono);background:%s"><span>%s</span></div>' % ("var(--accent)" if i in on else "var(--paper)", c) for i, c in enumerate(txt)))
def drow(id, code, txt, on, res):
    return '<div id="%s" class="flex" style="gap:50px"><code style="width:430px;font-size:44px"><span>%s</span></code>%s<span class="arrow">→</span><span class="big" style="font-family:var(--mono);font-size:70px"><span>%s</span></span></div>' % (id, code, d3(id + "d", txt, on), res)
DIG = col('<p class="big"><span><code class="m">int n = 472;</code></span></p>', drow("d1", "n % 10", "472", (2,), "2"), drow("d2", "n / 10", "472", (0, 1), "47"), drow("d3", "n / 10 % 10", "47", (1,), "7"),
          '<p class="mid" id="d4"><span><code class="m">n % 2 == 0</code> → True: n là <span class="y">số chẵn</span> (so sánh <code class="m">==</code> học kỹ ở Level 5)</span></p>', gap=24)
SPEC = {
    "dir": "bai-3-1-toan-tu-so-hoc", "script_dir": "Level 03 - Bai hoc 1 - Toan tu so hoc",
    "lesson": {"label": "Level 3 · Bài 1", "title": "Toán tử số học", "exercise": "Bài tập 3.1 và 3.2", "homework": "3.3 Đổi giây sang giờ:phút:giây (bắt buộc) · 3.4 Tổng chữ số", "next": "Gán kết hợp, ++/-- và Math"},
    "rail": ["Mở đầu", "Nhắc lại", "Vấn đề", "Năm toán tử", "Đoán", "Bẫy chia", "Ưu tiên", "Tách chữ số", "Lỗi hay gặp", "Làm mẫu", "Bài tập", "Tổng kết"],
    "scenes": [
        {"type": "title", "slug": "mo-dau", "goals": [("Cộng, trừ, nhân, chia, chia lấy dư", "làm toán"), ("Tránh bẫy chia số nguyên", "có một cái bẫy"), ("Tách các chữ số của một số", "mình sẽ chỉ")]},
        {"type": "code", "slug": "nhac-lai", "kicker": "Nhắc lại Level 2", "code": ['int soBan = 3;', 'Console.WriteLine($"Con {soBan} ban, gap doi la {soBan * 2}");'], "output": ["Con 3 ban, gap doi la 6"], "layout": "stack", "labels": False,
         "steps": [{"cue": "điền giá trị biến", "out": 1}, {"cue": "trong ngoặc nhọn có thể", "line": 1, "note": "<code>{soBan * 2}</code> → <span class='y'>3 * 2 = 6</span>"}]},
        {"type": "slides", "slug": "van-de", "kicker": "Đặt vấn đề · bài toán chia kẹo", "steps": [{"t": 0.3, "html": KEO, "reveal": [("#g0", "chia đều cho"), ("#g1", 4.6), ("#g2", 4.8), ("#g3", 5.0), ("#g4", 5.2), ("#r", "bạn biết ngay"), ("#du", "dư 2 cái"), ("#s", "câu hỏi là")]}]},
        {"type": "code", "slug": "nam-toan-tu", "kicker": "Năm toán tử số học", "code": C5, "output": ["22", "12", "85", "3", "2"], "split": 0.62, "labels": False, "outtitle": "Kết quả",
         "steps": [{"cue": "dấu cộng", "line": 1, "out": 1}, {"cue": "dấu trừ", "line": 2, "out": 2}, {"cue": "phép nhân", "line": 3, "out": 3, "note": "Nhân dùng dấu sao <code>*</code>"}, {"cue": "phép chia", "line": 4, "out": 4, "note": "Chia dùng gạch chéo <code>/</code>"},
                   {"cue": "dấu phần trăm", "line": 5, "note": "<code>%</code> không phải phần trăm, mà là <span class='y'>chia lấy dư</span>"}, {"cue": "kết quả là 2", "out": 5, "note": "17 chia 5 được 3, <span class='y'>dư 2</span>"},
                   {"cue": "để ý dòng đầu", "line": 0, "note": "Nhiều biến cùng kiểu trên một dòng, cách nhau bằng dấu phẩy."}, {"cue": "vậy bài toán", "line": [4, 5], "note": "Chia kẹo: <code>a / b</code> = mỗi bạn <b>3</b> cái · <code>a % b</code> = dư <b>2</b> cái"}]},
        {"type": "guess", "slug": "doan", "kicker": "Đoán trước", "code": ['Console.WriteLine(17 / 5);', 'Console.WriteLine(17.0 / 5);'], "output": ["3", "3.4"], "ask": ("Hai dòng in ra có giống nhau không?", "bạn đoán hai dòng")},
        {"type": "code", "slug": "bay-chia", "kicker": "Bẫy chia số nguyên và ép kiểu", "variants": [['Console.WriteLine(17 / 5);', 'Console.WriteLine(17.0 / 5);'], ['int total = 7, count = 2;', 'Console.WriteLine(total / count);', 'Console.WriteLine((double)total / count);']], "outs": [["3", "3.4"], ["3", "3.5"]], "split": 0.66, "labels": False,
         "steps": [{"cue": "dòng một in 3", "line": 0, "out": 1}, {"cue": "dòng hai in 3", "line": 1, "out": 2}, {"cue": "khi chia hai số", "line": 0, "note": "<code>int / int</code> → <code>int</code>: <span class='y'>bỏ hẳn phần lẻ</span>, không làm tròn (3.4 → 3)"},
                   {"cue": "muốn có kết quả", "line": 1, "note": "Ít nhất một trong hai số phải là <code>double</code>."}, {"cue": "nhưng khi hai số", "v": 1, "ov": 1, "line": 1, "out": 1, "note": "Hai biến <code>int</code>: vẫn mất phần lẻ."},
                   {"cue": "bạn dùng ép kiểu", "line": 2, "note": "<code>(double)total</code>: coi 7 là <b>7.0</b> trước khi chia."}, {"cue": "vậy double total", "out": 2, "note": "<code>(double)total / count</code> → <span class='y'>3.5</span>"}]},
        {"type": "code", "slug": "uu-tien", "kicker": "Thứ tự ưu tiên", "code": ['Console.WriteLine(2 + 3 * 4);', 'Console.WriteLine((2 + 3) * 4);'], "output": ["14", "20"], "split": 0.66, "labels": False,
         "steps": [{"cue": "nhân chia và chia", "note": "<code>( )</code> trước tất cả &nbsp;→&nbsp; <code>* / %</code> trước &nbsp;→&nbsp; <code>+ -</code> sau"}, {"cue": "2 cộng 3 nhân", "line": 0, "note": "2 + <span class='y'>3 * 4</span> → 2 + <span class='y'>12</span>"}, {"cue": "ra 14", "out": 1, "note": "2 + 12 = <span class='y'>14</span>"},
                   {"cue": "muốn cộng trước", "line": 1, "note": "<span class='y'>(2 + 3)</span> * 4 → <span class='y'>5</span> * 4"}, {"cue": "ra 20", "out": 2}, {"cue": "lời khuyên", "line": -1, "note": "Khi không chắc, <span class='y'>cứ thêm ngoặc</span>: đúng thứ tự và dễ đọc."}]},
        {"type": "slides", "slug": "tach-chu-so", "kicker": "Tách chữ số bằng % và /", "steps": [{"t": 0.3, "html": DIG, "reveal": [("#d1", "n phần trăm 10"), ("#d2", "còn n chia 10"), ("#d3", "lấy n chia 10"), ("#d4", "một mẹo nữa")]}]},
        {"type": "cards", "slug": "loi", "kicker": "Trước khi làm bài", "heading": "Ba lỗi hay gặp", "cards": [
            {"title": "Kết quả chia mất phần lẻ", "code": ["total / count  // 3"], "body": "Cả hai vế là int → ép <code>(double)</code> một vế.", "cue": "thứ nhất"},
            {"title": "Kết quả sai thứ tự tính", "code": ["2 + 3 * 4    // 14"], "body": "Thêm ngoặc tròn <code>( )</code>.", "cue": "thứ hai"},
            {"title": "Gán double vào int báo lỗi", "code": ["int kq = 17.0 / 5;"], "body": "Kết quả là double → đổi biến thành <code>double</code>.", "cue": "thứ ba"}]},
        {"type": "rider", "slug": "lam-mau", "project": "HocCSharp", "variants": [['int soBan = 3;', 'Console.WriteLine(soBan);'], [''], R0, R0 + TB, R0 + TB + ['int kq = 17.0 / 5;'], R0 + ['double tb = (double)a / b;', TB[1]]],
         "runs": [OUT5, OUT5 + ["3"], OUT5 + ["3.4"]],
         "steps": start() + [T(2, "bước hai", 16, "Hai biến a, b và năm lệnh in"), {"cue": "ví dụ ngoặc nhọn", "box": (1, 20, 41), "hold": 6}, {"cue": "bước ba", "label": "Shift + F10: năm dòng kết quả"}, run("bấm Shift"),
                   T(3, "bước bốn", 5, "double tb = a / b;", closerun=True), {"cue": "kết quả là 3", "run": 1, "call": "Chia giữa hai số int xong trước → phần lẻ đã mất", "chold": 9},
                   T(4, "bước năm", 3, "Cố ý gõ int kq = 17.0 / 5;", closerun=True), {"cue": "Rider gạch đỏ", "err": (8, 9, 17), "call": "Không thể chuyển <code>double</code> sang <code>int</code>", "chold": 4}, {"cue": "mình xóa dòng", "v": 3, "fix": True},
                   {"cue": "bước sáu", "label": "Sửa thành (double)a / b", "v": 5, "box": (6, 12, 21), "hold": 5}, run("chạy lại", 2), {"cue": "hoặc 3 phẩy 4", "call": "Máy đặt vùng Việt Nam in <b>3,4</b>: không phải lỗi", "chold": 4}]},
        {"type": "exercise", "slug": "bai-tap", "expect": ["20 + 6 = 26", "20 - 6 = 14", "20 * 6 = 120", "20 / 6 = 3", "20 % 6 = 2"], "expect_cue": "in ra năm dòng", "expect_label": "Mẫu bài 3.1",
         "reqs": [("Bài 3.1 Máy tính mini: <code>a = 20</code>, <code>b = 6</code>, in năm dòng theo mẫu", "bài tập 3.1"), ("Bài 3.2 Bẫy chia: <code>int total = 7; int count = 2; double avg = total / count;</code>", "bài tập 3.2"), ("<code>avg</code> bằng bao nhiêu? Chọn một trong bốn đáp án", "cho biết biến")],
         "sol": "từng bài tập", "stop_cue": "bạn tạm dừng", "rf": 32},
        {"type": "summary", "slug": "tong-ket", "aw": 420, "rows": [("+ - * / %", "Năm toán tử, <code>%</code> là chia lấy dư", "tóm lại"), ("int / int", "Bỏ phần lẻ → ép <code>(double)</code> một vế", "chia hai số nguyên"), ("* / % → + -", "Nhân chia trước, cộng trừ sau, thêm ( ) khi cần", "nhân chia tính trước"), ("n % 10 · n / 10", "Chữ số cuối · bỏ chữ số cuối", "và cứ thêm ngoặc")],
         "hw": [("Bài tập", "3.1 Máy tính mini · 3.2 Bẫy chia số nguyên", "sau hai bài tập", "exercise"), ("Về nhà", "3.3 Đổi giây sang giờ:phút:giây (bắt buộc) · 3.4 Tổng chữ số", "bạn làm bài về nhà", "homework"), ("Bài sau", "Gán kết hợp, ++/-- và Math", "hẹn gặp bạn", "next_lesson")]},
    ],
}
