"""Hinh SVG cho bai t3b."""
from hinh_chung import *


def fig_assign():
    m = "mk-asg"
    b = ""
    # dong code o tren
    code_x = 360 - 10 * 34 * CW / 2
    parts = [("x", AC), (" = ", INK), ("x + 5", TEAL), (";", INK)]
    cx = code_x
    for s, c in parts:
        b += t(cx, 44, s.replace(" ", "&#160;"), 34, c, "start", 700, True)
        cx += len(s) * 34 * CW
    b += t(code_x + 0.5 * 34 * CW, 74, "③ cất vào đây", 13, AC)
    b += t(code_x + 6.5 * 34 * CW, 74, "① đọc x  ② tính", 13, TEAL)
    # 3 khung buoc
    for i, (title, col) in enumerate([("① Đọc giá trị cũ", TEAL), ("② Tính vế phải", TEAL), ("③ Cất kết quả vào x", AC)]):
        px = 20 + i * 240
        b += f'<rect x="{px}" y="96" width="200" height="160" rx="12" fill="{PLANE}" stroke="{LINE}"/>'
        b += t(px + 100, 122, title, 15, col, weight=700)
    b += box(120, 196, "x", "10")
    b += t(360, 192, "10 + 5", 26, INK, weight=700, mono=True)
    b += t(360, 228, "= 15", 26, TEAL, weight=700, mono=True)
    b += box(600, 196, "x", "15", AC)
    b += f'<g opacity=".7">{t(675, 168, "10", 16, RED, mono=True)}<path d="M664 163L686 163" stroke="{RED}" stroke-width="2"/></g>'
    b += t(675, 186, "bị ghi đè", 11, RED)
    b += arrow(222, 176, 258, 176, m) + arrow(462, 176, 498, 176, m)
    return svg(720, 270, b, "Ba bước máy chạy lệnh x = x + 5: đọc x bằng 10, tính 10 + 5 bằng 15, cất 15 vào x và xóa giá trị cũ", m)


def fig_belt():
    m = "mk-belt"
    vals = ["10", "15", "12", "24", "6", "7", "6"]
    ops = ["+= 5", "-= 3", "*= 2", "/= 4", "++", "--"]
    code = ["int x = 10;", "x += 5;", "x -= 3;", "x *= 2;", "x /= 4;", "x++;", "x--;"]
    b = ""
    step = 124
    for i, v in enumerate(vals):
        cx = 44 + i * step
        last = i == len(vals) - 1
        b += box(cx, 92, "x", v, AC if last else INK, w=72, h=58, vsize=24)
        b += t(cx, 146, f"dòng {i + 1}", 12, MUT)
        b += t(cx, 166, code[i], 12, INK, mono=True)
        if i < len(ops):
            b += t(cx + step / 2, 82, ops[i], 14, TEAL, weight=700, mono=True)
            b += arrow(cx + 38, 98, cx + step - 40, 98, m)
    b += t(416, 22, "Giá trị trong hộp x sau mỗi dòng", 15, INK, weight=700)
    return svg(832, 182, b, "Giá trị của x qua 7 dòng: 10, 15, 12, 24, 6, 7, 6", m)


def fig_incr():
    m = "mk-inc"
    b = ""
    rows = [
        (70, "int b = a++;", "x++ : dùng giá trị CŨ trước, tăng sau",
         [("a", "5", INK), ("b", "5", AC), ("a", "6", TEAL)],
         ["① chép 5 sang b", "② a tăng lên 6"]),
        (230, "int d = ++c;", "++x : tăng TRƯỚC, rồi dùng giá trị mới",
         [("c", "5", INK), ("c", "6", TEAL), ("d", "6", AC)],
         ["① c tăng lên 6", "② chép 6 sang d"]),
    ]
    for y, code, head, boxes, labels in rows:
        b += f'<rect x="10" y="{y - 56}" width="740" height="140" rx="12" fill="{PLANE}" stroke="{LINE}"/>'
        b += t(30, y - 28, head, 15, INK, "start", 700)
        b += t(30, y + 26, code, 20, INK, "start", 700, True)
        for i, (n, v, c) in enumerate(boxes):
            cx = 330 + i * 190
            b += box(cx, y + 22, n, v, c, w=84, h=56, vsize=24)
            if i < 2:
                b += arrow(cx + 46, y + 22, cx + 142, y + 22, m)
                b += t(cx + 95, y + 6, labels[i], 12, TEAL)
    return svg(760, 316, b, "So sánh a++ và ++c: với b = a++ thì b nhận 5 rồi a thành 6; với d = ++c thì c thành 6 trước rồi d nhận 6", m)


