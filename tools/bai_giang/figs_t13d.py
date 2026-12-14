"""Hinh cho bai t13d (JSON)."""
from hinh_chung import *


def fig_dongmo():
    m = "mk-t13d1"
    b = rect(20, 30, 170, 80, "var(--accent-soft)", AC, rx=10, sw=1.5)
    b += t(105, 52, "object Contact", 12.5, AC, weight=700)
    b += t(36, 76, 'Name  = "An"', 13, INK, "start", 400, True)
    b += t(36, 98, 'Phone = "0901"', 13, INK, "start", 400, True)
    b += rect(380, 50, 250, 40, PLANE, ORG, rx=6)
    b += t(505, 75, '{"Name":"An","Phone":"0901"}', 11.5, ORG, weight=700, mono=True)
    b += t(505, 40, "chuỗi JSON (chữ)", 12.5, ORG, weight=700)
    b += arrow(194, 56, 376, 62, m, ORG)
    b += t(285, 48, "Serialize", 12.5, ORG, weight=700, mono=True)
    b += arrow(376, 84, 194, 92, m, TEAL)
    b += t(285, 112, "Deserialize&lt;Contact&gt;", 12.5, TEAL, weight=700, mono=True)
    return svg(650, 130, b, "Serialize biến object Contact thành chuỗi JSON; Deserialize biến chuỗi trở lại object", m)


def fig_vongdoi():
    m = "mk-t13d2"
    steps = [("1. Mở chương trình", "đọc file → Deserialize", TEAL),
             ("2. Làm việc", "Add, Remove trên List", AC),
             ("3. Lưu", "Serialize → ghi file", ORG)]
    b = ""
    for i, (a, c, col) in enumerate(steps):
        x = 20 + i * 205
        b += rect(x, 30, 180, 64, PLANE, col, rx=10, sw=1.5)
        b += t(x + 90, 56, a, 13, col, weight=700)
        b += t(x + 90, 78, c, 12, INK)
        if i < 2:
            b += arrow(x + 182, 62, x + 203, 62, m, MUT)
    b += pill(320, 140, 140, 34, "danhba.json", MUT, size=12.5)
    b += path("M520 96 C520 140 420 140 392 140", ORG, m, w=1.5, dash=True)
    b += path("M248 140 C110 140 110 110 110 98", TEAL, m, w=1.5, dash=True)
    return svg(640, 170, b, "Mở chương trình đọc danhba.json, làm việc trên List, rồi lưu lại vào danhba.json", m)


FIGS = dict(dongmo=fig_dongmo, vongdoi=fig_vongdoi)
