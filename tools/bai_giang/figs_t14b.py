"""Hinh cho bai t14b (LINQ)."""
from hinh_chung import *

S = [7, 9, 4, 10, 6]


def cells(x0, y, vals, col=INK, dim=None, w=50):
    b = ""
    for i, v in enumerate(vals):
        x = x0 + i * w
        off = dim is not None and dim[i]
        b += rect(x, y, w - 8, 34, BG if off else PLANE, LINE, rx=6)
        b += t(x + (w - 8) / 2, y + 23, str(v), 14, MUT if off else col, weight=700, mono=True)
    return b


def fig_whereselect():
    m = "mk-t14b1"
    b = t(20, 22, "scores", 13, MUT, "start", 700, True)
    b += cells(20, 30, S)
    b += t(300, 22, ".Where(s => s &gt;= 7)", 13, TEAL, "start", 700, True)
    b += cells(300, 30, S, TEAL, [s < 7 for s in S])
    b += t(300, 84, "→ 7 9 10 (4 và 6 bị bỏ)", 12.5, TEAL, "start", 700)
    b += t(300, 116, ".Select(s => s * 10)", 13, ORG, "start", 700, True)
    b += cells(300, 124, [s * 10 for s in S], ORG)
    b += t(300, 178, "→ đủ 5 phần tử, mỗi cái đã đổi", 12.5, ORG, "start", 700)
    b += arrow(268, 47, 296, 47, m, MUT)
    b += path("M150 66 C150 140 240 141 296 141", MUT, m)
    return svg(560, 192, b, "Where giữ 7, 9, 10; Select biến 7 9 4 10 6 thành 70 90 40 100 60", m)


def fig_daychuyen():
    m = "mk-t14b2"
    st = [("scores", "7 9 4 10 6", MUT), ("Where(s >= 7)", "7 9 10", TEAL),
          ("OrderByDescending", "10 9 7", AC), ("ToList()", "List: 10 9 7", ORG)]
    b = ""
    for i, (n, v, c) in enumerate(st):
        x = 16 + i * 160
        b += rect(x, 30, 140, 70, PLANE, c, rx=10, sw=1.5)
        b += t(x + 70, 56, n.replace(">", "&gt;"), 12, c, weight=700, mono=True)
        b += t(x + 70, 84, v, 13, INK, weight=700, mono=True)
        if i < 3:
            b += arrow(x + 142, 65, x + 158, 65, m, MUT)
    return svg(660, 120, b, "Dây chuyền: scores qua Where còn 7 9 10, qua OrderByDescending thành 10 9 7, ToList chốt lại", m)


FIGS = dict(whereselect=fig_whereselect, daychuyen=fig_daychuyen)
