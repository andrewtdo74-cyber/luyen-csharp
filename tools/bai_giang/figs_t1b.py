"""Hinh cho bai t1b (Write va WriteLine)."""
from hinh_chung import *


def fig_compare():
    m = "mk-t1b1"
    b = ""
    fs, cw = 15, 15 * CW
    for i, (title, code, col, note) in enumerate([
        ("Write", 'Console.Write("Xin ");', ORG, "in chữ, vị trí viết ĐỨNG YÊN ngay sau chữ"),
        ("WriteLine", 'Console.WriteLine("Xin ");', AC, "in chữ, rồi vị trí viết XUỐNG đầu dòng mới")]):
        x = 10 + i * 380
        b += rect(x, 10, 360, 210, PLANE)
        b += t(x + 180, 38, title, 17, col, weight=700, mono=True)
        b += code_line(x + 20, 70, code, 13.5)
        b += console(x + 20, 88, 320, 92, "Kết quả")
        b += con_text(x + 36, 140, "Xin ")
        if i == 0:
            b += cursor_at(x + 36 + 4 * cw, 140)
        else:
            b += cursor_at(x + 36, 164)
        b += t(x + 180, 204, note, 12.5, col, weight=700)
    b += t(380, 244, "Vạch vàng = chỗ chữ TIẾP THEO sẽ được in ra.", 13, MUT)
    return svg(760, 256, b, "So sánh Write và WriteLine: sau Write vị trí viết đứng ngay sau chữ; sau WriteLine vị trí viết xuống đầu dòng mới", m)


def fig_steps():
    m = "mk-t1b2"
    fs, cw = 15, 15 * CW
    code = ['Console.Write("Xin ");', 'Console.WriteLine("chao");', 'Console.WriteLine("An");']
    states = [(["Xin "], (0, 4)), (["Xin chao"], (1, 0)), (["Xin chao", "An"], (2, 0))]
    b = ""
    for i, (c, (rows, (cr, cc))) in enumerate(zip(code, states)):
        x = 10 + i * 250
        b += t(x + 115, 24, f"Sau dòng {i + 1}", 13.5, INK, weight=700)
        b += code_line(x + 4, 48, c, 11.8)
        b += console(x, 62, 230, 120, "Kết quả")
        for j, r in enumerate(rows):
            b += con_text(x + 16, 112 + j * 26, r)
        b += cursor_at(x + 16 + cc * cw, 112 + cr * 26)
        if i < 2:
            b += arrow(x + 232, 122, x + 248, 122, m)
    return svg(760, 194, b, "Từng bước: sau Write Xin vị trí viết ở cùng dòng; WriteLine chao nối vào và xuống dòng; WriteLine An in ở dòng hai", m)


def fig_space():
    m = "mk-t1b3"
    b = ""
    rows = [('Console.Write("Xin ");', 'Console.WriteLine("chao");', "Xin chao", TEAL, "có dấu cách → hai từ tách nhau"),
            ('Console.Write("Xin");', 'Console.WriteLine("chao");', "Xinchao", RED, "thiếu dấu cách → hai từ dính nhau")]
    for i, (c1, c2, out, col, note) in enumerate(rows):
        y = 10 + i * 100
        b += rect(10, y, 740, 88, PLANE)
        b += code_line(28, y + 34, c1, 13.5)
        b += code_line(28, y + 62, c2, 13.5)
        b += arrow(300, y + 44, 340, y + 44, m)
        b += f'<rect x="350" y="{y + 22}" width="150" height="40" rx="8" fill="{CON_BG}"/>'
        b += con_text(366, y + 48, out, 16)
        b += t(520, y + 48, note, 13, col, "start", 700)
    if True:
        b += f'<rect x="{28 + 18 * 13.5 * CW}" y="27" width="{13.5 * CW}" height="22" rx="3" fill="none" stroke="{TEAL}" stroke-width="2"/>'
    return svg(760, 202, b, "Có dấu cách trong chuỗi Xin thì in Xin chao; thiếu dấu cách thì in Xinchao", m)


FIGS = dict(compare=fig_compare, steps=fig_steps, space=fig_space)
