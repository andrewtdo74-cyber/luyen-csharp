"""Hinh cho bai t5b (switch va toan tu ba ngoi)."""
from hinh_chung import *


def fig_switch():
    m = "mk-t5b1"
    b = box(70, 150, "day", "6", AC, w=90, h=56, vsize=24)
    cases = [("case 1", '"Thu Hai"'), ("case 2", '"Thu Ba"'), ("case 6 / case 7", '"Cuoi tuan"'), ("default", '"Ngay khac"')]
    for i, (c, out) in enumerate(cases):
        y = 40 + i * 64
        hit = i == 2
        col = AC if hit else MUT
        b += rect(250, y - 22, 200, 44, "var(--accent-soft)" if hit else PLANE, col, rx=8, sw=2 if hit else 1.2)
        b += t(350, y + 5, c, 14, col, weight=700, mono=True)
        b += path(f"M120 150Q185 {y} 246 {y}", col, m if hit else None, 3 if hit else 1.2, dash=not hit)
        if hit:
            b += path(f"M452 {y}L520 {y}", AC, m, 3)
            b += f'<rect x="528" y="{y - 18}" width="150" height="36" rx="7" fill="{CON_BG}"/>'
            b += con_text(540, y + 6, "Cuoi tuan", 15)
    b += lines(480, 232, ["switch so giá trị của day với", "từng case. Khớp case nào thì", "chạy case đó tới chữ break.", "Không khớp case nào → default."], 12.5, MUT)
    return svg(760, 300, b, "switch như bộ chuyển hướng: day bằng 6 khớp case 6 nên in Cuoi tuan; không khớp case nào thì chạy default", m)


def fig_ternary():
    m = "mk-t5b2"
    fs = 24
    cw = fs * CW
    x0, y0 = 40, 60
    toks = [("n % 2 == 0", AC, "điều kiện"), (" ? ", ORG, "nếu đúng →"), ('"Chan"', TEAL, "lấy cái này"), (" : ", ORG, "nếu sai →"), ('"Le"', RED, "lấy cái này")]
    b = t(x0, 24, "string kq =", 15, MUT, "start", 600, True)
    cx = x0
    for k, (s, c, lab) in enumerate(toks):
        w = len(s) * cw
        b += t(cx, y0, s.replace(" ", "&#160;").replace('"', "&quot;"), fs, c, "start", 700, True)
        mid = cx + w / 2
        b += f'<path d="M{cx + 4} {y0 + 10}L{cx + 4} {y0 + 16}L{cx + w - 4} {y0 + 16}L{cx + w - 4} {y0 + 10}" stroke="{c}" stroke-width="2" fill="none"/>'
        b += t(mid, y0 + (38 if k % 2 == 0 else 62), lab, 13, c, weight=700)
        cx += w
    b += t(360, 160, "Đọc: \"n chia hết cho 2 à? Đúng thì lấy Chan, sai thì lấy Le.\"", 13.5, INK, weight=600)
    return svg(720, 176, b, "Toán tử ba ngôi: điều kiện, dấu hỏi, giá trị khi đúng, dấu hai chấm, giá trị khi sai", m)


FIGS = dict(switch=fig_switch, ternary=fig_ternary)
