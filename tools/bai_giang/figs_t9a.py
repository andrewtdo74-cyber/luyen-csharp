"""Hinh cho bai t9a (khai bao va goi phuong thuc)."""
from hinh_chung import *


def fig_cautao():
    m = "mk-t9a1"
    parts = [("static", 6, MUT), ("int", 4, ORG), ("Add", 4, AC), ("(int a, int b)", 14, TEAL)]
    x0, y = 30, 40
    b = ""
    x = x0
    labels = ["tạm luôn viết", "kiểu trả về", "tên hàm", "tham số (nguyên liệu)"]
    for k, ((s, n, c), lab) in enumerate(zip(parts, labels)):
        w = len(s) * 16 * CW
        b += t(x, y, s, 16, c, "start", 700, True)
        b += path(f"M{x} {y + 8} H{x + w}", c, w=2)
        ly = y + 30 + (k % 2) * 22
        b += path(f"M{x + w / 2} {y + 10} V{ly - 12}", c, w=1)
        b += t(x + w / 2, ly, lab, 12, c, weight=700)
        x += w + 16 * CW
    b += t(x0, y + 86, "{", 16, INK, "start", 700, True)
    b += t(x0 + 30, y + 112, "return a + b;", 16, INK, "start", 700, True)
    b += t(x0, y + 138, "}", 16, INK, "start", 700, True)
    b += t(x0 + 220, y + 112, "← thân hàm: trả kết quả về chỗ gọi", 12.5, MUT, "start")
    return svg(560, 196, b, "Các phần của hàm: static, kiểu trả về int, tên Add, tham số int a và int b, thân hàm return a cộng b", m)


def fig_goi():
    m = "mk-t9a2"
    b = t(20, 28, "int kq = Add(3, 4);", 15, INK, "start", 700, True)
    b += pill(80, 90, 100, 40, "3, 4", TEAL)
    b += arrow(132, 90, 210, 90, m, TEAL)
    b += t(170, 78, "đưa vào", 11.5, TEAL, weight=700)
    b += rect(214, 56, 170, 68, "var(--accent-soft)", AC, rx=10, sw=2)
    b += t(299, 84, "Add", 16, AC, weight=700, mono=True)
    b += t(299, 106, "a = 3, b = 4", 12.5, INK, mono=True)
    b += arrow(388, 90, 466, 90, m, ORG)
    b += t(427, 78, "return", 11.5, ORG, weight=700, mono=True)
    b += pill(510, 90, 70, 40, "7", ORG)
    b += t(20, 160, "Add(3, 4) được thay bằng 7, nên kq = 7", 13, INK, "start")
    return svg(580, 178, b, "Gọi Add với 3 và 4, hàm trả về 7", m)


FIGS = dict(cautao=fig_cautao, goi=fig_goi)
