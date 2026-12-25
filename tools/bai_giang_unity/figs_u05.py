#!/usr/bin/env python3
"""Hinh SVG cho buoi 5 (ke hoach, vong choi, Prefab, Instantiate, dem lui, khoang cach, trang thai, dem 1)."""
from math import cos, radians, sin
from hinh_unity import *

DO, XANH = "#d9483b", "#4c9a3f"


def tao(x, y, r=18):
    """Qua tao co cuong va la."""
    return (f'<path d="M{x} {y - r * .8:.1f}C{x - r * .5:.1f} {y - r * 1.25:.1f} {x - r * 1.15:.1f} {y - r * .8:.1f} {x - r} {y + r * .1:.1f}C{x - r * .9:.1f} {y + r * .9:.1f} {x - r * .3:.1f} {y + r * 1.1:.1f} {x} {y + r * .9:.1f}'
            f'C{x + r * .3:.1f} {y + r * 1.1:.1f} {x + r * .9:.1f} {y + r * .9:.1f} {x + r} {y + r * .1:.1f}C{x + r * 1.15:.1f} {y - r * .8:.1f} {x + r * .5:.1f} {y - r * 1.25:.1f} {x} {y - r * .8:.1f}z" fill="{DO}" stroke="rgb(0 0 0/.3)"/>'
            f'<path d="M{x} {y - r * .8:.1f}Q{x + 1} {y - r * 1.2:.1f} {x + r * .2:.1f} {y - r * 1.45:.1f}" stroke="#6b4a2b" stroke-width="{r * .14:.1f}" fill="none"/>'
            f'<path d="M{x + r * .15:.1f} {y - r * 1.15:.1f}q{r * .5:.1f} {-r * .5:.1f} {r * .85:.1f} {-r * .1:.1f}q{-r * .4:.1f} {r * .4:.1f} {-r * .85:.1f} {r * .1:.1f}z" fill="{XANH}"/>'
            f'<ellipse cx="{x - r * .45:.1f}" cy="{y - r * .3:.1f}" rx="{r * .2:.1f}" ry="{r * .32:.1f}" fill="rgb(255 255 255/.45)"/>')


def gio(x, y, w=96, h=44):
    """Gio dan, (x, y) la giua mieng gio."""
    a, b = w / 2, w * .36
    o = f'<path d="M{x - a} {y}L{x + a} {y}L{x + b:.1f} {y + h}L{x - b:.1f} {y + h}z" fill="#c4935a" stroke="#7a5630" stroke-width="2" stroke-linejoin="round"/>'
    for i in range(1, 4):
        k = i / 4
        o += f'<path d="M{x - a + (a - b) * k:.1f} {y + h * k:.1f}L{x + a - (a - b) * k:.1f} {y + h * k:.1f}" stroke="#7a5630" stroke-width="1.4"/>'
    for i in range(1, 7):
        k = i / 7
        o += f'<path d="M{x - a + w * k:.1f} {y}L{x - b + b * 2 * k:.1f} {y + h}" stroke="#7a5630" stroke-width="1.2"/>'
    return o + f'<rect x="{x - a - 4}" y="{y - 5}" width="{w + 8}" height="9" rx="4" fill="#d8aa70" stroke="#7a5630" stroke-width="1.6"/>'


VT = ((210, 96), (420, 178), (590, 60), (330, 262))


def _nhan(col):
    return t(20, 34, "Diem 4/10&#160;&#160;&#160;Mang 3", 16, col, "start", 700, True)


def fig_canh_khoi():
    b = "".join(f'<circle cx="{x}" cy="{y}" r="20" fill="#d6d6d6" stroke="#8c8c8c" stroke-width="1.5"/>' for x, y in VT)
    b += '<rect x="340" y="322" width="104" height="32" fill="#dcdcdc" stroke="#8c8c8c" stroke-width="1.5"/>' + _nhan("#1d2733")
    return svg(760, 400, scene_view("cl-u5c1", 0, 0, 760, 400, b), "Bản khối: táo là hình cầu xám, giỏ là khối hộp xám, nền trống", "mk-u5c1")


