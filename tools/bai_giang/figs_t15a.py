"""Hinh cho bai t15a (enum, struct)."""
from hinh_chung import *


def fig_enum():
    m = "mk-t15a1"
    b = t(20, 24, "enum OrderStatus { Pending, Shipping, Delivered }", 13.5, INK, "start", 700, True)
    for i, n in enumerate(["Pending", "Shipping", "Delivered"]):
        x = 30 + i * 180
        b += pill(x + 70, 70, 150, 38, n, AC, size=13.5)
        b += path(f"M{x + 70} 90 V114", MUT, m)
        b += pill(x + 70, 136, 50, 34, str(i), ORG)
    b += t(560, 140, "(int)", 12, ORG, "start", 700, True)
    return svg(610, 170, b, "Pending là 0, Shipping là 1, Delivered là 2", m)


def fig_giatri():
    m = "mk-t15a2"
    b = t(140, 24, "struct: b = a (chép)", 13.5, TEAL, weight=700)
    b += box(80, 84, "a", "1")
    b += box(200, 84, "b", "9", ORG)
    b += t(140, 150, "hai hộp riêng", 12, MUT)
    b += t(450, 24, "class: d = c (cùng trỏ)", 13.5, AC, weight=700)
    b += pill(360, 60, 50, 30, "c", AC)
    b += pill(360, 110, 50, 30, "d", AC)
    b += arrow(386, 60, 466, 80, m, AC)
    b += arrow(386, 110, 466, 92, m, AC)
    b += rect(470, 56, 110, 60, "var(--accent-soft)", AC, rx=8, sw=2)
    b += t(525, 78, "object", 11.5, AC, weight=700)
    b += t(525, 104, "X = 9", 15, ORG, weight=700, mono=True)
    b += t(470, 150, "một object, hai cái tên", 12, MUT)
    return svg(620, 166, b, "Struct: a và b là hai hộp riêng, a vẫn 1. Class: c và d cùng trỏ một object, X thành 9", m)


FIGS = dict(enum=fig_enum, giatri=fig_giatri)
