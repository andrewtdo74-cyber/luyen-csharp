"""Hinh cho bai t12a (ke thua, da hinh)."""
from hinh_chung import *


def cls(x, y, w, name, rows, col, fill=PLANE):
    h = 34 + len(rows) * 22
    b = rect(x, y, w, h, fill, col, rx=8, sw=2)
    b += t(x + w / 2, y + 22, name, 14, col, weight=700, mono=True)
    b += path(f"M{x} {y + 30} H{x + w}", col, w=1)
    for i, (s, c) in enumerate(rows):
        b += t(x + 12, y + 50 + i * 22, s, 12.5, c, "start", 400, True)
    return b


def fig_cay():
    m = "mk-t12a1"
    b = cls(210, 14, 180, "Animal", [("Name", INK), ("Eat()", INK), ("virtual Speak()", AC)], AC, "var(--accent-soft)")
    b += cls(40, 160, 200, "Dog : Animal", [("+ Fetch()", TEAL), ("override Speak()", ORG)], TEAL)
    b += cls(360, 160, 200, "Cat : Animal", [("override Speak()", ORG)], TEAL)
    b += path("M140 158 L270 118", MUT, m, w=1.5)
    b += path("M460 158 L330 118", MUT, m, w=1.5)
    b += t(300, 148, "kế thừa (là một)", 12, MUT, weight=700)
    return svg(600, 250, b, "Animal là cha có Name, Eat, Speak; Dog và Cat kế thừa, Dog có thêm Fetch, cả hai override Speak", m)


def fig_dahinh():
    m = "mk-t12a2"
    b = rect(20, 70, 150, 50, "var(--accent-soft)", AC, rx=10, sw=2)
    b += t(95, 100, "a.Speak()", 15, AC, weight=700, mono=True)
    out = [("Dog \"Lu\"", "Lu: Gau gau!"), ("Cat \"Mun\"", "Mun: Meo meo!"), ("Animal \"Ga\"", "Ga: ...")]
    for i, (o, s) in enumerate(out):
        y = 20 + i * 58
        b += path(f"M174 95 L250 {y + 20}", MUT, m, w=1.5)
        b += rect(254, y, 140, 40, PLANE, TEAL, rx=8)
        b += t(324, y + 25, o, 12.5, TEAL, weight=700, mono=True)
        b += arrow(398, y + 20, 438, y + 20, m, ORG)
        b += t(446, y + 25, s, 13, ORG, "start", 700, True)
    return svg(620, 196, b, "Cùng lời gọi a.Speak: Dog in Gau gau, Cat in Meo meo, Animal in ba chấm", m)


FIGS = dict(cay=fig_cay, dahinh=fig_dahinh)