def fig_anatomy():
    m = "mk-ana"
    fs, cw = 36, 36 * CW
    x0, y0 = 70, 84
    toks = [("Math", INK, "hộp công cụ (lớp)", 0), (".", MUT, "dấu chấm: lấy ra", 1),
            ("Sqrt", AC, "tên công cụ (phương thức)", 2), ("(16)", TEAL, "đầu vào: đối số", 1)]
    b = ""
    cx = x0
    for s, c, lab, row in toks:
        w = len(s) * cw
        b += t(cx, y0, s, fs, c, "start", 700, True)
        mid = cx + w / 2
        ly = (150, 196, 242)[row]
        b += f'<path d="M{cx + 2} {y0 + 12}L{cx + 2} {y0 + 20}L{cx + w - 2} {y0 + 20}L{cx + w - 2} {y0 + 12}" stroke="{c}" stroke-width="2" fill="none"/>'
        b += f'<path d="M{mid} {y0 + 20}L{mid} {ly - 16}" stroke="{c}" stroke-width="1.4" stroke-dasharray="3 3"/>'
        b += t(mid, ly, lab, 13, c, weight=600)
        cx += w
    b += arrow(cx + 16, y0 - 12, cx + 96, y0 - 12, m)
    b += t(cx + 56, y0 - 24, "trả về", 12, MUT)
    rx = cx + 104
    b += f'<rect x="{rx}" y="{y0 - 44}" width="74" height="60" rx="10" fill="{BG}" stroke="{AC}" stroke-width="2"/>'
    b += t(rx + 37, y0 - 3, "4", 30, AC, weight=700, mono=True)
    b += t(rx + 37, y0 + 40, "kết quả", 13, AC, weight=600)
    b += t(rx + 37, y0 + 58, "(double)", 12, MUT, mono=True)
    return svg(560, 258, b, "Giải phẫu lệnh Math.Sqrt(16): Math là lớp, dấu chấm, Sqrt là phương thức, 16 là đối số, kết quả trả về là 4", m)


def fig_abs():
    m = "mk-abs"
    b = ""
    x0, x1, y = 40, 680, 120
    lo, hi = -8, 8
    sx = lambda v: x0 + (v - lo) * (x1 - x0) / (hi - lo)
    b += f'<path d="M{x0 - 10} {y}L{x1 + 14} {y}" stroke="{INK}" stroke-width="1.6" marker-end="url(#{m})"/>'
    for v in range(lo, hi + 1):
        b += f'<path d="M{sx(v)} {y - 6}L{sx(v)} {y + 6}" stroke="{INK}" stroke-width="{2 if v == 0 else 1}"/>'
        b += t(sx(v), y + 26, str(v), 13, INK if v in (0, -7, 7) else MUT, weight=700 if v in (0, -7, 7) else 400, mono=True)
    for v, c in ((-7, RED), (7, TEAL)):
        b += f'<circle cx="{sx(v)}" cy="{y}" r="7" fill="{c}"/>'
    # cung khoang cach
    b += f'<path d="M{sx(-7)} {y - 12}Q{(sx(-7) + sx(0)) / 2} {y - 80} {sx(0)} {y - 12}" stroke="{RED}" stroke-width="2" fill="none"/>'
    b += f'<path d="M{sx(0)} {y - 12}Q{(sx(7) + sx(0)) / 2} {y - 80} {sx(7)} {y - 12}" stroke="{TEAL}" stroke-width="2" fill="none"/>'
    b += t((sx(-7) + sx(0)) / 2, y - 56, "cách 0 là 7 bước", 13, RED, weight=600)
    b += t((sx(7) + sx(0)) / 2, y - 56, "cách 0 là 7 bước", 13, TEAL, weight=600)
    b += t(360, 22, "Math.Abs(-7) = 7   và   Math.Abs(7) = 7", 15, INK, weight=700, mono=True)
    b += t(360, y + 56, "Trị tuyệt đối = khoảng cách từ số đó đến 0, nên không bao giờ âm", 13, MUT)
    return svg(720, 190, b, "Trục số: -7 và 7 đều cách 0 bảy bước, nên trị tuyệt đối của cả hai là 7", m)


