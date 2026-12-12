# Level 3 · Bài 2 — Gán kết hợp, ++/-- và Math (t3b)
from helpers import *
X = ['int x = 10;', 'x += 5;', 'x -= 3;', 'x *= 2;', 'x /= 4;']
def hop(v):
    return ["x = %s" % i for i in v]
MATH = [("Math.Sqrt(16)", "căn bậc hai", "4", "Math chấm Sqrt là"), ("Math.Pow(2, 10)", "lũy thừa: 2 mũ 10", "1024", "Math chấm Pow là"), ("Math.Abs(-7)", "trị tuyệt đối: bỏ dấu âm", "7", "Math chấm Abs là"),
        ("Math.Round(3.456, 2)", "làm tròn, giữ 2 chữ số sau dấu chấm", "3.46", "Math chấm Round là"), ("Math.Max(3, 9)", "số lớn hơn", "9", "Math chấm Max"), ("Math.Min(3, 9)", "số nhỏ hơn", "3", "Math chấm Min")]
R2 = ['int x = 10;', 'x += 5;', 'x *= 2;', 'x++;', 'Console.WriteLine(x);']
C = ['double c = Math.Sqrt(16);', 'Console.WriteLine(c);']
E = ['int r = Math.Sqrt(16);']; EF = ['double r = Math.Sqrt(16);', 'Console.WriteLine(Math.Round(3.456, 2));']
SPEC = {
    "dir": "bai-3-2-gan-ket-hop-tang-giam-va-math", "script_dir": "Level 03 - Bai hoc 2 - Gan ket hop tang giam va Math",
    "lesson": {"label": "Level 3 · Bài 2", "title": "Gán kết hợp, ++/-- và Math", "exercise": "Bài tập 3.5: Định lý Pytago", "homework": "3.6 Theo dấu biến", "next": "Level 4: Nhập dữ liệu từ bàn phím"},
    "rail": ["Mở đầu", "Nhắc lại", "Vấn đề", "Gán kết hợp", "Đoán", "++ và --", "Math", "Thử đổi", "Lỗi hay gặp", "Làm mẫu", "Bài tập", "Tổng kết"],
    "scenes": [
        {"type": "title", "slug": "mo-dau", "goals": [("Viết phép tính trên biến gọn hơn", "cách viết tắt"), ("Tăng, giảm 1 nhanh", "cách tăng giảm"), ("Dùng các hàm toán có sẵn", "và thư viện Math")]},
        {"type": "code", "slug": "nhac-lai", "kicker": "Nhắc lại bài trước", "code": ['int a = 17, b = 5;', 'Console.WriteLine(a / b);', 'Console.WriteLine((double)a / b);'], "output": ["3", "3.4"], "split": 0.66, "labels": False,
         "steps": [{"cue": "nên 17 chia 5", "line": 1, "out": 1, "note": "Chia hai số nguyên: bỏ phần lẻ."}, {"cue": "muốn ra 3", "line": 2, "out": 2, "note": "Ép một vế sang <code>double</code>."}, {"cue": "còn dấu phần trăm", "line": -1, "note": "<code>%</code> là chia lấy dư."}]},
        {"type": "code", "slug": "van-de", "kicker": "Đặt vấn đề", "code": ['int diem = 10;', 'diem = diem + 5;'], "maxfs": 64,
         "steps": [{"cue": "hãy nhìn dòng", "line": 1}, {"cue": "trong toán học", "note": "“diem bằng diem cộng 5? Toán học đâu có vậy!”", "x": True}, {"cue": "nhưng trong lập trình", "note": "Dấu <code>=</code> nghĩa là <span class='y'>cất vào</span>, không phải “bằng nhau”."}, {"cue": "và có cách nào", "note": "Có cách viết <b>ngắn hơn</b> không?"}]},
        {"type": "code", "slug": "gan-ket-hop", "kicker": "Gán kết hợp", "variants": [['int diem = 10;', 'diem = diem + 5;'], X], "outs": [["diem = 10", "diem = 15"], hop([10, 15, 12, 24, 6])], "outtitle": "Trong hộp", "labels": False, "split": 0.56,
         "steps": [{"cue": "máy luôn tính", "line": 1, "note": "1. Tính <b>vế phải</b> trước &nbsp; 2. Cất kết quả vào biến ở <b>vế trái</b>"}, {"cue": "lấy giá trị hiện tại", "out": 1}, {"cue": "từ 10 thành 15", "out": 2},
                   {"cue": "x cộng bằng 5", "v": 1, "ov": 1, "line": 1, "note": "<code>x += 5;</code> y hệt <code>x = x + 5;</code>"}, {"cue": "tương tự với", "line": [2, 3, 4], "note": "Tương tự: <code>-=</code> &nbsp;<code>*=</code> &nbsp;<code>/=</code> &nbsp;<code>%=</code>"},
                   {"cue": "x bắt đầu là 10", "line": 0, "out": 1, "note": ""}, {"cue": "cộng bằng 5 thành", "line": 1, "out": 2, "note": "x = 10 + 5"}, {"cue": "trừ bằng 3", "line": 2, "out": 3, "note": "x = 15 - 3"}, {"cue": "nhân bằng 2", "line": 3, "out": 4, "note": "x = 12 * 2"}, {"cue": "chia bằng 4", "line": 4, "out": 5, "note": "x = 24 / 4"}]},
        {"type": "guess", "slug": "doan", "kicker": "Đoán trước", "code": ['int x = 4;', 'x += 6;', 'x *= 2;', 'x--;'], "output": ["x = 19"], "labels": False, "ask": ("Sau bốn dòng, x bằng bao nhiêu? Dòng cuối cứ đoán theo cảm nhận.", "bạn thử đoán")},
        {"type": "code", "slug": "tang-giam", "kicker": "Tăng giảm một: ++ và --", "code": ['int x = 4;', 'x += 6;', 'x *= 2;', 'x--;'], "output": hop([4, 10, 20, 19]), "outtitle": "Bảng theo dõi", "split": 0.5,
         "steps": [{"cue": "x bắt đầu là 4", "line": 0, "out": 1}, {"cue": "cộng bằng 6", "line": 1, "out": 2}, {"cue": "nhân bằng 2", "line": 2, "out": 3}, {"cue": "dòng cuối", "line": 3, "note": "<code>x--</code>: giảm x đi đúng <span class='y'>1</span>"}, {"cue": "20 giảm 1", "out": 4},
                   {"cue": "ngược lại", "note": "<code>x++</code>: tăng x thêm <span class='y'>1</span>"}, {"cue": "tăng giảm 1 là", "line": -1, "note": "Rất hay dùng để đếm. Level 6 (vòng lặp) sẽ gặp <code>++</code> liên tục."}]},
        {"type": "rows", "slug": "math", "kicker": "Thư viện Math · hộp dụng cụ có sẵn", "aw": 620, "head": ("Math . tên dụng cụ ( số )", "Làm gì", "Kết quả"), "rows": [{"a": a, "b": b, "c": c, "cue": q} for a, b, c, q in MATH], "note": ("Hàm thường trả về <code>double</code> → cất vào biến double", "các hàm này thường")},
        {"type": "code", "slug": "thu-doi", "kicker": "Thử thay đổi · diện tích hình vuông", "variants": [['double canh = 5;', 'double dienTich = Math.Pow(canh, 2);', 'Console.WriteLine(dienTich);'], ['double canh = 1.5;', 'double dienTich = Math.Pow(canh, 2);', 'Console.WriteLine(dienTich);']], "outs": [["25"], ["2.25"]], "layout": "stack", "labels": False,
         "steps": [{"cue": "bằng Math chấm Pow", "line": 1}, {"cue": "bạn đoán kết quả", "note": "Đoán: kết quả là bao nhiêu?"}, {"cue": "là 25", "out": 1, "note": "5 mũ 2 = 25"}, {"cue": "giờ đổi cạnh", "v": 1, "line": 0, "note": ""}, {"cue": "kết quả là 2", "ov": 1, "out": 1}, {"cue": "thay số đầu vào", "line": -1, "note": "Đổi số đầu vào, kết quả tự đổi theo: <span class='y'>không sửa công thức</span>."}]},
        {"type": "cards", "slug": "loi", "kicker": "Trước khi làm bài", "heading": "Ba lỗi hay gặp", "cards": [
            {"title": "Gõ math.sqrt báo lỗi", "code": ["math.sqrt(16)"], "body": "Viết hoa chữ M và chữ S: <code>Math.Sqrt</code>", "cue": "thứ nhất"},
            {"title": "Cất Math.Sqrt vào int báo lỗi", "code": ["int r = Math.Sqrt(16);"], "body": "Kết quả là double → dùng biến <code>double</code>.", "cue": "thứ hai"},
            {"title": "Viết 2^10 ra kết quả lạ", "code": ["2 ^ 10           // 8", "Math.Pow(2, 10)  // 1024"], "body": "<code>^</code> không phải lũy thừa trong C#. Dùng <code>Math.Pow(2, 10)</code>.", "cue": "thứ ba"}]},
        {"type": "rider", "slug": "lam-mau", "project": "HocCSharp", "variants": [['int a = 17, b = 5;', 'Console.WriteLine(a / b);'], [''], R2, R2 + ['Math.'], R2 + ['Math.Sqrt'], R2 + C, R2 + C + E, R2 + C + EF],
         "runs": [["31"], ["31", "4"], ["31", "4", "3.46"]],
         "steps": start() + [T(2, "bước hai", 9, "int x = 10; rồi +=, *=, ++ và in x"), {"cue": "trước khi chạy", "call": "Tự tính: 10 → 15 → 30 → 31", "chold": 6}, run("chạy lên"),
                   T(3, "bước ba", 1, "Gõ Math. và chọn hàm từ danh sách", closerun=True, zoom=(5, 6, 1.4)), {"cue": "Rider hiện danh sách", "call": "Abs · Max · Min · Pow · Round · <b>Sqrt</b> …", "chold": 4.5}, T(4, "gõ thêm", 1.2), {"cue": "bấm Enter", "keys": (["Enter"], "Chọn Sqrt")},
                   T(5, "bước bốn", 4, "double c = Math.Sqrt(16);", frm=2, zoom=0), {"cue": "ra 4", "run": 1}, T(6, "bước năm", 3, "Cố ý gõ int r = Math.Sqrt(16);", closerun=True), {"cue": "Rider gạch đỏ", "err": (7, 8, 21), "call": "Không thể chuyển <code>double</code> sang <code>int</code>, dù kết quả nhìn như số nguyên", "chold": 5},
                   {"cue": "bước sáu", "label": "Đổi int thành double, thêm Math.Round", "v": 7, "type": True, "from_v": 6, "span": 4, "fix": True}, {"cue": "ra 3 chấm 46", "run": 2}]},
        {"type": "exercise", "slug": "bai-tap", "expect": ["Canh huyen = 5"], "expect_cue": "cạnh huyền bằng 5", "reqs": [("Hai cạnh góc vuông: <code>a = 3</code>, <code>b = 4</code>", "cho hai cạnh"), ("Cạnh huyền: c = √(a² + b²)", "cạnh huyền bằng căn"), ("Dùng <code>Math.Sqrt</code> và <code>Math.Pow</code>, in ra đúng dòng bên", "bạn dùng")], "sol": "bài tập 3.5", "stop_cue": "bạn tạm dừng"},
        {"type": "summary", "slug": "tong-ket", "aw": 400, "rows": [("x += 5", "nghĩa là <code>x = x + 5</code>", "tóm lại"), ("x++ · x--", "tăng 1 · giảm 1", "cộng cộng tăng một"), ("Math", "Sqrt · Pow · Abs · Round · Max · Min", "và thư viện Math")],
         "hw": [("Bài tập", "3.5 Định lý Pytago", "sau bài tập 3.5", "exercise"), ("Về nhà", "3.6 Theo dấu biến", "bạn làm bài về nhà", "homework"), ("Bài sau", "Level 4: Nhập dữ liệu từ bàn phím", "hẹn gặp bạn", "next_lesson")]},
    ],
}
