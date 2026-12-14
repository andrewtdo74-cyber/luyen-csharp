"""Hinh cho bai t16c (du an tong hop)."""
from hinh_chung import *


def fig_kientruc():
    m = "mk-t16c1"
    b = rect(20, 70, 130, 56, PLANE, MUT, rx=8)
    b += t(85, 94, "thu-vien.txt", 12.5, MUT, weight=700, mono=True)
    b += t(85, 114, "file (Level 13)", 11, MUT)
    b += rect(230, 60, 170, 76, "var(--accent-soft)", AC, rx=10, sw=2)
    b += t(315, 86, "List&lt;Book&gt;", 14, AC, weight=700, mono=True)
    b += t(315, 108, "dữ liệu trong RAM", 11.5, INK)
    b += t(315, 124, "(Level 10, 11)", 11, MUT)
    b += arrow(152, 86, 226, 86, m, TEAL)
    b += t(189, 76, "Load", 11.5, TEAL, weight=700, mono=True)
    b += arrow(226, 112, 152, 112, m, ORG)
    b += t(189, 130, "Save", 11.5, ORG, weight=700, mono=True)
    fs = ["Xem (ToString)", "Thêm (Ask)", "Mượn (FirstOrDefault)", "Tìm (Where)"]
    for i, f in enumerate(fs):
        y = 14 + i * 44
        b += rect(470, y, 170, 34, PLANE, TEAL, rx=6)
        b += t(555, y + 22, f, 12, INK, weight=700)
        b += path(f"M404 98 L466 {y + 17}", MUT, m, w=1)
    b += t(555, 200, "menu: while + switch", 12, TEAL, weight=700)
    return svg(660, 212, b, "File thư viện được nạp vào List Book; các chức năng xem, thêm, mượn, tìm làm việc trên List; thoát thì lưu lại", m)


def fig_luong():
    m = "mk-t16c2"
    b = pill(80, 40, 120, 36, "Load()", TEAL, size=13)
    b += arrow(80, 60, 80, 90, m, MUT)
    b += rect(20, 94, 240, 50, PLANE, AC, rx=8, sw=1.5)
    b += t(140, 116, "in menu, đọc lựa chọn", 12.5, INK, weight=700)
    b += t(140, 134, "switch → gọi hàm", 12, AC, mono=True)
    b += path("M260 120 C330 120 330 60 270 60 C230 60 200 80 200 92", AC, m, w=1.5)
    b += t(345, 86, "chọn 1–4: lặp lại", 12, AC, "start", 700)
    b += arrow(140, 146, 140, 182, m, ORG)
    b += t(150, 170, 'chọn "0" → break', 12, ORG, "start", 700, True)
    b += pill(140, 202, 160, 36, "Save() + Tạm biệt", ORG, size=12.5)
    return svg(520, 230, b, "Chương trình nạp dữ liệu, lặp menu gọi các hàm, chọn 0 thì thoát vòng lặp và lưu", m)


FIGS = dict(kientruc=fig_kientruc, luong=fig_luong)
