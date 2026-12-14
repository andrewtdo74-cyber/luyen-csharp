"""Hinh cho bai t11b (property, dong goi, static)."""
from hinh_chung import *


def fig_gac():
    m = "mk-t11b1"
    b = t(20, 24, "bên ngoài", 12.5, MUT, "start", 700)
    b += t(20, 62, "sp.Price = 5000;", 13.5, TEAL, "start", 700, True)
    b += t(20, 122, "sp.Price = -1;", 13.5, RED, "start", 700, True)
    b += arrow(150, 58, 236, 78, m, TEAL)
    b += arrow(140, 118, 236, 98, m, RED)
    b += rect(240, 44, 150, 84, "var(--accent-soft)", AC, rx=10, sw=2)
    b += t(315, 68, "Price (set)", 13, AC, weight=700, mono=True)
    b += t(315, 92, "value < 0 ?", 12.5, INK, mono=True)
    b += t(315, 112, "người gác", 11.5, MUT)
    b += arrow(394, 80, 470, 80, m, TEAL)
    b += t(432, 70, "hợp lệ", 11.5, TEAL, weight=700)
    b += rect(474, 50, 110, 60, PLANE, LINE, rx=8)
    b += t(529, 74, "private", 11.5, MUT)
    b += t(529, 96, "price", 14, INK, weight=700, mono=True)
    b += path("M315 132 V158", RED, m)
    b += t(315, 176, "âm → báo lỗi, không cất", 12.5, RED, weight=700)
    return svg(600, 190, b, "Gán 5000 qua property Price được cất vào field price; gán -1 bị báo lỗi", m)


def fig_static():
    m = "mk-t11b2"
    b = ""
    for i, n in enumerate(["An", "Binh", "Chi"]):
        x = 20 + i * 140
        b += rect(x, 30, 124, 60, PLANE, TEAL, rx=8, sw=1.5)
        b += t(x + 62, 52, f"object {i + 1}", 11.5, TEAL, weight=700)
        b += t(x + 62, 76, f'Ten = "{n}"', 13, INK, mono=True)
        b += path(f"M{x + 62} 92 L230 130", MUT, m, w=1.2, dash=True)
    b += rect(150, 134, 160, 50, "var(--accent-soft)", ORG, rx=8, sw=2)
    b += t(230, 156, "static Total = 3", 13.5, ORG, weight=700, mono=True)
    b += t(230, 174, "một bản dùng chung", 11.5, MUT)
    b += t(450, 160, "gọi: Counter.Total", 13, INK, "start", 700, True)
    return svg(640, 200, b, "Mỗi object có Ten riêng; Total static chỉ có một bản chung cho mọi object", m)


FIGS = dict(gac=fig_gac, static=fig_static)
