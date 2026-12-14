"""Hinh cho bai t8b (char va StringBuilder)."""
from hinh_chung import *


def fig_charstr():
    m = "mk-t8b1"
    b = pill(130, 60, 120, 50, "'a'", TEAL)
    b += t(130, 112, "char: đúng 1 ký tự", 13, TEAL, weight=700)
    b += t(130, 132, "nháy đơn", 12, MUT)
    b += pill(400, 60, 120, 50, '"a"', AC)
    b += t(400, 112, "string: dãy ký tự", 13, AC, weight=700)
    b += t(400, 132, "nháy kép (có thể dài)", 12, MUT)
    return svg(540, 150, b, "char a viết bằng nháy đơn; string a viết bằng nháy kép", m)


def fig_ma():
    m = "mk-t8b2"
    b = ""
    for i, ch in enumerate("ABCDE"):
        x = 40 + i * 92
        b += rect(x, 20, 76, 48, PLANE, LINE, rx=6)
        b += t(x + 38, 52, f"'{ch}'", 18, INK, weight=700, mono=True)
        b += t(x + 38, 92, str(65 + i), 16, ORG, weight=700, mono=True)
    b += t(510, 52, "ký tự", 12.5, MUT, "start")
    b += t(510, 92, "mã số", 12.5, ORG, "start", 700)
    b += t(40, 128, "(int)'A' = 65      (char)('A' + 1) = 'B'      'a' = 97      '0' = 48", 13, INK, "start", 400, True)
    return svg(600, 146, b, "A, B, C, D, E có mã 65 đến 69", m)


def fig_sb():
    m = "mk-t8b3"
    b = t(20, 24, "Ghép bằng +  (mỗi lần một chuỗi mới)", 13.5, RED, "start", 700)
    for i, s in enumerate(["0,", "0,1,", "0,1,2,", "0,1,2,3,"]):
        x = 20 + i * 135
        b += rect(x, 38, 120, 36, PLANE, LINE, rx=6)
        b += t(x + 60, 61, s, 13, INK, mono=True)
    b += t(20, 112, "StringBuilder  (ghi thêm vào cùng một chỗ, cuối cùng ToString() một lần)", 13.5, TEAL, "start", 700)
    b += rect(20, 126, 300, 36, "var(--accent-soft)", TEAL, rx=6, sw=1.5)
    b += t(170, 149, "0,1,2,3,4,  ← Append, Append…", 13, INK, mono=True)
    b += arrow(330, 144, 420, 144, m, TEAL)
    b += pill(490, 144, 130, 36, '"0,1,2,3,4"', TEAL, size=13)
    return svg(580, 180, b, "Ghép bằng dấu cộng tạo nhiều chuỗi mới; StringBuilder ghi thêm vào một chỗ rồi ToString một lần", m)


FIGS = dict(charstr=fig_charstr, ma=fig_ma, sb=fig_sb)
