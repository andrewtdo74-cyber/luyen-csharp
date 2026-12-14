#!/usr/bin/env python3
"""Hinh SVG cho bai t1a (Console.WriteLine)."""
from hinh_chung import *


def fig_rider():
    m = "mk-rider"
    b = f'<rect x="10" y="10" width="740" height="330" rx="12" fill="{PLANE}" stroke="{INK}" stroke-width="1.4"/>'
    b += t(30, 36, "Rider", 14, INK, "start", 700)
    # nut Run
    b += f'<rect x="652" y="20" width="84" height="26" rx="6" fill="{BG}" stroke="{LINE}"/>'
    b += f'<path d="M666 26L666 40L678 33z" fill="#2f9e44"/>'
    b += t(686, 38, "Run", 13, INK, "start", 600)
    b += f'<rect x="642" y="14" width="104" height="38" rx="9" fill="none" stroke="{ORG}" stroke-width="2.5" stroke-dasharray="6 4"/>'
    # cay thu muc
    b += f'<rect x="24" y="58" width="150" height="160" rx="8" fill="{BG}" stroke="{LINE}"/>'
    b += t(36, 80, "Explorer", 12, MUT, "start", 600)
    b += t(40, 104, "▾ HocCSharp", 12.5, INK, "start", 500)
    b += f'<rect x="50" y="113" width="104" height="22" rx="5" fill="var(--accent-soft)"/>'
    b += t(58, 129, "Program.cs", 12.5, AC, "start", 700)
    # editor
    b += editor(186, 58, 550, 160)
    b += t(204, 110, "1", 13, MUT, "start", 400, True) + code_line(226, 110, 'Console.WriteLine("Xin chao!");')
    b += t(204, 136, "2", 13, MUT, "start", 400, True) + code_line(226, 136, 'Console.WriteLine("Toi dang hoc C#");')
    # run panel
    b += console(24, 228, 712, 100)
    b += t(40, 280, "Xin chao!", 15, CON_INK, "start", 500, True)
    b += t(40, 304, "Toi dang hoc C#", 15, CON_INK, "start", 500, True)
    # chu thich
    b += t(640, 74, "① bấm để chạy (Shift + F10)", 12.5, ORG, "end", 700)
    b += t(720, 200, "② bạn viết code ở đây", 12.5, AC, "end", 700)
    b += t(720, 300, "③ kết quả hiện ở đây", 12.5, "#7fd3c4", "end", 700)
    return svg(760, 350, b, "Màn hình Rider: nút Run ở góc trên bên phải, file Program.cs ở giữa để viết code, khung Run ở dưới hiện kết quả", m)


def fig_parts():
    m = "mk-parts"
    fs = 30
    cw = fs * CW
    x0, y0 = 40, 70
    toks = [("Console", INK, "màn hình chữ", 0), (".", MUT, "của nó", 1), ("WriteLine", AC, "viết ra một dòng", 0),
            ("(", MUT, "mở ngoặc", 1), ('"Xin chao"', TEAL, "chữ cần in", 2), (")", MUT, "đóng ngoặc", 1),
            (";", RED, "hết câu lệnh", 0)]
    b = ""
    cx = x0
    for s, c, lab, row in toks:
        w = len(s) * cw
        b += t(cx, y0, s.replace('"', "&quot;"), fs, c, "start", 700, True)
        mid = cx + w / 2
        ly = (132, 172, 212)[row]
        b += f'<path d="M{cx + 2} {y0 + 10}L{cx + 2} {y0 + 17}L{cx + w - 2} {y0 + 17}L{cx + w - 2} {y0 + 10}" stroke="{c}" stroke-width="2" fill="none"/>'
        b += f'<path d="M{mid} {y0 + 17}L{mid} {ly - 15}" stroke="{c}" stroke-width="1.4" stroke-dasharray="3 3"/>'
        b += t(mid, ly, lab, 13.5, c, weight=700)
        cx += w
    b += t(x0, 250, "Đọc cả câu: \"Màn hình ơi, viết ra một dòng chữ: Xin chao. Hết lệnh.\"", 14, INK, "start", 600)
    return svg(640, 268, b, "Các phần của lệnh Console.WriteLine(\"Xin chao\");: Console là màn hình chữ, WriteLine là viết ra một dòng, chữ trong nháy kép là chữ cần in, dấu chấm phẩy là hết lệnh", m)


