"""Hinh cho bai t16a (async/await)."""
from hinh_chung import *


def fig_thutu():
    m = "mk-t16a1"
    b = t(120, 22, "code chính", 13, AC, weight=700)
    b += t(430, 22, "WorkAsync()", 13, ORG, weight=700, mono=True)
    ev = [(0, "in 1", AC), (1, "in 2", ORG), (0, "in 3", AC), (1, "… chờ 100ms …", MUT), (1, "in 4", ORG), (0, "in 5", AC)]
    for i, (side, s, c) in enumerate(ev):
        y = 40 + i * 34
        x = 60 if side == 0 else 360
        b += rect(x, y, 140, 26, PLANE, c, rx=6)
        b += t(x + 70, y + 18, s, 12.5, c, weight=700)
        if i < 5:
            nx = 60 if ev[i + 1][0] == 0 else 360
            b += path(f"M{x + 70} {y + 26} L{nx + 70} {y + 34}", MUT, m, w=1.2)
    b += t(220, 128, "← await: nhường lại", 11.5, MUT, "start")
    b += t(220, 200, "await t: chờ →", 11.5, MUT, "start")
    return svg(560, 250, b, "Thứ tự: code chính in 1, WorkAsync in 2 rồi nhường lại, code chính in 3 rồi chờ, WorkAsync in 4, code chính in 5", m)


def fig_whenall():
    m = "mk-t16a2"
    sc = 0.9
    b = t(20, 22, "Lần lượt (await từng cái)", 13, RED, "start", 700)
    b += rect(20, 32, 300 * sc, 26, PLANE, ORG, rx=4)
    b += t(20 + 150 * sc, 50, "Ca phe 300", 12, INK, mono=True)
    b += rect(20 + 300 * sc, 32, 200 * sc, 26, PLANE, TEAL, rx=4)
    b += t(20 + 400 * sc, 50, "Banh mi 200", 12, INK, mono=True)
    b += t(20 + 500 * sc + 10, 50, "≈ 500ms", 12.5, RED, "start", 700)
    b += t(20, 96, "Cùng lúc (Task.WhenAll)", 13, TEAL, "start", 700)
    b += rect(20, 106, 300 * sc, 26, PLANE, ORG, rx=4)
    b += t(20 + 150 * sc, 124, "Ca phe 300", 12, INK, mono=True)
    b += rect(20, 138, 200 * sc, 26, PLANE, TEAL, rx=4)
    b += t(20 + 100 * sc, 156, "Banh mi 200", 12, INK, mono=True)
    b += t(20 + 300 * sc + 10, 124, "≈ 300ms (bằng việc lâu nhất)", 12.5, TEAL, "start", 700)
    return svg(600, 180, b, "Làm lần lượt mất khoảng 500ms; WhenAll làm cùng lúc chỉ khoảng 300ms", m)


FIGS = dict(thutu=fig_thutu, whenall=fig_whenall)