def fig_canh_hinh():
    b = '<circle cx="660" cy="80" r="34" fill="#ffe08a"/><path d="M0 330Q190 250 380 318T760 296L760 400L0 400z" fill="#8cc07a"/><path d="M0 356Q240 330 480 356T760 350L760 400L0 400z" fill="#6da75c"/>'
    b += '<rect x="66" y="180" width="30" height="190" fill="#7a5a3a"/>' + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>' for x, y, r, c in ((40, 150, 56, "#4f8f46"), (124, 146, 58, "#4f8f46"), (82, 96, 66, "#5a9d50")))
    b += "".join(tao(x, y, 20) for x, y in VT) + gio(392, 318, 108, 46) + _nhan("#1d2733")
    return svg(760, 400, scene_view("cl-u5c2", 0, 0, 760, 400, b), "Bản có hình: táo đỏ, giỏ đan, cây và đồi cỏ; vị trí mọi vật giống hệt bản khối", "mk-u5c2")


def fig_vongchoi():
    m = "mk-u5vc"
    b = ""
    P = ((160, 40, "Nhìn", "thấy táo sắp rơi ở đâu"), (450, 40, "Chạy", "đẩy giỏ tới đó"), (450, 150, "Hứng", "chạm thì được điểm"), (160, 150, "Quả mới", "rơi ở chỗ khác"))
    for i, (x, y, h, d) in enumerate(P):
        b += rect(x, y, 200, 62, BG, AC, sw=2) + num(x + 24, y + 31, i + 1, AC) + t(x + 48, y + 27, h, 15.5, INK, "start", 700) + t(x + 48, y + 47, d, 12.5, MUT, "start")
    b += path("M364 71L444 71", AC, m, 2.4) + path("M550 106L550 144", AC, m, 2.4) + path("M446 181L366 181", AC, m, 2.4) + path("M260 146L260 108", AC, m, 2.4)
    b += t(405, 131, "khoảng 1 đến 2 giây mỗi vòng", 13, AC, weight=700)
    return svg(760, 226, b, "Vòng chơi bốn bước: nhìn, chạy, hứng, quả mới, rồi quay lại nhìn, mỗi vòng khoảng 1 đến 2 giây", m)


def fig_bacot():
    b = ""
    for i, (h, d, c, rows) in enumerate((("Phải có", "thiếu là chưa chơi được", RED, ("Giỏ chạy qua lại", "Táo rơi", "Hứng thì có điểm", "Thắng, thua, chơi lại")),
                                         ("Nên có", "làm khi cột đầu đã xong", ORG, ("Táo vàng 3 điểm", "Càng lâu rơi càng nhanh", "Âm thanh khi hứng")),
                                         ("Để sau", "ghi lại cho khỏi quên", MUT, ("Nhiều loại giỏ", "Bảng xếp hạng", "Màn 2, màn 3")))):
        x = 10 + i * 252
        b += rect(x, 10, 236, 214, BG, c, sw=2) + t(x + 118, 36, h, 16, c if c != MUT else INK, weight=700) + t(x + 118, 56, d, 12.5, MUT)
        for k, r in enumerate(rows):
            b += rect(x + 14, 70 + k * 37, 208, 30, PLANE, LINE, rx=7) + t(x + 26, 90 + k * 37, r, 13.5, INK, "start", 600 if i == 0 else 500)
    return svg(760, 234, b, "Ba cột: phải có gồm giỏ, táo rơi, điểm, thắng thua; nên có gồm táo vàng, tăng tốc, âm thanh; để sau gồm nhiều giỏ, bảng xếp hạng, thêm màn", "mk-u5bc")


def fig_prefab():
    m = "mk-u5pf"
    b = win(10, 14, 230, 190, "Project") + t(28, 62, "Assets / Prefabs", 12.5, MUT, "start") + rect(66, 76, 116, 106, "var(--accent-soft)", AC, sw=2) + tao(124, 122, 24) + t(124, 172, "Tao", 14, AC, weight=700)
    b += t(125, 226, "Khuôn: một file", 13.5, AC, weight=700)
    b += scene_view("cl-u5pf", 330, 14, 420, 190, tao(400, 70, 18) + tao(520, 130, 18) + tao(660, 92, 28) + "".join(t(x, y, "Tao(Clone)", 12, "#1d2733", weight=600, mono=True) for x, y in ((400, 108), (520, 168), (660, 142))))
    b += path("M244 108L324 108", AC, m, 2.6) + t(284, 96, "đúc", 13, AC, weight=700)
    b += t(540, 226, "Vật trong màn. Quả bên phải sửa Scale riêng nên to hơn.", 13, MUT)
    return svg(760, 238, b, "Khuôn Tao trong Project đúc ra ba quả táo trong màn chơi, một quả được sửa Scale riêng nên to hơn", m)


