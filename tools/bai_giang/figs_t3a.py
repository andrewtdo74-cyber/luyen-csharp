"""Hinh cho bai t3a (Toan tu so hoc)."""
from hinh_chung import *


def fig_candy():
    m = "mk-t3a1"
    b = t(380, 24, "17 viên kẹo chia đều cho 5 bạn", 15, INK, weight=700)
    for g in range(5):
        x = 30 + g * 120
        b += rect(x, 44, 104, 96, PLANE, AC, sw=1.6)
        b += t(x + 52, 64, f"bạn {g + 1}", 12, AC, weight=700)
        for k in range(3):
            b += f'<circle cx="{x + 24 + k * 28}" cy="104" r="11" fill="{AC}"/>'
    xr = 640
    b += rect(xr, 44, 104, 96, PLANE, ORG, sw=1.6)
    b += t(xr + 52, 64, "còn dư", 12, ORG, weight=700)
    for k in range(2):
        b += f'<circle cx="{xr + 36 + k * 30}" cy="104" r="11" fill="{ORG}"/>'
    b += t(260, 176, "17 / 5 = 3   (mỗi bạn được 3)", 16, AC, weight=700, mono=True)
    b += t(600, 176, "17 % 5 = 2   (dư 2)", 16, ORG, weight=700, mono=True)
    b += t(380, 206, "Với hai số nguyên, / cho phần chia được, % cho phần dư. Không có kẹo nào bị cắt đôi.", 13, MUT)
    return svg(760, 220, b, "17 viên kẹo chia cho 5 bạn: mỗi bạn 3 viên là 17 / 5 = 3, còn dư 2 viên là 17 % 5 = 2", m)


def fig_order():
    m = "mk-t3a2"
    b = ""
    for i, (expr, s1, r1, s2, r2, c, note) in enumerate([
        ("2 + 3 * 4", "3 * 4", "12", "2 + 12", "14", AC, "* làm trước +"),
        ("(2 + 3) * 4", "(2 + 3)", "5", "5 * 4", "20", TEAL, "( ) làm trước hết")]):
        x = 10 + i * 380
        b += rect(x, 10, 360, 180, PLANE)
        b += t(x + 180, 42, expr, 22, INK, weight=700, mono=True)
        b += num(x + 30, 84, 1, c)
        b += t(x + 54, 90, f"{s1}  →  {r1}", 16, c, "start", 700, True)
        b += num(x + 30, 126, 2, c)
        b += t(x + 54, 132, f"{s2}  →  {r2}", 16, c, "start", 700, True)
        b += t(x + 180, 172, note, 13, MUT, weight=600)
    return svg(760, 200, b, "Thứ tự tính: 2 + 3 * 4 tính 3 * 4 trước được 14; (2 + 3) * 4 tính trong ngoặc trước được 20", m)


def fig_digits():
    m = "mk-t3a3"
    b = ""
    def digits(x, y, ds, hi=None, col=INK):
        s = ""
        for i, d in enumerate(ds):
            c = ORG if hi == i else col
            s += rect(x + i * 48, y, 42, 52, BG, c, rx=8, sw=2 if hi == i else 1.4)
            s += t(x + i * 48 + 21, y + 35, d, 24, c, weight=700, mono=True)
        return s
    b += t(130, 28, "n = 472", 16, INK, weight=700, mono=True)
    b += digits(60, 44, "472", 2)
    b += arrow(214, 70, 262, 70, m)
    b += t(238, 60, "% 10", 13, ORG, weight=700, mono=True)
    b += digits(272, 44, "2", 0)
    b += t(380, 76, "chữ số cuối (hàng đơn vị)", 13, ORG, "start", 700)
    b += digits(60, 134, "472", 2, INK)
    b += f'<path d="M150 128L196 194" stroke="{RED}" stroke-width="3"/>'
    b += arrow(214, 160, 262, 160, m)
    b += t(238, 150, "/ 10", 13, AC, weight=700, mono=True)
    b += digits(272, 134, "47", None, AC)
    b += t(380, 166, "bỏ chữ số cuối", 13, AC, "start", 700)
    b += t(380, 220, "Kết hợp: 472 / 10 % 10 = 47 % 10 = 7 (chữ số hàng chục)", 13, MUT)
    return svg(760, 234, b, "472 % 10 bằng 2 là chữ số cuối; 472 / 10 bằng 47 là bỏ chữ số cuối", m)


def fig_trap():
    m = "mk-t3a4"
    rows = [("7 / 2", "3", "int / int → int, bỏ phần lẻ", RED),
            ("7.0 / 2", "3.5", "có một số double → kết quả double", TEAL),
            ("(double)7 / 2", "3.5", "đổi 7 thành double TRƯỚC khi chia", TEAL),
            ("(double)(7 / 2)", "3", "chia xong (=3) rồi mới đổi: quá muộn", ORG)]
    b = ""
    for i, (e, r, note, c) in enumerate(rows):
        y = 12 + i * 50
        b += rect(10, y, 740, 42, PLANE)
        b += t(28, y + 27, e, 16, INK, "start", 700, True)
        b += t(250, y + 27, "→", 16, MUT, "start")
        b += t(280, y + 27, r, 16, c, "start", 700, True)
        b += t(350, y + 27, note, 13, c, "start", 700)
    return svg(760, 214, b, "Bẫy chia số nguyên: 7/2 bằng 3; 7.0/2 và (double)7/2 bằng 3.5; (double)(7/2) vẫn bằng 3", m)


FIGS = dict(candy=fig_candy, order=fig_order, digits=fig_digits, trap=fig_trap)
