"""Hinh cho bai t6a (for, while, do-while)."""
from hinh_chung import *


def fig_parts():
    m = "mk-t6a1"
    fs = 22
    cw = fs * CW
    x0, y0 = 30, 50
    toks = [("for (", INK, None), ("int i = 1", AC, ("① bắt đầu", "chạy 1 lần duy nhất")), ("; ", INK, None),
            ("i <= 5", ORG, ("② điều kiện", "kiểm tra TRƯỚC mỗi vòng")), ("; ", INK, None),
            ("i++", TEAL, ("④ bước nhảy", "chạy SAU mỗi vòng")), (")", INK, None)]
    b = ""
    cx = x0
    for s, c, lab in toks:
        w = len(s) * cw
        b += t(cx, y0, s.replace(" ", "&#160;"), fs, c, "start", 700, True)
        if lab:
            mid = cx + w / 2
            b += f'<path d="M{cx + 3} {y0 + 9}L{cx + 3} {y0 + 15}L{cx + w - 3} {y0 + 15}L{cx + w - 3} {y0 + 9}" stroke="{c}" stroke-width="2" fill="none"/>'
            dy = 44 if c == ORG else 0
            b += f'<path d="M{mid} {y0 + 15}L{mid} {y0 + 24 + dy}" stroke="{c}" stroke-width="1.4" stroke-dasharray="3 3"/>'
            b += t(mid, y0 + 38 + dy, lab[0], 13.5, c, weight=700)
            b += t(mid, y0 + 55 + dy, lab[1], 11.5, MUT)
        cx += w
    b += code_line(x0, 166, "{", 18)
    b += code_line(x0 + 40, 194, 'Console.WriteLine($"Lan {i}");', 16)
    b += code_line(x0, 222, "}", 18)
    b += t(x0 + 520, 194, "③ thân vòng lặp: việc lặp lại", 13.5, INK, "start", 700)
    return svg(760, 238, b, "Các phần của vòng for: bắt đầu int i bằng 1, điều kiện i nhỏ hơn hoặc bằng 5, bước nhảy i++, thân vòng lặp", m)


def fig_trace():
    m = "mk-t6a2"
    b = ""
    rows = [("1", "1 <= 5 ✓", "Lan 1"), ("2", "2 <= 5 ✓", "Lan 2"), ("3", "3 <= 5 ✓", "Lan 3"), ("4", "4 <= 5 ✓", "Lan 4"), ("5", "5 <= 5 ✓", "Lan 5"), ("6", "6 <= 5 ✗", "→ thoát vòng lặp")]
    heads = ["i", "② điều kiện", "③ in ra", "④ i++"]
    xs = [40, 150, 330, 520]
    for k, h in enumerate(heads):
        b += t(xs[k], 26, h, 13.5, [AC, ORG, INK, TEAL][k], "start", 700)
    for i, (iv, cond, out) in enumerate(rows):
        y = 56 + i * 30
        last = i == 5
        b += rect(24, y - 20, 700, 28, PLANE if not last else "var(--accent-soft)", LINE, rx=6, sw=1)
        b += t(xs[0], y, iv, 14.5, AC, "start", 700, True)
        b += t(xs[1], y, cond, 14.5, RED if last else ORG, "start", 700, True)
        b += t(xs[2], y, out, 14.5, RED if last else INK, "start", 600 if last else 500, not last)
        if not last:
            b += t(xs[3], y, f"i thành {int(iv) + 1}", 13, TEAL, "start", 600)
    return svg(760, 240, b, "Bảng theo dõi vòng for: i từ 1 đến 5 điều kiện đúng và in Lan 1 đến Lan 5; i bằng 6 điều kiện sai nên thoát", m)


def fig_while():
    m = "mk-t6a3"
    b = t(20, 24, "while (n > 0) { n /= 10; count++; }", 14.5, INK, "start", 700, True)
    vals = [("1234", 0), ("123", 1), ("12", 2), ("1", 3), ("0", 4)]
    for i, (n, c) in enumerate(vals):
        x = 70 + i * 150
        last = i == 4
        b += box(x, 82, "n", n, RED if last else AC, w=96, h=50, vsize=20)
        b += box(x, 150, "count", str(c), TEAL, w=96, h=46, vsize=18)
        b += t(x, 196, "0 > 0 ✗ dừng" if last else f"{n} > 0 ✓", 12.5, RED if last else ORG, weight=700, mono=True)
        if i < 4:
            b += arrow(x + 50, 82, x + 98, 82, m)
            b += t(x + 74, 70, "/10", 11, MUT, weight=700, mono=True)
    return svg(760, 214, b, "Vòng while đếm chữ số: n từ 1234 thành 123, 12, 1, 0; count tăng từ 0 lên 4; khi n bằng 0 thì dừng", m)


def fig_dowhile():
    m = "mk-t6a4"
    b = ""
    for k, (title, first, c) in enumerate([("while: kiểm tra TRƯỚC", True, AC), ("do-while: làm TRƯỚC, kiểm tra SAU", False, ORG)]):
        x = 10 + k * 380
        b += rect(x, 10, 360, 250, PLANE)
        b += t(x + 180, 36, title, 14, c, weight=700)
        cx = x + 140
        if first:
            b += diamond(cx, 90, 150, 56, "đúng?", c)
            b += pill(cx, 170, 150, 40, "làm việc", INK, mono=False)
            b += path(f"M{cx} 118L{cx} 146", TEAL, m) + t(cx + 8, 136, "đúng", 11, TEAL, "start", 700)
            b += path(f"M{cx - 75} 170L{cx - 110} 170L{cx - 110} 90L{cx - 80} 90", MUT, m)
            b += path(f"M{cx + 75} 90L{cx + 150} 90L{cx + 150} 230", RED, m) + t(cx + 112, 82, "sai", 11, RED, weight=700)
            b += t(cx + 150, 250, "thoát", 11.5, RED, weight=700)
            b += t(x + 180, 222, "", 1)
        else:
            b += pill(cx, 90, 150, 40, "làm việc", INK, mono=False)
            b += diamond(cx, 172, 150, 56, "đúng?", c)
            b += path(f"M{cx} 110L{cx} 142", MUT, m)
            b += path(f"M{cx - 75} 172L{cx - 110} 172L{cx - 110} 90L{cx - 78} 90", TEAL, m) + t(cx - 110, 200, "đúng: lặp", 11, TEAL, weight=700)
            b += path(f"M{cx + 75} 172L{cx + 150} 172L{cx + 150} 230", RED, m) + t(cx + 112, 164, "sai", 11, RED, weight=700)
            b += t(cx + 150, 250, "thoát", 11.5, RED, weight=700)
    b += t(380, 282, "do-while luôn chạy ít nhất 1 lần. while có thể không chạy lần nào nếu ngay từ đầu điều kiện đã sai.", 12.5, MUT)
    return svg(760, 296, b, "while kiểm tra điều kiện trước khi làm; do-while làm trước rồi mới kiểm tra nên chạy ít nhất một lần", m)


FIGS = dict(parts=fig_parts, trace=fig_trace, whileloop=fig_while, dowhile=fig_dowhile)