def fig_order():
    m = "mk-order"
    lines = ['Console.WriteLine("Mot");', 'Console.WriteLine("Hai");', 'Console.WriteLine();', 'Console.WriteLine("Ba");']
    outs = ["Mot", "Hai", "", "Ba"]
    b = editor(10, 10, 380, 196)
    b += console(480, 10, 270, 196)
    for i, (ln, o) in enumerate(zip(lines, outs)):
        y = 70 + i * 36
        b += t(26, y, str(i + 1), 13, MUT, "start", 400, True) + code_line(48, y, ln, 14)
        b += t(500, y, o if o else "(dòng trống)", 15 if o else 12, CON_INK if o else "#8a93a3", "start", 500, bool(o),
               "" if o else 'font-style="italic"')
        b += arrow(372, y - 5, 492, y - 5, m, TEAL if o else ORG, dash=not o)
    b += t(380, 232, "Máy làm lần lượt từ dòng 1 xuống dòng 4. Mỗi lệnh WriteLine cho ra đúng một dòng kết quả.", 13, MUT)
    return svg(760, 246, b, "Bốn dòng code ứng với bốn dòng kết quả: Mot, Hai, một dòng trống, Ba", m)


def fig_cursor():
    m = "mk-cur"
    b = ""
    steps = [("Trước khi chạy", []), ('Sau lệnh 1', ["Mot"]), ('Sau lệnh 2', ["Mot", "Hai"])]
    for i, (title, rows) in enumerate(steps):
        x = 10 + i * 250
        b += console(x, 30, 230, 130, title)
        for j, r in enumerate(rows):
            b += t(x + 16, 80 + j * 26, r, 15, CON_INK, "start", 500, True)
        cy = 80 + len(rows) * 26
        b += f'<rect x="{x + 16}" y="{cy - 15}" width="3" height="19" fill="#ffd43b"/>'
        if i < 2:
            b += arrow(x + 232, 96, x + 248, 96, m)
    b += t(380, 18, "Vạch vàng là \"vị trí viết\": chữ tiếp theo sẽ hiện ở đó", 13.5, INK, weight=700)
    b += t(380, 190, "WriteLine = gõ chữ, rồi nhấn Enter. Vạch vàng luôn nhảy xuống đầu dòng mới.", 13, MUT)
    return svg(760, 204, b, "Vị trí viết trong cửa sổ kết quả: sau mỗi lệnh WriteLine, vị trí viết nhảy xuống đầu dòng tiếp theo", m)


def fig_quote():
    m = "mk-quote"
    b = ""
    cards = [('Console.WriteLine("5 + 3");', "5 + 3", "Có nháy kép: in y nguyên từng ký tự", TEAL),
             ("Console.WriteLine(5 + 3);", "8", "Không nháy kép: máy tính phép cộng rồi in kết quả", AC)]
    for i, (code, out, note, c) in enumerate(cards):
        x = 10 + i * 375
        b += f'<rect x="{x}" y="10" width="360" height="160" rx="12" fill="{PLANE}" stroke="{LINE}"/>'
        b += code_line(x + 18, 46, code, 14.5)
        b += arrow(x + 180, 60, x + 180, 84, m)
        b += f'<rect x="{x + 110}" y="88" width="140" height="40" rx="8" fill="{CON_BG}"/>'
        b += t(x + 180, 115, out, 18, CON_INK, weight=700, mono=True)
        b += t(x + 180, 156, note, 12.5, c, weight=700)
    return svg(760, 180, b, "So sánh: có nháy kép thì in ra chữ 5 + 3, không có nháy kép thì máy tính và in ra 8", m)


FIGS = dict(rider=fig_rider, parts=fig_parts, order=fig_order, cursor=fig_cursor, quote=fig_quote)

