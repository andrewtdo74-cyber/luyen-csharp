"""Hinh cho bai t15b (record, generics)."""
from hinh_chung import *


def fig_sosanh():
    m = "mk-t15b1"
    b = t(150, 24, "class: a == b ?", 13.5, AC, weight=700, mono=True)
    for i, n in enumerate("ab"):
        x = 30 + i * 130
        b += rect(x, 40, 110, 56, PLANE, AC, rx=8)
        b += t(x + 55, 62, f"object {n}", 11.5, AC, weight=700)
        b += t(x + 55, 84, '"But", 5000', 12, INK, mono=True)
    b += t(150, 124, "hai object khác nhau → False", 12.5, RED, weight=700)
    b += t(470, 24, "record: a == b ?", 13.5, TEAL, weight=700, mono=True)
    for i, n in enumerate("ab"):
        x = 350 + i * 130
        b += rect(x, 40, 110, 56, "var(--accent-soft)", TEAL, rx=8)
        b += t(x + 55, 62, f"record {n}", 11.5, TEAL, weight=700)
        b += t(x + 55, 84, '"But", 5000', 12, INK, mono=True)
    b += t(470, 124, "cùng dữ liệu → True", 12.5, TEAL, weight=700)
    return svg(620, 140, b, "Class: hai object cùng dữ liệu vẫn khác nhau. Record: cùng dữ liệu là bằng nhau", m)


def fig_generic():
    m = "mk-t15b2"
    b = rect(200, 20, 220, 50, "var(--accent-soft)", AC, rx=10, sw=2)
    b += t(310, 50, "T First&lt;T&gt;(T[] items)", 13, AC, weight=700, mono=True)
    b += path("M260 72 L130 112", MUT, m)
    b += path("M360 72 L490 112", MUT, m)
    b += rect(30, 116, 200, 50, PLANE, TEAL, rx=8)
    b += t(130, 138, "T = string", 13, TEAL, weight=700, mono=True)
    b += t(130, 157, 'First(new[]{"x","y"}) → "x"', 11, INK, mono=True)
    b += rect(390, 116, 200, 50, PLANE, ORG, rx=8)
    b += t(490, 138, "T = int", 13, ORG, weight=700, mono=True)
    b += t(490, 157, "First(new[]{3,4}) → 3", 11, INK, mono=True)
    return svg(620, 180, b, "Hàm First với T: gọi với mảng string thì T là string, với mảng int thì T là int", m)


FIGS = dict(sosanh=fig_sosanh, generic=fig_generic)
