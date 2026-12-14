"""Hinh cho bai t2b (Ghep bien vao cau, var, const)."""
from hinh_chung import *


def fig_fill():
    m = "mk-t2b1"
    b = ""
    b += box(90, 54, "tenSach", '"Clean Code"', TEAL, w=150, h=50, vsize=15)
    b += box(250, 54, "soBan", "3", AC, w=80, h=50, vsize=20)
    y = 130
    parts = [("$\"Sach: ", INK, 0), ("{tenSach}", TEAL, 1), (" - con ", INK, 0), ("{soBan}", AC, 1), (" ban\"", INK, 0)]
    cx, cw = 30, 17 * CW
    pos = {}
    for s, c, hole in parts:
        w = len(s) * cw
        if hole:
            b += rect(cx - 2, y - 20, w + 4, 28, "var(--accent-soft)", c, rx=6, sw=2)
            pos[s] = cx + w / 2
        b += t(cx, y, s.replace(" ", "&#160;"), 17, c, "start", 700, True)
        cx += w
    b += f'<path d="M90 82L{pos["{tenSach}"]:.0f} {y - 24}" stroke="{TEAL}" stroke-width="2" marker-end="url(#{m})" stroke-dasharray="5 4"/>'
    b += f'<path d="M250 82L{pos["{soBan}"]:.0f} {y - 24}" stroke="{AC}" stroke-width="2" marker-end="url(#{m})" stroke-dasharray="5 4"/>'
    b += arrow(200, y + 12, 200, y + 40, m)
    b += f'<rect x="130" y="{y + 46}" width="{(len("Sach: Clean Code - con 3 ban") * 15 * CW) + 28:.0f}" height="40" rx="8" fill="{CON_BG}"/>'
    b += con_text(144, y + 72, "Sach: Clean Code - con 3 ban", 15)
    b += t(30, 248, "Mỗi chỗ {tên biến} là một \"lỗ trống\". Khi chạy, máy mở hộp tương ứng và điền giá trị vào lỗ.", 13, MUT, "start")
    return svg(760, 262, b, "String interpolation: chuỗi có dấu đô la với các lỗ tenSach và soBan, máy điền giá trị từ hộp vào, in ra Sach: Clean Code - con 3 ban", m)


def fig_plus():
    m = "mk-t2b2"
    b = ""
    b += code_line(20, 30, 'Console.WriteLine("Tuoi: " + 20 + 5);', 15)
    steps = [('"Tuoi: " + 20', '"Tuoi: 20"', "chữ + số = nối thành chữ"), ('"Tuoi: 20" + 5', '"Tuoi: 205"', "vẫn là chữ + số = nối tiếp")]
    for i, (a, r, note) in enumerate(steps):
        y = 64 + i * 46
        b += num(34, y + 10, i + 1, ORG)
        b += t(58, y + 15, a, 14.5, INK, "start", 600, True)
        b += t(250, y + 15, "→  " + r, 14.5, ORG, "start", 700, True)
        b += t(430, y + 15, note, 12.5, MUT, "start")
    b += rect(14, 168, 732, 48, PLANE, TEAL, sw=1.6)
    b += code_line(30, 198, 'Console.WriteLine($"Tuoi: {20 + 5}");', 14.5)
    b += t(400, 198, "→  Tuoi: 25   (tính trong { } trước)", 14, TEAL, "start", 700)
    return svg(760, 226, b, "Bẫy nối chuỗi: Tuoi cộng 20 cộng 5 được Tuoi: 205 vì máy nối từ trái sang phải; dùng ngoặc nhọn trong chuỗi đô la thì ra 25", m)


def fig_varconst():
    m = "mk-t2b3"
    b = rect(10, 10, 360, 160, PLANE)
    b += t(190, 38, "var: máy tự đoán kiểu", 15, AC, weight=700)
    b += code_line(30, 76, 'var thanhPho = "Ha Noi";', 14)
    b += code_line(30, 104, "var soLuong = 10;", 14)
    b += t(300, 76, "→ string", 13, AC, "start", 700, True)
    b += t(300, 104, "→ int", 13, AC, "start", 700, True)
    b += t(190, 148, "đoán từ giá trị bên phải dấu =", 12.5, MUT)
    b += rect(390, 10, 360, 160, PLANE)
    b += t(570, 38, "const: hộp có khóa", 15, ORG, weight=700)
    b += box(500, 98, "Pi", "3.14", ORG, w=110, h=56, vsize=20)
    b += f'<rect x="548" y="60" width="18" height="14" rx="3" fill="{ORG}"/><path d="M551 60v-5a6 6 0 0 1 12 0v5" stroke="{ORG}" stroke-width="2.2" fill="none"/>'
    b += lines(580, 90, ["tạo xong là cố định,", "gán lại → lỗi đỏ"], 12.5, MUT)
    b += t(570, 148, "dùng cho giá trị không bao giờ đổi", 12.5, MUT)
    return svg(760, 180, b, "var để máy tự đoán kiểu từ giá trị; const là hằng số, tạo xong không đổi được", m)


FIGS = dict(fill=fig_fill, plus=fig_plus, varconst=fig_varconst)
