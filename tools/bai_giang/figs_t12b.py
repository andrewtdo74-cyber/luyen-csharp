"""Hinh cho bai t12b (abstract class, interface)."""
from hinh_chung import *


def fig_abstract():
    m = "mk-t12b1"
    b = rect(200, 14, 200, 96, PLANE, AC, rx=10, sw=2, extra='stroke-dasharray="6 4"')
    b += t(300, 36, "abstract class Shape", 13, AC, weight=700, mono=True)
    b += t(216, 64, "abstract Area();", 12.5, RED, "start", 700, True)
    b += t(216, 88, "Print() { ... }", 12.5, INK, "start", 400, True)
    b += t(420, 64, "← chưa có thân", 12, RED, "start", 700)
    b += t(420, 88, "← dùng chung", 12, MUT, "start")
    for i, (n, f) in enumerate([("Circle", "π × R × R"), ("Rect", "W × H")]):
        x = 60 + i * 300
        b += path(f"M{x + 90} 152 L300 114", MUT, m, w=1.5)
        b += rect(x, 156, 180, 60, "var(--accent-soft)", TEAL, rx=8, sw=1.5)
        b += t(x + 90, 178, n, 13.5, TEAL, weight=700, mono=True)
        b += t(x + 90, 202, f"Area() = {f}", 12.5, ORG, weight=700, mono=True)
    return svg(600, 230, b, "Shape abstract có Area chưa có thân và Print dùng chung; Circle và Rect tự viết Area", m)


def fig_interface():
    m = "mk-t12b2"
    b = rect(220, 14, 180, 60, "var(--accent-soft)", ORG, rx=10, sw=2)
    b += t(310, 38, "interface IPayable", 13, ORG, weight=700, mono=True)
    b += t(310, 60, "GetAmount()", 12.5, INK, mono=True)
    for i, (n, v) in enumerate([("Invoice", "1000"), ("Salary", "500"), ("Rent", "...")]):
        x = 30 + i * 195
        b += path(f"M{x + 85} 128 L310 78", MUT, m, w=1.5, dash=True)
        b += rect(x, 132, 170, 52, PLANE, TEAL, rx=8)
        b += t(x + 85, 154, n, 13.5, TEAL, weight=700, mono=True)
        b += t(x + 85, 174, f"GetAmount() → {v}", 12, INK, mono=True)
    b += t(414, 48, "← các class ký hợp đồng (implement)", 12, MUT, "start", 700)
    return svg(660, 200, b, "Invoice, Salary, Rent cùng implement IPayable nên đều có GetAmount", m)


FIGS = {"abstract": fig_abstract, "interface": fig_interface}
