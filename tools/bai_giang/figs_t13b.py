"""Hinh cho bai t13b (throw)."""
from hinh_chung import *


def fig_bay():
    m = "mk-t13b1"
    b = rect(20, 20, 290, 150, PLANE, AC, rx=10, sw=1.5)
    b += t(36, 44, "nơi gọi", 12, AC, "start", 700)
    b += t(36, 74, "try {", 13.5, INK, "start", 700, True)
    b += t(56, 98, "SetAge(-3);", 13.5, INK, "start", 700, True)
    b += t(36, 122, "} catch (ArgumentException ex)", 12.5, TEAL, "start", 700, True)
    b += t(56, 146, "→ in \"Loi: ...\"", 12.5, TEAL, "start", 400, True)
    b += rect(360, 40, 270, 100, "var(--accent-soft)", ORG, rx=10, sw=1.5)
    b += t(376, 64, "static void SetAge(int age)", 12.5, ORG, "start", 700, True)
    b += t(376, 92, "if (age < 0)", 13, INK, "start", 400, True)
    b += t(380, 116, "throw new ArgumentException(...)", 11.5, RED, "start", 700, True)
    b += path("M196 96 C260 60 300 50 356 56", AC, m, w=1.5, dash=True)
    b += t(300, 44, "gọi", 11.5, AC, weight=700)
    b += path("M400 142 C390 180 330 176 314 150", RED, m, w=2)
    b += t(440, 176, "lỗi bay ngược ra", 12, RED, weight=700)
    return svg(650, 196, b, "Nơi gọi SetAge trong try; SetAge ném ArgumentException, lỗi bay ngược ra catch ở nơi gọi", m)


FIGS = dict(bay=fig_bay)