def fig_round():
    m = "mk-rnd"
    b = ""
    x0, x1, y = 40, 680, 116
    lo, hi = 2.0, 4.0
    sx = lambda v: x0 + (v - lo) * (x1 - x0) / (hi - lo)
    b += f'<path d="M{x0 - 10} {y}L{x1 + 14} {y}" stroke="{INK}" stroke-width="1.6" marker-end="url(#{m})"/>'
    labs = []
    for k in range(0, 21):
        v = lo + k * 0.1
        big = k % 10 == 0
        mid5 = k % 10 == 5
        h = 9 if big else 6 if mid5 else 3
        b += f'<path d="M{sx(v):.1f} {y - h}L{sx(v):.1f} {y + h}" stroke="{INK}" stroke-width="{2 if big else 1}"/>'
        if big or mid5:
            labs.append(t(sx(v), y + 30, f"{v:g}", 14 if big else 12, INK if big else MUT, weight=700 if big else 400, mono=True,
                          extra=f'stroke="{BG}" stroke-width="5" paint-order="stroke"'))
    pts = [(2.5, 2, ORG, "2.5 → 2", -1), (3.2, 3, TEAL, "3.2 → 3", -1), (3.5, 4, ORG, "3.5 → 4", -1), (3.7, 4, TEAL, "3.7 → 4", 1)]
    for v, to, c, lab, _ in pts:
        b += f'<circle cx="{sx(v):.1f}" cy="{y}" r="6" fill="{c}"/>'
        up = v in (2.5, 3.5)
        ctrl = y - 74 if up else y + 64
        b += f'<path d="M{sx(v):.1f} {y + (-9 if up else 9)}Q{(sx(v) + sx(to)) / 2:.1f} {ctrl} {sx(to):.1f} {y + (-12 if up else 12)}" stroke="{c}" stroke-width="2" fill="none" marker-end="url(#{m})"/>'
        b += t((sx(v) + sx(to)) / 2, y - 48 if up else y + 62, lab, 13, c, weight=700, mono=True)
    b += "".join(labs)
    b += t(360, 22, "Math.Round(x) — làm tròn về số nguyên gần nhất", 15, INK, weight=700)
    b += t(360, y + 100, "Đúng giữa (.5) thì C# chọn số CHẴN gần nhất: 2.5 → 2, nhưng 3.5 → 4", 13, ORG, weight=600)
    return svg(720, 230, b, "Trục số từ 2 đến 4: 3.2 làm tròn thành 3, 3.7 thành 4, 2.5 thành 2 và 3.5 thành 4 vì C# chọn số chẵn khi đúng giữa", m)


def fig_nest():
    m = "mk-nest"
    b = ""
    # hinh tron
    b += f'<circle cx="100" cy="150" r="72" fill="{PLANE}" stroke="{INK}" stroke-width="1.6"/>'
    b += f'<circle cx="100" cy="150" r="3.5" fill="{INK}"/>'
    b += f'<path d="M100 150L172 150" stroke="{AC}" stroke-width="2.2"/>'
    b += t(136, 142, "r = 3", 14, AC, weight=700, mono=True)
    b += t(100, 248, "S = π × r²", 15, INK, weight=700)
    # dong code
    code = "Math.Round(Math.PI * Math.Pow(r, 2), 2)"
    b += t(210, 36, code, 15.5, INK, "start", 700, True)
    steps = [("①", "Math.Pow(r, 2)", "9", "trong cùng chạy trước"),
             ("②", "Math.PI * 9", "28.274333882308138", "rồi đến phép nhân"),
             ("③", "Math.Round(28.2743..., 2)", "28.27", "ngoài cùng chạy sau cùng")]
    for i, (n, expr, res, note) in enumerate(steps):
        y = 70 + i * 66
        b += f'<rect x="210" y="{y}" width="520" height="50" rx="10" fill="{BG}" stroke="{LINE}" stroke-width="1.4"/>'
        b += t(232, y + 31, n, 18, TEAL, weight=700)
        b += t(254, y + 22, expr, 14.5, INK, "start", 600, True)
        b += t(254, y + 41, note, 12, MUT, "start")
        b += t(712, y + 32, "→ " + res, 15, AC if i == 2 else TEAL, "end", 700, True)
        if i < 2:
            b += arrow(470, y + 52, 470, y + 64, m)
    return svg(750, 270, b, "Tính diện tích hình tròn bán kính 3: Math.Pow chạy trước ra 9, nhân Math.PI ra 28.274..., Math.Round làm tròn còn 28.27", m)


FIGS = dict(assign=fig_assign, belt=fig_belt, incr=fig_incr, anatomy=fig_anatomy, abs=fig_abs, round=fig_round, nest=fig_nest)
