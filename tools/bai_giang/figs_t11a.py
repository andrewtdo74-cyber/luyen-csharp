"""Hinh cho bai t11a (class, object, constructor)."""
from hinh_chung import *


def fig_khuon():
    m = "mk-t11a1"
    b = rect(20, 40, 180, 130, PLANE, AC, rx=10, sw=2, extra='stroke-dasharray="6 4"')
    b += t(110, 28, "class Person (bản thiết kế)", 12.5, AC, weight=700)
    b += lines(40, 74, ["name: ?", "age: ?", "Introduce()"], 14, INK, mono=True, gap=28)
    objs = [("p", "An", 20), ("q", "Binh", 25), ("r", "Chi", 31)]
    for i, (v, n, a) in enumerate(objs):
        y = 20 + i * 62
        b += path(f"M204 105 L{340} {y + 26}", MUT, m, w=1.5)
        b += rect(344, y, 220, 52, "var(--accent-soft)", TEAL, rx=8, sw=1.5)
        b += t(360, y + 22, f"object {v}", 12, TEAL, "start", 700)
        b += t(360, y + 42, f'name="{n}", age={a}', 13, INK, "start", 400, True)
    return svg(600, 210, b, "Class Person là bản thiết kế; ba object p, q, r có tên và tuổi riêng", m)


def fig_newctor():
    m = "mk-t11a2"
    b = t(20, 26, 'var p = new Person("An", 20);', 15, INK, "start", 700, True)
    b += rect(20, 50, 230, 96, PLANE, AC, rx=10, sw=1.5)
    b += t(135, 72, "constructor", 12.5, AC, weight=700)
    b += t(36, 98, "this.name = name;", 13, INK, "start", 400, True)
    b += t(36, 122, "this.age  = age;", 13, INK, "start", 400, True)
    b += arrow(256, 98, 330, 98, m, TEAL)
    b += t(293, 86, "điền", 11.5, TEAL, weight=700)
    b += rect(336, 50, 200, 96, "var(--accent-soft)", TEAL, rx=10, sw=2)
    b += t(436, 72, "object mới → p", 12.5, TEAL, weight=700)
    b += t(356, 100, 'name = "An"', 14, INK, "start", 700, True)
    b += t(356, 126, "age  = 20", 14, INK, "start", 700, True)
    return svg(560, 160, b, "new Person An 20 gọi constructor, điền name An và age 20 vào object mới p", m)


FIGS = dict(khuon=fig_khuon, newctor=fig_newctor)
