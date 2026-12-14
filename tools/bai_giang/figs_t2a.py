"""Hinh cho bai t2a (Bien - chiec hop co ten)."""
from hinh_chung import *


def fig_parts():
    m = "mk-t2a1"
    fs = 32
    cw = fs * CW
    x0, y0 = 120, 70
    toks = [("int", AC, "kiểu: loại hộp", 0), (" ", INK, "", 0), ("soBan", INK, "tên hộp", 1), (" ", INK, "", 0),
            ("=", ORG, "cất vào", 0), (" ", INK, "", 0), ("3", TEAL, "giá trị", 1), (";", RED, "hết lệnh", 2)]
    b = ""
    cx = x0
    for s, c, lab, row in toks:
        w = len(s) * cw
        if s.strip():
            b += t(cx, y0, s, fs, c, "start", 700, True)
            mid = cx + w / 2
            ly = (130, 168, 206)[row]
            b += f'<path d="M{cx + 2} {y0 + 10}L{cx + 2} {y0 + 17}L{cx + w - 2} {y0 + 17}L{cx + w - 2} {y0 + 10}" stroke="{c}" stroke-width="2" fill="none"/>'
            b += f'<path d="M{mid} {y0 + 17}L{mid} {ly - 15}" stroke="{c}" stroke-width="1.4" stroke-dasharray="3 3"/>'
            b += t(mid, ly, lab, 13.5, c, weight=700)
        cx += w
    b += arrow(cx + 20, 58, cx + 70, 58, m)
    b += box(cx + 130, 62, "soBan", "3", TEAL, w=96, h=60)
    b += t(cx + 130, 118, "kiểu int: chỉ đựng số nguyên", 11.5, AC)
    b += t(330, 244, "Đọc: \"Tạo một hộp loại int, tên là soBan, cất số 3 vào.\"", 14, INK, weight=600)
    return svg(660, 258, b, "Các phần của lệnh int soBan = 3: int là kiểu, soBan là tên, dấu bằng là cất vào, 3 là giá trị; kết quả là hộp soBan chứa 3", m)


def fig_kinds():
    m = "mk-t2a2"
    items = [("int", "tuoi", "25", "số nguyên", AC), ("double", "gia", "19.5", "số có phần lẻ", ORG),
             ("string", "ten", '"An"', "chữ (chuỗi)", TEAL), ("bool", "daXong", "true", "đúng / sai", RED), ("char", "hang", "'A'", "một ký tự", INK)]
    b = ""
    for i, (k, n, v, d, c) in enumerate(items):
        cx = 80 + i * 150
        b += t(cx, 24, k, 16, c, weight=700, mono=True)
        b += t(cx, 44, d, 12.5, MUT)
        b += box(cx, 92, n, v, c, w=116, h=56, vsize=20)
    b += t(380, 150, "Mỗi loại hộp chỉ đựng đúng loại dữ liệu của nó: không cất chữ vào hộp int được.", 13, MUT)
    return svg(760, 162, b, "Năm loại hộp: int số nguyên, double số có phần lẻ, string chữ, bool đúng sai, char một ký tự", m)


def fig_overwrite():
    m = "mk-t2a3"
    b = ""
    b += t(110, 24, "int soBan = 3;", 14, INK, weight=600, mono=True)
    b += box(110, 80, "soBan", "3")
    b += arrow(170, 80, 250, 80, m)
    b += t(210, 70, "soBan = 5;", 12.5, ORG, weight=700, mono=True)
    b += t(330, 24, "sau khi gán lại", 14, INK, weight=600)
    b += box(330, 80, "soBan", "5", AC)
    b += f'<g opacity=".75">{t(400, 58, "3", 16, RED, mono=True)}<path d="M393 53L408 53" stroke="{RED}" stroke-width="2"/></g>'
    b += t(400, 76, "mất", 11, RED)
    b += lines(450, 60, ["Không có int ở đầu: hộp đã có sẵn,", "chỉ thay giá trị bên trong.", "Giá trị cũ bị ghi đè, mất hẳn."], 13, MUT)
    return svg(760, 130, b, "Gán lại: hộp soBan đang chứa 3, sau lệnh soBan = 5 thì chứa 5, số 3 cũ mất", m)


def fig_copy():
    m = "mk-t2a4"
    b = ""
    steps = [("int a = 2;", ("2", None)), ("int b = a;", ("2", "2")), ("a = 7;", ("7", "2"))]
    for i, (code, (va, vb)) in enumerate(steps):
        x = 20 + i * 250
        b += rect(x - 10, 10, 230, 150, PLANE)
        b += t(x + 105, 36, f"Sau dòng {i + 1}:  {code}", 13, INK, weight=700, mono=False)
        b += box(x + 55, 100, "a", va, AC if i == 2 else INK, w=80, h=54, vsize=22)
        b += box(x + 160, 100, "b", vb or "?", TEAL if vb else MUT, w=80, h=54, vsize=22)
        if i == 1:
            b += f'<path d="M{x + 80} 76Q{x + 108} 50 {x + 136} 76" stroke="{TEAL}" stroke-width="2" fill="none" marker-end="url(#{m})"/>'
            b += t(x + 108, 58, "chép", 11, TEAL, weight=700)
    b += t(380, 182, "b = a chỉ CHÉP giá trị lúc đó. Đổi a về sau, b không đổi theo.", 13, MUT)
    return svg(760, 194, b, "Chép giá trị: a bằng 2, b = a nên b bằng 2; sau đó a = 7 nhưng b vẫn bằng 2", m)


def fig_quote():
    m = "mk-t2a5"
    b = box(70, 60, "soBan", "3", w=80, h=54, vsize=22)
    cards = [('Console.WriteLine("soBan");', "soBan", "có nháy: in đúng chữ \"soBan\"", ORG),
             ("Console.WriteLine(soBan);", "3", "không nháy: in thứ trong hộp", TEAL)]
    for i, (code, out, note, c) in enumerate(cards):
        y = 16 + i * 64
        b += code_line(150, y + 24, code, 14)
        b += arrow(390, y + 19, 420, y + 19, m)
        b += f'<rect x="428" y="{y}" width="76" height="34" rx="7" fill="{CON_BG}"/>'
        b += con_text(440, y + 23, out, 15)
        b += t(516, y + 23, note, 12.5, c, "start", 700)
    return svg(760, 150, b, "Có nháy kép thì in chữ soBan; không có nháy thì in giá trị 3 trong hộp soBan", m)


FIGS = dict(parts=fig_parts, kinds=fig_kinds, overwrite=fig_overwrite, copy=fig_copy, quote=fig_quote)
