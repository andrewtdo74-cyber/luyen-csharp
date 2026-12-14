"""Hinh cho bai t15c (null an toan, pattern matching)."""
from hinh_chung import *


def fig_null():
    m = "mk-t15c1"
    b = t(20, 24, "nickname?.Length ?? 0", 15, INK, "start", 700, True)
    b += pill(80, 74, 120, 40, "nickname", MUT, size=13)
    b += path("M140 74 L210 50", TEAL, m)
    b += t(225, 46, 'có giá trị "Bi" → Length = 2', 13, TEAL, "start", 700)
    b += path("M140 74 L210 104", RED, m)
    b += t(225, 108, "null → dừng, ra null (không sập)", 13, RED, "start", 700)
    b += arrow(470, 108, 520, 108, m, ORG)
    b += pill(560, 108, 70, 34, "?? 0", ORG, size=13)
    b += t(560, 146, "→ 0", 13, ORG, weight=700, mono=True)
    return svg(620, 160, b, "Nếu nickname có giá trị thì lấy Length; nếu null thì ra null và dùng giá trị dự phòng 0", m)


def fig_switch():
    m = "mk-t15c2"
    b = t(20, 24, "score = 85", 15, INK, "start", 700, True)
    rows = [(">= 90", "Xuat sac", False), (">= 80", "Gioi", True), ("_", "Can co gang", None)]
    for i, (c, r, hit) in enumerate(rows):
        y = 42 + i * 46
        col = TEAL if hit else (MUT if hit is None else RED)
        b += rect(40, y, 140, 34, PLANE, col, rx=6, sw=1.5)
        b += t(110, y + 23, c, 14, col, weight=700, mono=True)
        mark = "✓ dừng ở đây" if hit else ("✗ sai, xét tiếp" if hit is False else "(không tới)")
        b += t(196, y + 23, mark, 13, col, "start", 700)
        b += t(360, y + 23, f'=> "{r}"', 13, col, "start", 400, True)
        if i < 2 and hit is False:
            b += path(f"M110 {y + 36} V{y + 44}", MUT, m)
    return svg(560, 184, b, "score 85: nhánh lớn hơn bằng 90 sai, nhánh lớn hơn bằng 80 đúng nên trả Gioi", m)


FIGS = dict(null=fig_null, switch=fig_switch)
