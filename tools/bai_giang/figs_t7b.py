"""Hinh cho bai t7b (mang hai chieu)."""
from hinh_chung import *

M = [[1, 2, 3], [4, 5, 6]]


def fig_bang():
    m = "mk-t7b1"
    b = ""
    for c in range(3):
        b += t(170 + c * 90, 30, f"cột {c}", 13, TEAL, weight=700)
    for r in range(2):
        b += t(70, 80 + r * 70, f"hàng {r}", 13, AC, weight=700)
        for c in range(3):
            x, y = 125 + c * 90, 44 + r * 70
            hl = (r, c) == (1, 2)
            b += rect(x, y, 90, 70, "var(--accent-soft)" if hl else PLANE, ORG if hl else LINE, rx=0, sw=2.5 if hl else 1)
            b += t(x + 45, y + 44, str(M[r][c]), 24, INK, weight=700, mono=True)
    b += t(500, 100, "m[1, 2]", 18, ORG, "start", 700, True)
    b += t(500, 124, "= 6", 18, ORG, "start", 700, True)
    b += t(500, 154, "hàng trước, cột sau", 12.5, MUT, "start")
    return svg(660, 200, b, "Bảng 2 hàng 3 cột chứa 1 đến 6; ô hàng 1 cột 2 có giá trị 6", m)


def fig_thutu():
    m = "mk-t7b2"
    b = ""
    k = 1
    for r in range(2):
        for c in range(3):
            x, y = 40 + c * 100, 30 + r * 80
            b += rect(x, y, 84, 60, PLANE, LINE, rx=6)
            b += t(x + 42, y + 28, f"m[{r},{c}]", 13, INK, weight=700, mono=True)
            b += t(x + 42, y + 48, str(M[r][c]), 13, MUT, mono=True)
            b += num(x + 6, y + 4, k)
            k += 1
    b += lines(370, 50, ["r = 0: c chạy 0, 1, 2 (ô 1–3)",
                         "WriteLine() → xuống dòng",
                         "r = 1: c chạy 0, 1, 2 (ô 4–6)",
                         "WriteLine() → xuống dòng"], 13, INK, gap=26)
    return svg(680, 200, b, "Hai vòng lồng đi qua ô theo thứ tự 1 đến 6: hết hàng 0 rồi tới hàng 1", m)


FIGS = dict(bang=fig_bang, thutu=fig_thutu)
