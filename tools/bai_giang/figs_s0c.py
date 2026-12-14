"""Hinh cho bai s0c (Tao project dau tien)."""
from hinh_chung import *


def fig_dialog():
    m = "mk-s0c1"
    b = rect(10, 10, 740, 300, PLANE, INK, sw=1.4)
    b += t(30, 36, "New Solution  (hình minh họa đơn giản, giao diện thật có thể khác chút ít)", 13, MUT, "start", 600)
    # cot mau
    b += rect(26, 52, 170, 240, BG)
    for i, n in enumerate(["Console", "Class Library", "ASP.NET Core Web", "Unit Test"]):
        y = 80 + i * 32
        if i == 0:
            b += rect(34, y - 20, 154, 28, "var(--accent-soft)", AC, rx=6, sw=1.6)
        b += t(46, y, n, 13.5, AC if i == 0 else MUT, "start", 700 if i == 0 else 400)
    b += num(206, 60, 1, ORG)
    # o nhap
    fields = [("Solution name", "HocCSharp", 2), ("Location", "D:\\HocCSharp", 3), ("Framework", "net10.0", 4)]
    for i, (lab, val, n) in enumerate(fields):
        y = 80 + i * 56
        b += t(236, y, lab, 13, MUT, "start", 600)
        b += rect(236, y + 8, 380, 30, BG, INK, rx=6, sw=1.2)
        b += t(248, y + 29, val, 14, INK, "start", 500, True)
        b += num(636, y + 23, n, ORG)
    b += rect(620, 256, 110, 36, AC, AC, rx=8)
    b += t(675, 280, "Create", 14, BG, weight=700)
    b += num(604, 274, 5, ORG)
    return svg(760, 320, b, "Hộp thoại New Solution: chọn mẫu Console, đặt tên HocCSharp, chọn thư mục, chọn net10.0, bấm Create", m)


def fig_nest():
    m = "mk-s0c2"
    b = rect(10, 10, 420, 230, PLANE, INK, sw=1.4)
    b += t(26, 36, "Solution: HocCSharp", 14, INK, "start", 700)
    b += t(26, 54, "(cả \"tủ hồ sơ\", có thể chứa nhiều project)", 12, MUT, "start")
    b += rect(40, 70, 370, 150, BG, AC, sw=1.6)
    b += t(56, 94, "Project: HocCSharp", 14, AC, "start", 700)
    b += t(56, 112, "(một chương trình, một \"ngăn kéo\")", 12, MUT, "start")
    b += rect(70, 128, 150, 74, "var(--accent-soft)", AC, sw=1.6)
    b += t(145, 160, "Program.cs", 14, AC, weight=700, mono=True)
    b += t(145, 182, "bạn viết code ở đây", 11.5, INK)
    b += rect(236, 128, 158, 74, PLANE, LINE)
    b += t(315, 160, "HocCSharp.csproj", 12, MUT, mono=True)
    b += t(315, 182, "cài đặt, không cần mở", 11.5, MUT)
    # cay Explorer
    b += rect(460, 10, 290, 230, BG, INK, sw=1.4)
    b += t(476, 36, "Explorer (Alt + 1)", 13, MUT, "start", 600)
    rows = [("▾ HocCSharp", 0, INK, 600), ("▾ HocCSharp", 1, INK, 600), ("  Dependencies", 2, MUT, 400), ("  Program.cs", 2, AC, 700)]
    for i, (s, ind, c, w) in enumerate(rows):
        b += t(480 + ind * 20, 72 + i * 30, s.replace(" ", "&#160;"), 13.5, c, "start", w)
    b += rect(510, 143, 124, 27, "none", AC, rx=6, sw=2)
    b += t(605, 208, "bấm đúp để mở", 12.5, AC, "middle", 700)
    b += t(380, 262, "Trái: cách các phần lồng vào nhau.  Phải: cách Rider hiện chúng trong khung Explorer.", 12.5, MUT)
    return svg(760, 274, b, "Solution chứa Project, Project chứa file Program.cs; khung Explorer hiện cây thư mục, bấm đúp Program.cs để mở", m)


FIGS = dict(dialog=fig_dialog, nest=fig_nest)
