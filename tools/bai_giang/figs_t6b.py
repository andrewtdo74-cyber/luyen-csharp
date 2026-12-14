"""Hinh cho bai t6b (break, continue, vong lap long)."""
from hinh_chung import *


def fig_bc():
    m = "mk-t6b1"
    b = t(20, 24, "for i = 1 .. 10:  if (i % 3 == 0) continue;  if (i > 8) break;  in i", 13.5, INK, "start", 700, True)
    for i in range(1, 11):
        x = 40 + (i - 1) * 70
        if i == 10:
            c, lab = RED, "break"
        elif i % 3 == 0:
            c, lab = ORG, "continue"
        else:
            c, lab = TEAL, "in ra"
        b += rect(x - 26, 44, 52, 52, "var(--accent-soft)" if c == TEAL else PLANE, c, rx=8, sw=2)
        b += t(x, 78, str(i), 20, c, weight=700, mono=True)
        b += t(x, 116, lab, 11.5, c, weight=700)
    b += lines(20, 156, ["continue: bỏ phần còn lại của vòng NÀY, nhảy sang vòng kế tiếp (3, 6, 9 không được in).",
                         "break: thoát HẲN vòng lặp (tới 10 thì dừng, không còn vòng nào nữa).",
                         "Kết quả: 1 2 4 5 7 8"], 13, INK, gap=22)
    return svg(760, 214, b, "i từ 1 tới 10: 3, 6, 9 bị bỏ qua bởi continue; 10 gặp break nên thoát; in ra 1 2 4 5 7 8", m)


def fig_nested():
    m = "mk-t6b2"
    b = t(20, 24, "vòng ngoài: row (hàng)  ·  vòng trong: col (cột) chạy từ 1 tới row", 13.5, INK, "start", 700)
    for r in range(1, 4):
        y = 40 + (r - 1) * 56
        b += t(30, y + 32, f"row = {r}", 14, AC, "start", 700, True)
        for c in range(1, 4):
            x = 150 + (c - 1) * 56
            on = c <= r
            b += rect(x, y, 48, 46, CON_BG if on else BG, LINE if on else LINE, rx=6, sw=1)
            if on:
                b += t(x + 24, y + 32, "*", 22, "#ffd43b", weight=700, mono=True)
        b += t(330, y + 22, f"col chạy 1 → {r}: in {r} dấu *", 13, TEAL, "start", 700)
        b += t(330, y + 40, "rồi WriteLine() xuống dòng", 12, MUT, "start")
    for c in range(1, 4):
        b += t(174 + (c - 1) * 56, 222, f"col {c}", 11.5, MUT, weight=700, mono=True)
    return svg(760, 234, b, "Vòng lặp lồng: row bằng 1 in 1 dấu sao, row bằng 2 in 2 dấu sao, row bằng 3 in 3 dấu sao", m)


FIGS = dict(bc=fig_bc, nested=fig_nested)
