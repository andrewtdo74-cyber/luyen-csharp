"""Hinh cho bai t10b (Dictionary, HashSet, Queue, Stack)."""
from hinh_chung import *


def fig_dict():
    m = "mk-t10b1"
    b = t(90, 24, "khóa (Key)", 13, AC, weight=700)
    b += t(330, 24, "giá trị (Value)", 13, ORG, weight=700)
    for i, (k, v) in enumerate([("\"tao\"", "10"), ("\"cam\"", "5"), ("\"chuoi\"", "7")]):
        y = 38 + i * 50
        b += pill(90, y + 18, 130, 36, k, AC)
        b += arrow(160, y + 18, 280, y + 18, m, MUT)
        b += pill(330, y + 18, 90, 36, v, ORG)
    b += t(420, 70, 'stock["cam"]', 14, INK, "start", 700, True)
    b += t(420, 94, "→ 5, tra thẳng,", 12.5, MUT, "start")
    b += t(420, 112, "không phải dò từ đầu", 12.5, MUT, "start")
    return svg(600, 196, b, "Dictionary stock: tao 10, cam 5, chuoi 7; stock cam cho ra 5", m)


def fig_qs():
    m = "mk-t10b2"
    b = t(20, 24, "Queue: xếp hàng (FIFO)", 13.5, TEAL, "start", 700)
    for i, s in enumerate("ABC"):
        x = 120 + i * 60
        b += rect(x, 40, 50, 40, PLANE, TEAL, rx=6)
        b += t(x + 25, 66, s, 16, INK, weight=700, mono=True)
    b += arrow(116, 60, 40, 60, m, ORG)
    b += t(70, 98, "Dequeue → A", 12, ORG, weight=700, mono=True)
    b += arrow(370, 60, 304, 60, m, TEAL)
    b += t(338, 98, "Enqueue", 12, TEAL, weight=700, mono=True)
    b += t(420, 24, "Stack: chồng đĩa (LIFO)", 13.5, AC, "start", 700)
    for i, s in enumerate("123"):
        y = 160 - i * 40
        b += rect(450, y, 110, 34, PLANE, AC, rx=6)
        b += t(505, y + 23, s, 16, INK, weight=700, mono=True)
    b += path("M580 92 V60", ORG, m)
    b += t(590, 74, "Pop → 3", 12, ORG, "start", 700, True)
    b += path("M440 60 V92", AC, m)
    b += t(430, 74, "Push", 12, AC, "end", 700, True)
    return svg(680, 210, b, "Queue lấy A ra ở đầu hàng; Stack lấy 3 ra ở trên cùng", m)


FIGS = dict(dict=fig_dict, qs=fig_qs)
