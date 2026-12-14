"""Hinh cho bai t1c (Ky tu dac biet trong chuoi)."""
from hinh_chung import *


def chips(x, y, parts, size=15):
    """parts: list (chuoi, mau, la_dac_biet). Ve tung o ky tu."""
    s, cx = "", x
    cw = size * CW
    for txt, col, sp in parts:
        w = len(txt) * cw + 10
        s += rect(cx, y - size - 6, w, size + 14, "var(--accent-soft)" if sp else BG, col, rx=5, sw=2 if sp else 1)
        s += t(cx + 5, y, txt.replace(" ", "&#160;"), size, col, "start", 700 if sp else 500, True)
        cx += w + 4
    return s, cx


def fig_escape():
    m = "mk-t1c1"
    b = ""
    b += code_line(30, 40, 'Console.WriteLine("Dong 1\\nDong 2");', 17)
    b += t(30, 76, "Máy đọc chuỗi trong nháy, từng ký tự một:", 13.5, MUT, "start")
    parts = [("D", INK, 0), ("o", INK, 0), ("n", INK, 0), ("g", INK, 0), (" ", INK, 0), ("1", INK, 0), ("\\n", ORG, 1),
             ("D", INK, 0), ("o", INK, 0), ("n", INK, 0), ("g", INK, 0), (" ", INK, 0), ("2", INK, 0)]
    s, endx = chips(30, 120, parts)
    b += s
    b += t(30 + 6 * (15 * CW + 14) + 14, 156, "\\ + n = MỘT lệnh \"xuống dòng\"", 13, ORG, "middle", 700)
    b += arrow(endx + 16, 112, endx + 60, 112, m)
    b += console(endx + 66, 62, 170, 100, "Kết quả")
    b += con_text(endx + 82, 112, "Dong 1")
    b += con_text(endx + 82, 138, "Dong 2")
    return svg(760, 176, b, "Chuỗi Dong 1 dấu gạch ngược n Dong 2: hai ký tự gạch ngược và n gộp thành một lệnh xuống dòng, nên in ra hai dòng", m)


def fig_tab():
    m = "mk-t1c2"
    b = ""
    b += code_line(20, 30, 'Console.WriteLine("Ten:\\tAn");', 14)
    b += code_line(20, 56, 'Console.WriteLine("Tuoi:\\t25");', 14)
    b += code_line(20, 82, 'Console.WriteLine("Nghe nghiep:\\tBien tap");', 14)
    x0, y0, cw = 20, 150, 16 * CW
    b += console(10, 98, 740, 150, "Kết quả (các vạch mờ là mốc tab, cứ 8 ô một mốc)")
    for k in range(0, 5):
        xx = x0 + 8 + k * 8 * cw
        b += f'<path d="M{xx:.0f} 132L{xx:.0f} 236" stroke="#ffd43b" stroke-opacity=".35" stroke-dasharray="4 4"/>'
        b += t(xx + 3, 244, str(k * 8), 10, "#8a93a3", "start", 400, True)
    rows = [("Ten:", "An"), ("Tuoi:", "25"), ("Nghe nghiep:", "Bien tap")]
    for i, (a, c) in enumerate(rows):
        y = y0 + i * 30
        b += con_text(x0 + 8, y, a, 16)
        col = ((len(a) // 8) + 1) * 8
        b += f'<path d="M{x0 + 8 + len(a) * cw + 3:.0f} {y - 5}L{x0 + 8 + col * cw - 4:.0f} {y - 5}" stroke="{ORG}" stroke-width="2" marker-end="url(#{m})"/>'
        b += con_text(x0 + 8 + col * cw, y, c, 16)
    return svg(760, 258, b, "Ký tự tab nhảy tới mốc 8, 16 kế tiếp nên các cột thẳng hàng; chữ Nghe nghiep dài hơn 8 ký tự nên nhảy tới mốc 16", m)


def fig_trap():
    m = "mk-t1c3"
    b = ""
    b += rect(10, 10, 740, 100, PLANE, RED, sw=1.6)
    b += t(30, 38, "Muốn in đường dẫn D:\\new\\tai lieu nhưng viết:", 13.5, RED, "start", 700)
    b += code_line(30, 70, 'Console.WriteLine("D:\\new\\tai lieu");', 15)
    b += t(30, 98, "máy hiểu \\n là xuống dòng, \\t là tab", 12.5, ORG, "start", 700)
    b += arrow(560, 66, 600, 66, m)
    b += f'<rect x="610" y="34" width="128" height="62" rx="8" fill="{CON_BG}"/>'
    b += con_text(622, 58, "D:", 14)
    b += con_text(622, 82, "ew   ai lieu", 14)
    b += rect(10, 124, 740, 76, PLANE, TEAL, sw=1.6)
    b += t(30, 150, "Sửa: gấp đôi dấu \\, hoặc đặt @ trước chuỗi", 13.5, TEAL, "start", 700)
    b += code_line(30, 180, 'Console.WriteLine("D:\\\\new\\\\tai lieu");', 13.5)
    b += code_line(390, 180, 'Console.WriteLine(@"D:\\new\\tai lieu");', 13.5)
    return svg(760, 210, b, "Bẫy đường dẫn: D:\\new\\tai lieu bị hiểu thành xuống dòng và tab; sửa bằng hai dấu gạch ngược hoặc chuỗi có @", m)


FIGS = dict(escape=fig_escape, tab=fig_tab, trap=fig_trap)
