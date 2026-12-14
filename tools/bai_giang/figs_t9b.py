"""Hinh cho bai t9b (ref, out, de quy)."""
from hinh_chung import *


def fig_saochep():
    m = "mk-t9b1"
    b = t(150, 26, "Thu(m)  — bản sao", 14, TEAL, weight=700, mono=True)
    b += box(80, 90, "m", "5")
    b += box(220, 90, "x", "10", ORG)
    b += arrow(130, 90, 170, 90, m, TEAL, dash=True)
    b += t(150, 76, "chép", 11.5, TEAL, weight=700)
    b += t(150, 160, "x đổi, m vẫn là 5", 12.5, MUT)
    b += t(450, 26, "Double(ref n)  — bản gốc", 14, AC, weight=700, mono=True)
    b += rect(380, 50, 140, 84, "var(--accent-soft)", AC, rx=10, sw=2)
    b += t(450, 74, "n  =  x", 15, AC, weight=700, mono=True)
    b += t(450, 112, "10", 26, ORG, weight=700, mono=True)
    b += t(450, 160, "cùng một hộp: sửa x là sửa n", 12.5, MUT)
    return svg(600, 178, b, "Truyền bình thường: x là bản sao của m nên m không đổi. Truyền ref: x và n là cùng một biến", m)


def fig_dequy():
    m = "mk-t9b2"
    calls = ["Factorial(4)", "Factorial(3)", "Factorial(2)", "Factorial(1)"]
    rets = ["4 × 6 = 24", "3 × 2 = 6", "2 × 1 = 2", "trả 1 (dừng)"]
    b = t(130, 22, "gọi xuống ↓", 12.5, AC, weight=700)
    b += t(460, 22, "trả kết quả lên ↑", 12.5, ORG, weight=700)
    for i, (c, r) in enumerate(zip(calls, rets)):
        y = 36 + i * 48
        x = 40 + i * 26
        last = i == 3
        b += rect(x, y, 170, 36, "var(--accent-soft)" if not last else PLANE, RED if last else AC, rx=8, sw=1.5)
        b += t(x + 85, y + 24, c, 13.5, INK, weight=700, mono=True)
        b += arrow(x + 176, y + 18, 380, y + 18, m, ORG, dash=True)
        b += t(390, y + 23, r, 13.5, RED if last else ORG, "start", 700, True)
        if i < 3:
            b += path(f"M{x + 40} {y + 36} V{y + 48}", AC, m)
    return svg(600, 236, b, "Factorial 4 gọi Factorial 3, 2, 1; Factorial 1 trả 1, rồi lần lượt trả 2, 6, 24", m)


FIGS = dict(saochep=fig_saochep, dequy=fig_dequy)