def fig_instantiate():
    m = "mk-u5in"
    b = rect(90, 12, 580, 46, BG, AC, sw=2)
    s, x = "Instantiate(mauTao, cho, Quaternion.identity);", 110
    w = 17 * CW
    b += t(x, 41, s, 17, INK, "start", 700, True)
    for a, n, c, h, d, cx in ((12, 6, AC, "Khuôn nào", "ô kéo từ Project", 180), (20, 3, TEAL, "Đặt ở đâu", "một Vector3", 382), (25, 19, ORG, "Xoay thế nào", "identity là không xoay", 590)):
        x1 = x + a * w
        mid = x1 + n * w / 2
        b += f'<path d="M{x1:.1f} 48L{x1 + n * w:.1f} 48" stroke="{c}" stroke-width="3"/>' + path(f"M{mid:.1f} 60L{cx} 92", c, None, 1.8)
        b += rect(cx - 94, 92, 188, 54, PLANE, c, sw=1.6) + t(cx, 114, h, 14.5, c, weight=700) + t(cx, 134, d, 12.5, MUT)
    return svg(760, 156, b, "Instantiate nhận ba thứ: khuôn mauTao, vị trí cho, và góc xoay Quaternion.identity", m)


def fig_nhip():
    m = "mk-u5nh"
    x0, y0, k = 100, 150, 130
    b = path(f"M{x0} {y0}L740 {y0}", MUT, m, 1.6) + t(740, y0 + 38, "giây", 12.5, MUT, "end") + t(88, 48, "1.2", 13, INK, "end", 600, True) + t(88, y0 + 5, "0", 13, INK, "end", 600, True) + t(20, 24, "choTao", 13.5, AC, "start", 700, True)
    b += f'<path d="M{x0} 44L740 44" stroke="{LINE}" stroke-dasharray="4 4"/>'
    d = ""
    for i in range(4):
        x, x2 = x0 + i * 1.2 * k, x0 + (i + 1) * 1.2 * k
        d += f"M{x:.0f} {y0}L{x:.0f} 44L{min(x2, 730):.0f} {y0 if x2 <= 730 else 44 + (730 - x) / (x2 - x) * (y0 - 44):.0f}"
        b += tao(round(x), y0 + 26, 10) + t(round(x) + 18, y0 + 32, f"{i * 1.2:.1f}".replace("0.0", "0"), 12.5, INK, "start", 600, True)
    b += path(d, AC, None, 2.6) + t(x0 + 1.2 * k + 12, 34, "về 0: thả táo, vặn lại 1.2", 12.5, AC, "start", 700)
    return svg(760, 198, b, "Biến choTao giảm từ 1.2 về 0 rồi được vặn lại; mỗi lần về 0 thả một quả táo, ở giây 0, 1.2, 2.4 và 3.6", m)


def fig_khoangcach():
    m = "mk-u5kc"
    b = ""
    for i, (dx, dy, kq, c, s) in enumerate(((78, -92, "còn xa: 1.7 lớn hơn 1", MUT, "1.7"), (34, -38, "hứng được: 0.7 nhỏ hơn 1", "var(--ok)", "0.7"))):
        cx, cy = 190 + i * 380, 150
        b += f'<circle cx="{cx}" cy="{cy}" r="72" fill="var(--accent-soft)" stroke="{AC}" stroke-width="1.8" stroke-dasharray="6 5"/>' + gio(cx, cy - 14, 84, 34)
        b += f'<path d="M{cx} {cy}L{cx + dx} {cy + dy}" stroke="{INK}" stroke-width="2"/><circle cx="{cx}" cy="{cy}" r="4" fill="{INK}"/>' + tao(cx + dx, cy + dy, 17) + f'<circle cx="{cx + dx}" cy="{cy + dy}" r="3" fill="{INK}"/>'
        b += t(cx + dx + (28, 46)[i], cy + dy + 5, s, 15, INK, "start", 700, True) + t(cx, 246, kq, 14, c, weight=700)
    b += t(190 - 80, 88, "tamHung = 1", 12.5, AC, "end", 700, True)
    return svg(760, 258, b, "Bên trái táo cách tâm giỏ 1.7 nên chưa hứng được, bên phải cách 0.7, nằm trong vòng tamHung bằng 1 nên hứng được", m)


