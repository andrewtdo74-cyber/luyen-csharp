"""Hinh cho bai t4a (ReadLine va Parse, ep kieu)."""
from hinh_chung import *


def fig_read():
    m = "mk-t4a1"
    cw = 15 * CW
    b = ""
    titles = ["① Write in câu hỏi", "② ReadLine: chờ bạn gõ", "③ Enter: chữ vào biến"]
    for i, tt in enumerate(titles):
        x = 10 + i * 250
        b += t(x + 115, 22, tt, 13.5, [AC, ORG, TEAL][i], weight=700)
        b += console(x, 34, 230, 92, "Kết quả")
        b += con_text(x + 14, 84, "Nhap ten: ")
        if i == 0:
            b += cursor_at(x + 14 + 10 * cw, 84)
        if i == 1:
            b += con_text(x + 14 + 10 * cw, 84, "An", 15, "#7fd3c4")
            b += cursor_at(x + 14 + 12 * cw, 84)
            b += t(x + 115, 112, "chương trình đứng chờ…", 11.5, "#aab1bd")
        if i == 2:
            b += con_text(x + 14 + 10 * cw, 84, "An", 15, "#7fd3c4")
            b += cursor_at(x + 14, 108)
        if i < 2:
            b += arrow(x + 232, 80, x + 248, 80, m)
    b += code_line(20, 164, 'string ten = Console.ReadLine();', 14)
    b += arrow(330, 160, 420, 160, m)
    b += box(500, 160, "ten", '"An"', TEAL, w=110, h=50, vsize=18)
    b += t(570, 166, "kiểu string", 12.5, MUT, "start")
    return svg(760, 196, b, "Write in câu hỏi; ReadLine dừng chương trình chờ người dùng gõ; nhấn Enter thì chữ An được cất vào biến ten", m)


def fig_parse():
    m = "mk-t4a2"
    b = ""
    b += box(80, 60, "chuoi", '"25"', TEAL, w=110, h=54, vsize=20)
    b += t(80, 112, "string: hai ký tự 2 và 5", 12, TEAL)
    b += arrow(145, 60, 255, 60, m)
    b += t(200, 48, "int.Parse(...)", 13, ORG, weight=700, mono=True)
    b += box(320, 60, "so", "25", AC, w=110, h=54, vsize=20)
    b += t(320, 112, "int: con số 25", 12, AC)
    b += rect(430, 22, 320, 96, PLANE)
    b += t(446, 50, 'chuoi + 1  →  "251"', 15, RED, "start", 700, True)
    b += t(446, 72, "chữ + số = nối chữ", 12, RED, "start")
    b += t(446, 98, "so + 1     →  26", 15, AC, "start", 700, True)
    return svg(760, 130, b, "int.Parse đổi chuỗi 25 thành số 25; cộng 1 vào chuỗi thì ra 251, cộng 1 vào số thì ra 26", m)


def fig_cast():
    m = "mk-t4a3"
    rows = [("(int)9.8", "9", "cắt bỏ phần lẻ (không làm tròn)", ORG),
            ("Convert.ToInt32(9.8)", "10", "làm tròn về số nguyên gần nhất", AC),
            ("9.8.ToString()", '"9.8"', "đổi số thành chuỗi", TEAL),
            ("int.Parse(\"9\")", "9", "đổi chuỗi thành số", TEAL)]
    b = ""
    for i, (e, r, note, c) in enumerate(rows):
        y = 10 + i * 46
        b += rect(10, y, 740, 38, PLANE)
        b += t(26, y + 25, e, 14.5, INK, "start", 700, True)
        b += t(300, y + 25, "→  " + r, 14.5, c, "start", 700, True)
        b += t(410, y + 25, note, 13, c, "start", 600)
    return svg(760, 196, b, "Ép kiểu: (int)9.8 bằng 9; Convert.ToInt32(9.8) bằng 10; ToString đổi số thành chuỗi; int.Parse đổi chuỗi thành số", m)


FIGS = dict(read=fig_read, parse=fig_parse, cast=fig_cast)
