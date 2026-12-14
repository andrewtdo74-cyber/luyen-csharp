"""Hinh cho bai s0d (Chay roi thay doi)."""
import math
from hinh_chung import *


def fig_cycle():
    m = "mk-s0d1"
    b = ""
    cx, cy, r = 380, 140, 92
    items = [("① Sửa code", AC, -90), ("② Bấm Run", ORG, 30), ("③ So kết quả", TEAL, 150)]
    for lab, c, ang in items:
        a = math.radians(ang)
        x, y = cx + r * math.cos(a), cy + r * math.sin(a)
        b += rect(x - 74, y - 24, 148, 48, BG, c, rx=24, sw=2)
        b += t(x, y + 6, lab, 15, c, weight=700)
    for a1, a2 in ((-60, 0), (60, 120), (180, 240)):
        p1 = (cx + r * 1.05 * math.cos(math.radians(a1)), cy + r * 1.05 * math.sin(math.radians(a1)))
        p2 = (cx + r * 1.05 * math.cos(math.radians(a2)), cy + r * 1.05 * math.sin(math.radians(a2)))
        b += f'<path d="M{p1[0]:.0f} {p1[1]:.0f}A{r * 1.05:.0f} {r * 1.05:.0f} 0 0 1 {p2[0]:.0f} {p2[1]:.0f}" stroke="{MUT}" stroke-width="2" fill="none" marker-end="url(#{m})"/>'
    b += t(cx, cy + 5, "lặp lại", 13, MUT, weight=600)
    b += lines(20, 60, ["Sửa code: đổi một chỗ nhỏ", "trong Program.cs."], 13, MUT)
    b += lines(560, 210, ["So kết quả: khung Run có", "hiện đúng như bạn muốn?", "Chưa đúng thì quay lại ①."], 13, MUT)
    return svg(760, 270, b, "Vòng lặp học lập trình: sửa code, bấm Run, so kết quả, rồi lặp lại", m)


def fig_change():
    m = "mk-s0d2"
    b = ""
    b += t(185, 22, "TRƯỚC khi sửa", 14, MUT, weight=700)
    b += t(575, 22, "SAU khi sửa", 14, AC, weight=700)
    for i, (code, out) in enumerate([('Console.WriteLine("Hello, World!");', "Hello, World!"),
                                     ('Console.WriteLine("Xin chao, toi la Andrew!");', "Xin chao, toi la Andrew!")]):
        x = 10 + i * 390
        b += editor(x, 34, 360, 70)
        b += code_line(x + 12, 84, code, 11.3)
        b += console(x, 124, 360, 74)
        b += t(x + 16, 182, out, 14, CON_INK, "start", 500, True)
        b += arrow(x + 180, 106, x + 180, 122, m)
    b += arrow(372, 110, 398, 110, m)
    b += t(380, 226, "Chỉ đổi phần chữ trong nháy kép → chỉ dòng chữ in ra thay đổi theo.", 13, MUT)
    return svg(760, 240, b, "Trước khi sửa chương trình in Hello, World!; sau khi đổi chữ trong nháy kép, chương trình in câu mới", m)


FIGS = dict(cycle=fig_cycle, change=fig_change)