def fig_trangthai():
    m = "mk-u5tt"
    b = rect(20, 78, 200, 64, "var(--accent-soft)", AC, sw=2.2) + t(120, 106, "Đang chơi", 16, AC, weight=700) + t(120, 127, "dangChoi = true", 12.5, INK, weight=500, mono=True)
    for y, n, c in ((14, "Thắng", "var(--ok)"), (142, "Thua", RED)):
        b += rect(390, y, 190, 64, BG, c, sw=2) + t(485, y + 28, n, 16, c, weight=700) + t(485, y + 49, "dangChoi = false", 12.5, INK, weight=500, mono=True)
        b += path(f"M582 {y + 32}L640 {y + 32}L640 {94 if y < 100 else 126}", MUT, m, 2)
    b += path("M222 98L384 48", "var(--ok)", m, 2.4) + t(284, 58, "đủ 10 điểm", 13.5, "var(--ok)", weight=700) + path("M222 122L384 172", RED, m, 2.4) + t(284, 170, "hết 3 mạng", 13.5, RED, weight=700)
    b += rect(590, 98, 150, 26, PLANE, LINE, rx=7) + t(665, 116, "bấm R, nạp lại màn", 12.5, INK, weight=600) + path("M588 111L226 111", MUT, m, 2, True)
    return svg(760, 220, b, "Đang chơi chuyển sang Thắng khi đủ 10 điểm, sang Thua khi hết 3 mạng, bấm R thì nạp lại màn và quay về Đang chơi", m)


def fig_dem1():
    m = "mk-u5d1"
    X = lambda u: 150 + u * 38
    b = f'<rect x="{X(-3.6)}" y="60" width="{X(12) - X(-3.6)}" height="96" fill="var(--accent-soft)"/>' + path(f"M10 156L750 156", MUT, None, 2)
    b += rect(X(-3) - 9, 120, 18, 36, "#5c96eb", "none", rx=2) + t(X(-3), 110, "Player", 12.5, INK, weight=600) + rect(X(0) - 9, 88, 18, 68, "#b98a55", "none", rx=2) + t(X(0), 80, "Wall", 12.5, INK, weight=600)
    for i in range(3):
        b += rect(X(14 + i * .8) - 9, 120, 18, 36, "#c9473c", "none", rx=2)
    for u in (0, 5, 10, 14):
        b += path(f"M{X(u)} 156L{X(u)} 164", MUT, None, 2) + t(X(u), 181, u, 13, INK, weight=600, mono=True)
    b += path(f"M{X(12)} 54L{X(12)} 156", AC, None, 1.8, True) + t(X(6), 50, "vùng nhìn thấy, tới khoảng 12", 13, AC, weight=700) + path(f"M{X(13.6)} 104L{X(12.3)} 104", RED, m, 2.2)
    for y, g, n, c in ((206, "giây 0", 3, 1), (236, "giây 14", 5, 1)):
        b += t(150, y + 14, g, 13.5, INK, "end", 700) + "".join(rect(168 + i * 24, y, 14, 18, "#c9473c", "none", rx=2) for i in range(n)) + t(168 + n * 24 + 6, y + 14, f"{n} Walker", 13.5, INK, "start", 600)
    return svg(760, 262, b, "Đêm 1: Walker xuất hiện ở vị trí 14, ngoài vùng nhìn thấy khoảng 12; giây 0 ra 3 con, giây 14 ra 5 con", m)


FIGS = dict(canh_khoi=fig_canh_khoi, canh_hinh=fig_canh_hinh, vongchoi=fig_vongchoi, bacot=fig_bacot, prefab=fig_prefab, instantiate=fig_instantiate,
            nhip=fig_nhip, khoangcach=fig_khoangcach, trangthai=fig_trangthai, dem1=fig_dem1)
