"""Hinh cho bai t8a (phuong thuc cua string)."""
from hinh_chung import *


def cells(x0, y, s, hl=None, w=48):
    b = ""
    for i, ch in enumerate(s):
        x = x0 + i * w
        on = hl and hl[0] <= i < hl[0] + hl[1]
        b += rect(x, y, w, 48, "var(--accent-soft)" if on else PLANE, ORG if on else LINE, rx=0, sw=2 if on else 1)
        b += t(x + w / 2, y + 32, "␣" if ch == " " else ch, 20, MUT if ch == " " else INK, weight=700, mono=True)
        b += t(x + w / 2, y + 68, str(i), 12, TEAL, weight=700, mono=True)
    return b


def fig_day():
    m = "mk-t8a1"
    b = t(20, 26, 'string s = "Hello";', 15, INK, "start", 700, True)
    b += cells(40, 44, "Hello")
    b += t(300, 74, "s.Length = 5", 14, AC, "start", 700, True)
    b += t(300, 98, "s[0] = 'H'   s[4] = 'o'", 14, INK, "start", 400, True)
    b += t(40, 136, "chỉ số ↑ (đếm từ 0)", 12, MUT, "start")
    return svg(560, 150, b, "Chuỗi Hello gồm 5 ký tự với chỉ số 0 đến 4", m)


def fig_batbien():
    m = "mk-t8a2"
    b = pill(110, 60, 160, 46, '"Hello"', TEAL)
    b += t(110, 30, "t", 14, TEAL, weight=700, mono=True)
    b += arrow(195, 60, 330, 60, m, AC)
    b += t(262, 48, ".ToUpper()", 13, AC, weight=700, mono=True)
    b += pill(420, 60, 160, 46, '"HELLO"', ORG)
    b += t(420, 30, "chuỗi MỚI", 13, ORG, weight=700)
    b += lines(20, 120, ["t.ToUpper();      → chuỗi mới bị bỏ đi, t vẫn là \"Hello\"",
                         "t = t.ToUpper();  → t trỏ sang chuỗi mới \"HELLO\""], 13.5, INK, mono=True, gap=26)
    return svg(560, 170, b, "ToUpper tạo chuỗi mới HELLO, chuỗi cũ Hello giữ nguyên; phải gán lại để giữ", m)


def fig_sub():
    m = "mk-t8a3"
    s = "  Hello CSharp  "
    b = t(20, 24, 's.Substring(2, 5)', 15, INK, "start", 700, True)
    b += cells(20, 40, s, (2, 5), w=40)
    b += t(20 + 2 * 40 + 100, 140, 'bắt đầu ở 2, lấy 5 ký tự → "Hello"', 13.5, ORG, weight=700)
    return svg(680, 156, b, "Substring 2, 5 cắt chữ Hello từ vị trí 2 đến 6", m)


FIGS = dict(day=fig_day, batbien=fig_batbien, sub=fig_sub)
