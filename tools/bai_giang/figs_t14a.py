"""Hinh cho bai t14a (Func, Action, lambda)."""
from hinh_chung import *


def fig_func():
    m = "mk-t14a1"
    b = t(20, 40, "Func&lt;", 18, INK, "start", 700, True)
    b += t(85, 40, "int, int,", 18, TEAL, "start", 700, True)
    b += t(193, 40, "bool", 18, ORG, "start", 700, True)
    b += t(241, 40, "&gt;", 18, INK, "start", 700, True)
    b += path("M85 50 H180", TEAL, w=2)
    b += path("M193 50 H238", ORG, w=2)
    b += t(132, 74, "tham số vào", 12.5, TEAL, weight=700)
    b += t(216, 74, "trả về", 12.5, ORG, weight=700)
    b += t(300, 32, "= (a, b) => a &gt; b", 16, INK, "start", 700, True)
    b += t(300, 60, "nhận 2 int, trả bool", 12.5, MUT, "start")
    b += t(20, 112, "Kiểu CUỐI CÙNG trong < > luôn là kiểu trả về.".replace("<", "&lt;").replace(">", "&gt;"), 13, INK, "start", 700)
    return svg(560, 128, b, "Func int int bool: hai tham số int, trả về bool", m)


def fig_apply():
    m = "mk-t14a2"
    b = t(20, 26, "Apply(x => x + 100, 7)", 15, INK, "start", 700, True)
    b += pill(90, 80, 150, 40, "x => x + 100", ORG, size=13)
    b += t(90, 120, "hàm (f)", 12, ORG, weight=700)
    b += pill(90, 160, 60, 36, "7", TEAL)
    b += t(90, 194, "số (value)", 12, TEAL, weight=700)
    b += arrow(168, 84, 250, 110, m, ORG)
    b += arrow(124, 156, 250, 130, m, TEAL)
    b += rect(254, 90, 170, 60, "var(--accent-soft)", AC, rx=10, sw=2)
    b += t(339, 114, "Apply", 14, AC, weight=700, mono=True)
    b += t(339, 136, "f(value)", 13, INK, mono=True)
    b += arrow(428, 120, 490, 120, m, MUT)
    b += pill(530, 120, 70, 40, "107", ORG)
    return svg(580, 210, b, "Apply nhận lambda x cộng 100 và số 7, chạy f của 7 cho ra 107", m)


FIGS = dict(func=fig_func, apply=fig_apply)
