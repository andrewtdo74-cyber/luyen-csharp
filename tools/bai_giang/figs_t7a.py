"""Hinh cho bai t7a (mang mot chieu)."""
from hinh_chung import *


def fig_tu():
    m = "mk-t7a1"
    vals = [5, 8, 2, 9]
    b = t(20, 26, "int[] nums = { 5, 8, 2, 9 };", 15, INK, "start", 700, True)
    for i, v in enumerate(vals):
        x = 120 + i * 110
        b += rect(x, 56, 96, 80, PLANE, AC, rx=8, sw=2)
        b += t(x + 48, 108, str(v), 28, INK, weight=700, mono=True)
        b += t(x + 48, 162, f"nums[{i}]", 13.5, TEAL, weight=700, mono=True)
    b += t(60, 100, "nums", 16, AC, weight=700, mono=True)
    b += t(60, 162, "chỉ số →", 12.5, MUT)
    b += lines(20, 200, ["4 ngăn (Length = 4), chỉ số chạy 0, 1, 2, 3.",
                         "Không có nums[4]: đếm từ 0 nên ngăn cuối là Length − 1."], 13, INK, gap=22)
    return svg(600, 236, b, "Mảng nums gồm 4 ngăn chứa 5, 8, 2, 9 với chỉ số 0 đến 3", m)


def fig_duyet():
    m = "mk-t7a2"
    vals = [5, 8, 7, 9]
    b = t(20, 24, "for (int i = 0; i < nums.Length; i++)", 14, INK, "start", 700, True)
    for i, v in enumerate(vals):
        x = 40 + i * 120
        b += rect(x, 44, 100, 50, PLANE, LINE, rx=6)
        b += t(x + 50, 76, str(v), 20, INK, weight=700, mono=True)
        b += t(x + 50, 116, f"i = {i}", 13, TEAL, weight=700, mono=True)
        b += t(x + 50, 136, "0 < 4 ✓" if i == 0 else f"{i} < 4 ✓", 12, TEAL, mono=True)
    x = 40 + 4 * 120
    b += rect(x, 44, 100, 50, BG, RED, rx=6, sw=1.5, extra='stroke-dasharray="5 4"')
    b += t(x + 50, 76, "không có", 12.5, RED, weight=700)
    b += t(x + 50, 116, "i = 4", 13, RED, weight=700, mono=True)
    b += t(x + 50, 136, "4 < 4 ✗ → dừng", 12, RED, mono=True)
    return svg(640, 160, b, "Biến i chạy 0, 1, 2, 3 qua các ngăn; khi i bằng 4 thì điều kiện sai nên dừng", m)


FIGS = dict(tu=fig_tu, duyet=fig_duyet)
