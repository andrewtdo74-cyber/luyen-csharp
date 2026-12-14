"""Hinh cho bai t10a (List)."""
from hinh_chung import *


def row(x0, y, vals, w=70, hl=None, fill=None):
    b = ""
    for i, v in enumerate(vals):
        x = x0 + i * w
        on = hl is not None and i == hl
        b += rect(x, y, w - 8, 40, fill or PLANE, RED if on else LINE, rx=6, sw=2 if on else 1)
        b += t(x + (w - 8) / 2, y + 26, v, 14, RED if on else INK, weight=700, extra='text-decoration="line-through"' if on else "")
    return b


def fig_sovsmang():
    m = "mk-t10a1"
    b = t(20, 26, "Mảng string[3]: đủ 3 ngăn là hết chỗ", 13.5, INK, "start", 700)
    b += row(20, 40, ["An", "Binh", "Chi"])
    b += rect(230, 40, 62, 40, BG, RED, rx=6, sw=1.5, extra='stroke-dasharray="5 4"')
    b += t(261, 66, "Dung?", 13, RED, weight=700)
    b += t(310, 66, "✗ không thêm được", 12.5, RED, "start", 700)
    b += t(20, 122, "List&lt;string&gt;: Add thêm vào cuối, sổ tự dài ra", 13.5, INK, "start", 700)
    b += row(20, 136, ["An", "Binh", "Chi"])
    b += row(230, 136, ["Dung"], fill="var(--accent-soft)")
    b += t(310, 162, "✓ names.Add(\"Dung\")", 12.5, TEAL, "start", 700, True)
    return svg(560, 196, b, "Mảng 3 ngăn không thêm được Dung; List thêm Dung vào cuối", m)


def fig_xoa():
    m = "mk-t10a2"
    b = t(20, 24, 'names.Remove("Binh")  → tìm giá trị "Binh", xóa', 13.5, INK, "start", 700, True)
    b += row(20, 36, ["Dung", "An", "Binh", "Chi"], hl=2)
    b += t(320, 62, "→  Dung, An, Chi", 13.5, TEAL, "start", 700, True)
    b += t(20, 112, "names.RemoveAt(0)  → xóa ô ở vị trí 0", 13.5, INK, "start", 700, True)
    b += row(20, 124, ["Dung", "An", "Chi"], hl=0)
    b += t(320, 150, "→  An, Chi", 13.5, TEAL, "start", 700, True)
    for i in range(3):
        b += t(51 + i * 70, 182, str(i), 11.5, MUT, mono=True)
    return svg(560, 196, b, "Remove Binh xóa theo giá trị; RemoveAt 0 xóa phần tử đầu", m)


FIGS = dict(sovsmang=fig_sovsmang, xoa=fig_xoa)
